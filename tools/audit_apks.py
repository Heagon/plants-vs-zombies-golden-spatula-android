"""Full static, binary, alignment, signature, and CJK audit for all 3 PvZ Golden Spatula APKs."""
import hashlib
import json
import os
import re
import struct
import subprocess
import zipfile
from pathlib import Path
import UnityPy

ROOT = Path(r"d:\Torotic\PC\PVZ\pvz-golden-spatula-workspace")
OUTPUT = ROOT / "output"
JAVA_EXE = Path(r"D:\LDHeagon\tools\jdk-21.0.12.1+1\bin\java.exe")
UBER_SIGNER = Path(r"D:\Torotic\PC\PVZ\pvz-fusion-en-workspace\tools\uber-apk-signer.jar")
BUILD_ID = os.environ.get("PVZ_BUILD_ID", "B.1.0")
GAME_VERSION = "1.3.7"
CJK_RE = re.compile(r"[\u4e00-\u9fff\u3400-\u4dbf]")


def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def check_zip_alignment(apk: Path) -> list[str]:
    bad = []
    with zipfile.ZipFile(apk, "r") as z:
        for info in z.infolist():
            if info.compress_type == zipfile.ZIP_STORED:
                # Data offset = header_offset + 30 + len(filename) + len(extra)
                # Read local header to get exact local extra length
                with open(apk, "rb") as f:
                    f.seek(info.header_offset + 26)
                    fn_len, ex_len = struct.unpack("<HH", f.read(4))
                data_off = info.header_offset + 30 + fn_len + ex_len
                req = 4096 if info.filename.endswith(".so") else 4
                if data_off % req != 0:
                    bad.append(f"{info.filename} offset={data_off} not {req}-byte aligned")
    return bad


def verify_signature(apk: Path) -> tuple[bool, str]:
    res = subprocess.run(
        [str(JAVA_EXE), "-jar", str(UBER_SIGNER), "-y", "--verbose", "-a", str(apk)],
        capture_output=True, text=True,
    )
    ok = res.returncode == 0 and ("verified" in res.stdout.lower() or "success" in res.stdout.lower())
    m = re.search(r"SHA256:\s*([0-9a-fA-F:]+)", res.stdout)
    fp = m.group(1) if m else ""
    return ok, fp


def audit_apk(variant: str) -> dict:
    apk = OUTPUT / f"PvZ-GoldenSpatula-{GAME_VERSION}-{variant}-{BUILD_ID}.apk"
    assert apk.exists(), f"Missing APK: {apk}"
    align_errs = check_zip_alignment(apk)
    sig_ok, cert_fp = verify_signature(apk)
    with zipfile.ZipFile(apk, "r") as z:
        meta = z.read("assets/bin/Data/Managed/Metadata/global-metadata.dat")
        boot = z.read("assets/bin/Data/boot.config").decode("utf-8", "replace")
        app_guid = z.read("assets/bin/Data/unity_app_guid").decode("utf-8", "replace").strip()
        bundle = z.read("assets/bin/Data/data.unity3d")

    meta_md5 = hashlib.md5(meta).hexdigest()
    expected_uuid = f"{meta_md5[0:8]}-{meta_md5[8:12]}-{meta_md5[12:16]}-{meta_md5[16:20]}-{meta_md5[20:32]}"
    guid_ok = (app_guid == expected_uuid) and (f"build-guid={meta_md5}" in boot)

    # Count remaining CJK in metadata literals
    lit_off, lit_sz, data_off, data_sz = struct.unpack_from("<IIII", meta, 8)
    rem_meta_cjk = 0
    for i in range(lit_sz // 8):
        length, idx = struct.unpack_from("<II", meta, lit_off + i * 8)
        raw = meta[data_off + idx : data_off + idx + length]
        try:
            if CJK_RE.search(raw.decode("utf-8")):
                rem_meta_cjk += 1
        except Exception:
            pass

    # Reload bundle & verify ResourceManager alias count
    env = UnityPy.load(bundle)
    rm_count = 0
    for obj in env.objects:
        if obj.type.name == "ResourceManager":
            rm_count = len(obj.read_typetree().get("m_Container", []))

    report = {
        "variant": variant,
        "filename": apk.name,
        "size": apk.stat().st_size,
        "sha256": sha256_file(apk),
        "alignment_errors": align_errs,
        "signature_ok": sig_ok,
        "cert_sha256": cert_fp,
        "cache_guid_ok": guid_ok,
        "remaining_meta_cjk": rem_meta_cjk,
        "resource_manager_entries": rm_count,
    }
    print(f"\n[{variant}] {apk.name}")
    print(f"  Size: {report['size']:,} B | SHA-256: {report['sha256']}")
    print(f"  Align errors: {len(align_errs)} | Sig OK: {sig_ok} | Cert: {cert_fp[:24]}...")
    print(f"  Cache GUID OK: {guid_ok} | Remaining Meta CJK: {rem_meta_cjk} | ResourceManager entries: {rm_count}")
    assert len(align_errs) == 0, f"Alignment errors: {align_errs}"
    assert sig_ok, f"Signature verification failed for {apk}"
    assert guid_ok, f"Cache GUID mismatch for {apk}"
    return report


def main():
    reports = [audit_apk(v) for v in ("EN", "VI", "CN-Raw")]
    certs = {r["cert_sha256"] for r in reports}
    assert all(len(c) >= 64 for c in certs), f"Incomplete certificate fingerprint parsed: {certs}"
    assert len(certs) == 1, f"Signing certificate mismatch across editions: {certs}"
    print("\n[ALL AUDITS PASSED] Unified signing certificate verified across EN, VI, and CN-Raw!")
    (OUTPUT / f"audit_report_{BUILD_ID}.json").write_text(json.dumps(reports, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
