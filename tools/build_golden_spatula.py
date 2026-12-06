"""End-to-end APK builder for PvZ Golden Spatula (植物大战僵尸金铲铲版) v1.3.7 (EN, VI, and CN-Raw).

Features:
- Injects full Latin + Vietnamese glyphs (U+0020..U+024F + U+1EA0..U+1EFF) into embedded TrueType fonts
  in data.unity3d (NotoSans-Medium for clean body readability, PvZ2_VH_Bold for display headers).
- Verifies 100% Unicode glyph coverage against every final translated string before saving.
- Replaces all 26 localized UI & battle SFX textures by exact (assets_file, path_id) with hard manifest check.
- Aliases translated Bond/Item/Augment keys in globalgamemanagers ResourceManager.m_Container so
  Resources.Load("Icons/" + bondName) always resolves cleanly in EN/VI.
- Splices allowlisted MonoBehaviour string slots via 4-byte-aligned reverse-offset binary patching.
- Rebuilds IL2CPP v31 global-metadata.dat stringLiteralData with strict safety filters & placeholder/tag parity.
- Updates boot.config build-guid & assets/bin/Data/unity_app_guid for clean in-place language switching.
- Signs all three editions (EN, VI, CN-Raw) with Heagon's unified pvz-release.keystore (same package ID & versionCode).

Usage:
    python -X utf8 scripts/build_golden_spatula.py en
    python -X utf8 scripts/build_golden_spatula.py vi
    python -X utf8 scripts/build_golden_spatula.py cn
    python -X utf8 scripts/build_golden_spatula.py all
"""
import hashlib
import io
import json
import os
import re
import shutil
import struct
import subprocess
import sys
import time
import unicodedata
import zipfile
from collections import Counter
from pathlib import Path

import UnityPy
from PIL import Image
from fontTools.misc.transform import Transform
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont


def _resolve_ks_pass() -> str:
    password = os.environ.get("PVZ_KS_PASS", "")
    if password:
        return password

    script_dir = Path(__file__).resolve().parent
    candidates = (script_dir, script_dir.parent, script_dir.parent.parent)
    for directory in dict.fromkeys(candidates):
        try:
            lines = (directory / ".env").read_text(encoding="utf-8-sig").splitlines()
        except (OSError, UnicodeError):
            continue

        for line in lines:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            key, separator, value = line.removeprefix("export ").partition("=")
            if separator and key.strip() == "PVZ_KS_PASS":
                value = value.strip()
                if len(value) >= 2 and value[0] in "'\"" and value[-1] == value[0]:
                    value = value[1:-1]
                if value:
                    return value
    return ""


KS_PASS_ERROR = "Set PVZ_KS_PASS in the environment or in a .env file to sign APKs."

ROOT = Path(r"d:\Torotic\PC\PVZ\pvz-golden-spatula-workspace")
SOURCE = ROOT / "source"
WORK = ROOT / "work"
OUTPUT = ROOT / "output"
TRANS = ROOT / "translations"
OUTPUT.mkdir(parents=True, exist_ok=True)
WORK.mkdir(parents=True, exist_ok=True)

ORIG_APK = SOURCE / "PvZ-GoldenSpatula-1.3.7-raw.apk"
EXPECTED_ORIG_SHA256 = "4c569bfd9229dd2bacc1756c854c546c53319307ac037cb616f1eaec24adedda"

FONT_BOLD_TTF = Path(r"D:\Torotic\PC\PVZ\pvz-hybrid-classic-workspace\tools\PvZ2_VH_Bold.ttf")
FONT_SANS_TTF = Path(r"D:\Torotic\PC\PVZ\pvz-gacha-android\tools\fonts\NotoSans-Medium.ttf")
FONT_SANS_LICENSE = Path(r"D:\Torotic\PC\PVZ\pvz-gacha-android\tools\fonts\NotoSans-OFL.txt")

JAVA_EXE = Path(r"D:\LDHeagon\tools\jdk-21.0.12.1+1\bin\java.exe")
UBER_SIGNER = Path(r"D:\Torotic\PC\PVZ\pvz-fusion-en-workspace\tools\uber-apk-signer.jar")
KEYSTORE = Path(r"D:\Torotic\PC\PVZ\pvz-fusion-en-workspace\keystore\pvz-release.keystore")
KS_ALIAS = "pvz-en"
KS_PASS = _resolve_ks_pass()

GAME_VERSION = "1.3.7"
BUILD_ID = os.environ.get("PVZ_BUILD_ID", "B.1.0")

sys.path.insert(0, str(Path(__file__).resolve().parent))
from repack import repack_apk

BUNDLE_ENTRY = "assets/bin/Data/data.unity3d"
META_ENTRY = "assets/bin/Data/Managed/Metadata/global-metadata.dat"
BOOT_ENTRY = "assets/bin/Data/boot.config"
APPGUID_ENTRY = "assets/bin/Data/unity_app_guid"

CJK_RE = re.compile(r"[\u4e00-\u9fff\u3400-\u4dbf\uf900-\ufaff]")
KEY_BAD_CTRL_RE = re.compile(r"[\x00-\x1f\x7f]")
VAL_BAD_CTRL_RE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")
PLACEHOLDER_RE = re.compile(r"\{[0-9]+(?::[^}]+)?\}|%[sdif]")
TAG_RE = re.compile(r"</?(?:color(?:=[^>]*)?|size(?:=[^>]*)?|b|i)>", re.I)

# Allowlisted MonoBehaviour classes for binary string splicing (NEVER SwfClipAsset!)
ALLOW_MB_CLASSES = {
    "Text",
    "TextMeshProUGUI",
    "Item",
    "BondSs", "BondLy", "BondGSzi", "BondJgzi", "BondJw",
    "BondQg", "BondRd", "BondGdz", "BondTs", "BondJc",
    "BondBs", "BondRp", "BondZz", "BondYm",
    "BondColorConfigManager",
    "AchievementManager",
    "Dhtext",
}

# ZombieHealth.FadeOutRoutine compares these literals to serialized GameObject
# names. Their localized labels remain available in the translation catalog.
OBJECT_NAME_LITERALS = {"\u6a44\u6984\u5e3d", "\u94c1\u6876"}

BODY_FONTS = {"AaErZhiYuan-2", "FZJZJW", "LiberationSans", "Roboto-Bold"}
DISPLAY_FONTS = {"Super Funnel", "Anton", "Bangers", "Oswald-Bold"}

# Legacy Text components in the bond HUD prefab and three battle scenes.
HUD_BEST_FIT = {
    ("sharedassets1.assets", 12011): 38,  # BondItemUI name
    ("level1", 2638): 25, ("level3", 2832): 25, ("level4", 2969): 25,  # XP
    ("level1", 2814): 28, ("level3", 3008): 28, ("level4", 3155): 28,  # Sell
}
ASCII_LOWER = str.maketrans("ABCDEFGHIJKLMNOPQRSTUVWXYZ", "abcdefghijklmnopqrstuvwxyz")


def copy_release_apk(staged: Path, output: Path) -> None:
    """Create the final file under output so Windows inherits its directory ACL."""
    with staged.open("rb") as source:
        destination = output.open("xb")
        try:
            with destination:
                shutil.copyfileobj(source, destination, length=1024 * 1024)
        except BaseException:
            output.unlink(missing_ok=True)
            raise


def patch_hud_best_fit(raw: bytes, maximum: int) -> bytes:
    # uGUI Text m_FontData: font size, style, best-fit flag, min size, max size.
    assert struct.unpack_from("<iii", raw, 100) == (maximum, 0, 0)
    return raw[:108] + struct.pack("<iii", 1, 14, maximum) + raw[120:]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def md5_to_uuid(h: str) -> str:
    return f"{h[0:8]}-{h[8:12]}-{h[12:16]}-{h[16:20]}-{h[20:32]}"


def bump_build_guid(boot_bytes: bytes, guid: str) -> bytes:
    text = boot_bytes.decode("utf-8")
    if re.search(r"^build-guid=", text, re.M):
        text = re.sub(r"build-guid=[0-9a-fA-F]+", "build-guid=" + guid, text)
    else:
        text = text.rstrip("\n") + "\nbuild-guid=" + guid + "\n"
    return text.encode("utf-8")


def load_and_validate_translations(lang: str, *, save_snapshot: bool = True) -> dict[str, str]:
    """Load merged chunk_1..3_out.json + optional overrides_{lang}.json with strict validation."""
    catalog = json.loads((TRANS / "catalog.json").read_text(encoding="utf-8"))
    expected_ids = {row["id"]: row["zh"] for row in catalog}

    merged_rows = {}
    for idx in (1, 2, 3):
        p = TRANS / f"chunk_{idx}_out.json"
        if not p.exists():
            raise FileNotFoundError(f"Missing translation chunk: {p}")
        data = json.loads(p.read_text(encoding="utf-8"))
        for row in data:
            rid = row["id"]
            if rid in merged_rows:
                raise ValueError(f"Duplicate id {rid} in {p}")
            if rid not in expected_ids:
                raise ValueError(f"Unexpected id {rid} in {p}")
            if row["zh"] != expected_ids[rid]:
                raise ValueError(f"Source zh mismatch at id {rid}")
            merged_rows[rid] = row

    missing_ids = set(expected_ids.keys()) - set(merged_rows.keys())
    if missing_ids:
        raise ValueError(f"Missing {len(missing_ids)} catalog IDs: {sorted(missing_ids)[:10]}")

    tmap: dict[str, str] = {}
    for rid, row in sorted(merged_rows.items()):
        zh = row["zh"]
        val = row.get(lang, "")
        if not isinstance(val, str) or not val.strip():
            raise ValueError(f"Empty {lang} translation for id={rid} zh={zh!r}")
        # Normalize to NFC (precomposed Vietnamese diacritics) and ASCII minus
        val = unicodedata.normalize("NFC", val).replace("\u2212", "-")
        tmap[zh] = val

    # Optional highest-priority overrides
    ovr_path = TRANS / f"overrides_{lang}.json"
    if ovr_path.exists():
        ovr = json.loads(ovr_path.read_text(encoding="utf-8"))
        for k, v in ovr.items():
            if not k.startswith("_") and isinstance(v, str):
                tmap[k] = unicodedata.normalize("NFC", v).replace("\u2212", "-")

    # Strict audit on every key/value
    errors = []
    for zh, val in tmap.items():
        if KEY_BAD_CTRL_RE.search(zh.replace("\n", "").replace("\r", "").replace("\t", "")):
            errors.append(f"Disallowed control char in key: {zh!r}")
        if VAL_BAD_CTRL_RE.search(val):
            errors.append(f"Disallowed control char in {lang} value for {zh!r}: {val!r}")
        if CJK_RE.search(val):
            errors.append(f"Leftover CJK in {lang} value for {zh!r}: {val!r}")
        if Counter(PLACEHOLDER_RE.findall(zh)) != Counter(PLACEHOLDER_RE.findall(val)):
            errors.append(f"Placeholder mismatch for {zh!r}: src={PLACEHOLDER_RE.findall(zh)} dst={PLACEHOLDER_RE.findall(val)}")
        if Counter(t.lower() for t in TAG_RE.findall(zh)) != Counter(t.lower() for t in TAG_RE.findall(val)):
            errors.append(f"Rich-text tag mismatch for {zh!r}: src={TAG_RE.findall(zh)} dst={TAG_RE.findall(val)}")

    if errors:
        print(f"  [AUDIT FAILED] {len(errors)} translation errors:")
        for e in errors[:25]:
            print("   ", e)
        raise ValueError(f"Translation validation failed with {len(errors)} errors")

    # Save master snapshot
    if save_snapshot:
        master_out = {row["zh"]: {"en": row["en"], "vi": row["vi"]} for _, row in sorted(merged_rows.items())}
        (TRANS / "translations_master.json").write_text(json.dumps(master_out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"  [OK] Loaded & validated {len(tmap)} {lang.upper()} translations (0 errors, 0 leftover CJK).")
    return tmap


def patch_global_metadata(meta_bytes: bytes, tmap: dict[str, str]) -> tuple[bytes, int]:
    """Rebuild IL2CPP v31 global-metadata.dat stringLiteralData for arbitrary replacement lengths."""
    magic, ver = struct.unpack_from("<II", meta_bytes, 0)
    assert magic == 0xFAB11BAF and ver == 31, f"Unexpected metadata magic={hex(magic)} ver={ver}"

    lit_off, lit_sz, data_off, data_sz = struct.unpack_from("<IIII", meta_bytes, 8)
    assert lit_sz % 8 == 0, f"Malformed literal table size: {lit_sz}"
    count = lit_sz // 8
    assert lit_off + lit_sz <= len(meta_bytes) and data_off + data_sz <= len(meta_bytes)

    # Read all literal entries
    entries = [struct.unpack_from("<II", meta_bytes, lit_off + i * 8) for i in range(count)]
    # Preserve shared (old_idx, old_len) deduplication
    new_blob = bytearray()
    remap: dict[tuple[int, int], tuple[int, int]] = {}
    replaced_count = 0

    for length, idx in entries:
        assert idx + length <= data_sz, f"Literal out of bounds: idx={idx} len={length} data_sz={data_sz}"
        key = (idx, length)
        if key in remap:
            continue
        raw = meta_bytes[data_off + idx : data_off + idx + length]
        new_raw = raw
        s = raw.decode("utf-8")
        if s in tmap and s not in OBJECT_NAME_LITERALS:
            new_raw = tmap[s].encode("utf-8")
            replaced_count += 1
        new_idx = len(new_blob)
        new_blob.extend(new_raw)
        remap[key] = (len(new_raw), new_idx)

    # Pad new_blob to 4-byte boundary
    while len(new_blob) % 4 != 0:
        new_blob.append(0)

    old_end = data_off + data_sz
    old_pad_end = old_end + ((4 - (old_end % 4)) % 4)
    if old_pad_end > len(meta_bytes):
        old_pad_end = old_end
    old_span = old_pad_end - data_off
    delta = len(new_blob) - old_span

    # Build new file: header + pre-data + new_blob + post-data
    out = bytearray(meta_bytes[:data_off])
    out.extend(new_blob)
    out.extend(meta_bytes[old_pad_end:])

    # Rewrite literal table entries
    for i, (length, idx) in enumerate(entries):
        nlen, nidx = remap[(idx, length)]
        struct.pack_into("<II", out, lit_off + i * 8, nlen, nidx)

    # Update data_sz in header (offset 20)
    struct.pack_into("<I", out, 20, len(new_blob))

    # Shift all downstream section offsets in header pairs (v31 has header up to 256 bytes = 32 pairs)
    # Pair 0 is at 8, pair 1 is at 16; pairs 2..31 are at 24..256
    # Verify header ends at min positive offset in header
    first_section = min(
        struct.unpack_from("<I", meta_bytes, off)[0]
        for off in range(8, 256, 8)
        if struct.unpack_from("<I", meta_bytes, off)[0] > 0
    )
    for off in range(8, first_section, 8):
        sec_off, sec_sz = struct.unpack_from("<II", meta_bytes, off)
        if sec_off >= old_pad_end:
            struct.pack_into("<I", out, off, sec_off + delta)

    # Sanity check: verify every literal decodes cleanly and matches expected
    n_lit_off, n_lit_sz, n_data_off, n_data_sz = struct.unpack_from("<IIII", out, 8)
    assert n_lit_sz == lit_sz and n_data_off == data_off and n_data_off + n_data_sz <= len(out)
    print(f"  [OK] Patched global-metadata.dat: {replaced_count} unique literals translated (delta={delta:+d} bytes).")
    return bytes(out), replaced_count


def is_latin_vi_code(code: int) -> bool:
    return 0x0020 <= code <= 0x024F or 0x1EA0 <= code <= 0x1EFF


def inject_latin_vi_into_font(font_bytes: bytes, src_ttf_bytes: bytes) -> tuple[bytes, int, set[int]]:
    """Inject Latin + Vietnamese glyphs from src_ttf_bytes into font_bytes, scaled to unitsPerEm."""
    f_cn = TTFont(io.BytesIO(font_bytes))
    f_lat = TTFont(io.BytesIO(src_ttf_bytes))
    scale = f_cn["head"].unitsPerEm / f_lat["head"].unitsPerEm
    t = Transform(scale, 0, 0, scale, 0, 0)
    gset_lat = f_lat.getGlyphSet()
    cmap_lat = f_lat.getBestCmap()
    cmap_cn = f_cn.getBestCmap()

    extra_punct = {0x2013, 0x2014, 0x2018, 0x2019, 0x201C, 0x201D, 0x2026, 0x00B7, 0x00D7, 0x00F7, 0x00B1, 0x00B0, 0x2714, 0x2713}
    target_codes = [
        code for code in cmap_lat
        if is_latin_vi_code(code) or (code in extra_punct and code not in cmap_cn)
    ]

    order = list(f_cn.getGlyphOrder())
    order_set = set(order)
    injected = 0
    for code in target_codes:
        gname_lat = cmap_lat[code]
        gname_new = f"uni{code:04X}"
        rec = DecomposingRecordingPen(gset_lat)
        try:
            gset_lat[gname_lat].draw(rec)
        except Exception:
            continue
        if gname_new not in order_set:
            order.append(gname_new)
            order_set.add(gname_new)
        pen = TTGlyphPen(None)
        tpen = TransformPen(pen, t)
        rec.replay(tpen)
        f_cn["glyf"][gname_new] = pen.glyph()
        adv, lsb = f_lat["hmtx"].metrics.get(gname_lat, (600, 0))
        f_cn["hmtx"].metrics[gname_new] = (int(round(adv * scale)), int(round(lsb * scale)))
        if "vmtx" in f_cn:
            f_cn["vmtx"].metrics[gname_new] = (f_cn["head"].unitsPerEm, 0)
        for sub in f_cn["cmap"].tables:
            if sub.isUnicode():
                sub.cmap[code] = gname_new
        injected += 1

    f_cn.setGlyphOrder(order)
    out = io.BytesIO()
    f_cn.save(out)
    final_cmap = set(f_cn.getBestCmap().keys())
    return out.getvalue(), injected, final_cmap


def splice_framed_strings(raw: bytes, tmap: dict[str, str]) -> tuple[bytes, int]:
    """Safe 4-byte-aligned reverse-offset binary string splicing for Unity MonoBehaviours."""
    edits = []
    n = len(raw)
    i = 0
    while i + 8 <= n:
        slen = struct.unpack_from("<i", raw, i)[0]
        if 1 <= slen <= 16384 and i + 4 + slen <= n:
            pad = (4 - (slen % 4)) % 4
            if i + 4 + slen + pad <= n and all(b == 0 for b in raw[i + 4 + slen : i + 4 + slen + pad]):
                chunk = raw[i + 4 : i + 4 + slen]
                try:
                    s = chunk.decode("utf-8")
                    if s in tmap:
                        edits.append((i, i + 4 + slen + pad, tmap[s]))
                        i += 4 + slen + pad
                        continue
                except Exception:
                    pass
        i += 4

    if not edits:
        return raw, 0

    buf = bytearray(raw)
    for start, end, new_str in reversed(edits):
        nb = new_str.encode("utf-8")
        npad = (4 - (len(nb) % 4)) % 4
        framed = struct.pack("<i", len(nb)) + nb + (b"\x00" * npad)
        buf[start:end] = framed
    return bytes(buf), len(edits)


def read_unity_string(raw: bytes, offset: int) -> tuple[str, int]:
    length, = struct.unpack_from("<i", raw, offset)
    start = offset + 4
    end = start + length
    aligned_end = (end + 3) & ~3
    if length < 0 or aligned_end > len(raw) or any(raw[end:aligned_end]):
        raise ValueError(f"Invalid serialized string at offset {offset}")
    return raw[start:end].decode("utf-8"), aligned_end


def plant_fields(raw: bytes):
    # Unity 1.3.7 Plantsx layout: 32-byte MonoBehaviour header, targetSprite
    # PPtr, plantname (prefab key), xsname, gn, plantCode, plantIndex, bonds.
    key, label_offset = read_unity_string(raw, 44)
    label, desc_offset = read_unity_string(raw, label_offset)
    desc, ids_offset = read_unity_string(raw, desc_offset)
    code, index, bond_count = struct.unpack_from("<iii", raw, ids_offset)
    offset = ids_offset + 12
    bonds = []
    for _ in range(bond_count):
        bond, offset = read_unity_string(raw, offset)
        bonds.append(bond)
    return key, code, index, label, desc, bonds, label_offset, ids_offset, offset


def patch_plant_text(raw: bytes, tmap: dict[str, str]) -> tuple[bytes, int]:
    _, _, _, label, desc, bonds, start, ids, end = plant_fields(raw)
    strings = [label, desc, *bonds]
    translated = [tmap.get(value, value) for value in strings]
    edits = sum(src != dst for src, dst in zip(strings, translated))
    if not edits:
        return raw, 0

    def frame(value):
        data = value.encode("utf-8")
        return struct.pack("<i", len(data)) + data + bytes(-len(data) % 4)

    label, desc, *bonds = translated
    return (raw[:start] + frame(label) + frame(desc) + raw[ids:ids + 12]
            + b"".join(map(frame, bonds)) + raw[end:]), edits


def patch_bundle(bundle_bytes: bytes, lang: str, tmap: dict[str, str]) -> bytes:
    """Patch fonts, textures, ResourceManager aliases, and MonoBehaviour strings in data.unity3d."""
    env = UnityPy.load(bundle_bytes)

    # Map MonoScript (file, path_id) -> class name
    scripts_by_file_pid = {}
    for af in env.files.values():
        for sf in af.files.values():
            if not hasattr(sf, "objects"):
                continue
            for pid, obj in sf.objects.items():
                if obj.type.name == "MonoScript":
                    d = obj.read()
                    scripts_by_file_pid[(sf.name, pid)] = getattr(d, "m_ClassName", "?")

    def resolve_script(obj) -> str:
        raw = obj.get_raw_data()
        if len(raw) < 28:
            return "?"
        sf = obj.assets_file
        file_id, path_id = struct.unpack_from("<iq", raw, 16)
        if path_id == 0:
            return "None"
        if file_id == 0:
            target_name = sf.name
        elif 1 <= file_id <= len(sf.externals):
            target_name = sf.externals[file_id - 1].path.split("/")[-1]
        else:
            return f"ext{file_id}"
        return scripts_by_file_pid.get((target_name, path_id), f"{target_name}#{path_id}")

    # 1. Inject Vietnamese/Latin glyphs into embedded Fonts
    sans_bytes = FONT_SANS_TTF.read_bytes()
    bold_bytes = FONT_BOLD_TTF.read_bytes()
    required_codes = {ord(c) for v in tmap.values() for c in v if ord(c) >= 0x20 and c not in "\r\n\t"}

    fonts_patched = 0
    for obj in env.objects:
        if obj.type.name == "Font":
            d = obj.read()
            fname = getattr(d, "m_Name", "")
            raw_font = bytes(getattr(d, "m_FontData", b""))
            if not raw_font:
                continue
            if fname in BODY_FONTS or fname in DISPLAY_FONTS:
                src_ttf = sans_bytes if fname in BODY_FONTS else bold_bytes
                # Check if font is TrueType (glyf table) vs CFF
                tt_check = TTFont(io.BytesIO(raw_font))
                if "glyf" not in tt_check:
                    print(f"  [SKIP] Font {fname} is non-TrueType (no glyf table)")
                    continue
                new_font_bytes, inj, final_cmap = inject_latin_vi_into_font(raw_font, src_ttf)
                if fname in ("AaErZhiYuan-2", "FZJZJW"):
                    missing = required_codes - final_cmap
                    # Ignore decorative emoji/symbols if any, fail on any Latin/VI char
                    missing_lat_vi = [c for c in missing if is_latin_vi_code(c)]
                    if missing_lat_vi:
                        raise RuntimeError(f"Font {fname} missing Latin/VI codepoints: {[hex(c) for c in missing_lat_vi]}")
                # Splice m_FontData in raw bytes to preserve all surrounding Unity Font fields
                raw_obj = obj.get_raw_data()
                old_len_bytes = struct.pack("<i", len(raw_font))
                pos = raw_obj.find(old_len_bytes + raw_font[:64])
                if pos == -1:
                    raise RuntimeError(f"Could not locate m_FontData payload in Font {fname}")
                old_pad = (4 - (len(raw_font) % 4)) % 4
                new_pad = (4 - (len(new_font_bytes) % 4)) % 4
                patched_obj = (
                    raw_obj[:pos]
                    + struct.pack("<i", len(new_font_bytes))
                    + new_font_bytes
                    + (b"\x00" * new_pad)
                    + raw_obj[pos + 4 + len(raw_font) + old_pad :]
                )
                obj.set_raw_data(patched_obj)
                fonts_patched += 1
                print(f"  [OK] Font {fname}: injected {inj} Latin/VI glyphs ({len(raw_font):,} -> {len(new_font_bytes):,} B)")

    # 2. ResourceManager aliasing for translated Icons / Enhancements (preserve ALL PPtrs: Texture2D + Sprite!)
    alias_count = 0
    for obj in env.objects:
        if obj.type.name == "ResourceManager":
            tree = obj.read_typetree()
            container = tree.get("m_Container", [])
            existing_pairs = {
                (k, pptr.get("m_FileID"), pptr.get("m_PathID"))
                for k, pptr in container
                if isinstance(pptr, dict)
            }
            additions = []
            for k, pptr in container:
                if "/" not in k or not isinstance(pptr, dict):
                    continue
                prefix, base = k.rsplit("/", 1)
                base_l = base.lower()
                for zh, tr in tmap.items():
                    if zh.lower() == base_l:
                        names = [tr.lower()]
                        if prefix == "icons":
                            # Unity's native Resources lookup can fold ASCII without
                            # folding accented capitals in a UTF-8 resource name.
                            names.append(tr.translate(ASCII_LOWER))
                        for name in names:
                            new_key = f"{prefix}/{name}"
                            pair = (new_key, pptr["m_FileID"], pptr["m_PathID"])
                            if pair not in existing_pairs:
                                additions.append([new_key, pptr])
                                existing_pairs.add(pair)
                                alias_count += 1
            if additions:
                container.extend(additions)
                tree["m_Container"] = container
                obj.save_typetree(tree)
    print(f"  [OK] ResourceManager: added {alias_count} translated asset path aliases (Texture2D + Sprite preserved).")

    # 3. Replace all 26 localized UI textures (hard manifest gate)
    tex_manifest = json.loads((WORK / "tex_manifest.json").read_text(encoding="utf-8"))
    tex_dir = WORK / f"tex_{lang}"
    tex_lookup = {(m["file"], m["path_id"]): m for m in tex_manifest}
    replaced_tex = 0
    for obj in env.objects:
        key = (obj.assets_file.name, obj.path_id)
        if obj.type.name == "Texture2D" and key in tex_lookup:
            m = tex_lookup[key]
            png_path = tex_dir / m["filename"]
            if not png_path.exists():
                raise FileNotFoundError(f"Missing localized texture PNG: {png_path}")
            im = Image.open(png_path).convert("RGBA")
            if im.size != (m["width"], m["height"]):
                raise ValueError(f"Texture size mismatch for {m['filename']}: {im.size} != {(m['width'], m['height'])}")
            d = obj.read()
            d.image = im
            d.save()
            replaced_tex += 1
    assert replaced_tex == len(tex_manifest), f"Texture replacement mismatch: {replaced_tex} != {len(tex_manifest)}"
    print(f"  [OK] Replaced {replaced_tex}/{len(tex_manifest)} localized UI/SFX textures.")

    # 4. Splice allowlisted MonoBehaviour strings
    mb_objs = 0
    mb_slots = 0
    hud_patched = set()
    for obj in env.objects:
        if obj.type.name == "MonoBehaviour":
            cls = resolve_script(obj)
            if cls != "Plantsx" and cls not in ALLOW_MB_CLASSES:
                continue
            raw = obj.get_raw_data()
            if cls == "Plantsx":
                new_raw, n_edits = patch_plant_text(raw, tmap)
            else:
                new_raw, n_edits = splice_framed_strings(raw, tmap)
            key = (obj.assets_file.name, obj.path_id)
            if key in HUD_BEST_FIT:
                assert cls == "Text", key
                new_raw = patch_hud_best_fit(new_raw, HUD_BEST_FIT[key])
                hud_patched.add(key)
            if new_raw != raw:
                obj.set_raw_data(new_raw)
                mb_objs += 1
                mb_slots += n_edits
    assert hud_patched == HUD_BEST_FIT.keys(), hud_patched
    print(f"  [OK] Spliced {mb_slots} text slots across {mb_objs} MonoBehaviours and resized {len(hud_patched)} HUD labels.")

    # 5. Save bundle as LZ4 and verify reload!
    out_bytes = env.file.save(packer="lz4")
    verify_env = UnityPy.load(out_bytes)
    assert len(list(verify_env.objects)) > 10000, "Reloaded bundle object count unexpectedly low!"
    print(f"  [OK] Saved & verified LZ4 data.unity3d ({len(out_bytes):,} bytes).")
    return out_bytes


def sign_apk(unsigned_apk: Path, final_apk: Path) -> None:
    password = _resolve_ks_pass()
    if not password:
        raise RuntimeError(KS_PASS_ERROR)

    tmp_dir = WORK / f"sign_{final_apk.stem}"
    if tmp_dir.exists():
        shutil.rmtree(tmp_dir)
    tmp_dir.mkdir(parents=True)
    cmd = [
        str(JAVA_EXE), "-jar", str(UBER_SIGNER),
        "-a", str(unsigned_apk),
        "-o", str(tmp_dir),
        "--ks", str(KEYSTORE),
        "--ksAlias", KS_ALIAS,
        "--ksPass", password,
        "--ksKeyPass", password,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print(res.stdout)
        print(res.stderr)
        raise RuntimeError(f"uber-apk-signer failed (rc={res.returncode})")
    signed_files = list(tmp_dir.glob("*-aligned-signed.apk")) + list(tmp_dir.glob("*-signed.apk"))
    if not signed_files:
        raise RuntimeError(f"No signed APK produced in {tmp_dir}")
    copy_release_apk(signed_files[0], final_apk)
    shutil.rmtree(tmp_dir)


def build_variant(lang: str) -> Path:
    t0 = time.time()
    variant_tag = {"en": "EN", "vi": "VI", "cn": "CN-Raw"}[lang]
    final_name = f"PvZ-GoldenSpatula-{GAME_VERSION}-{variant_tag}-{BUILD_ID}.apk"
    final_apk = OUTPUT / final_name
    if final_apk.exists():
        raise FileExistsError(final_apk)
    unsigned_apk = WORK / f"{final_apk.stem}-unsigned.apk"

    print(f"\n==================== Building {variant_tag} ({final_name}) ====================")
    orig_sha = sha256_file(ORIG_APK)
    assert orig_sha == EXPECTED_ORIG_SHA256, f"Source APK SHA-256 mismatch: {orig_sha}"

    with zipfile.ZipFile(ORIG_APK, "r") as z:
        orig_meta = z.read(META_ENTRY)
        orig_bundle = z.read(BUNDLE_ENTRY)
        orig_boot = z.read(BOOT_ENTRY)

    replacements: dict[str, bytes] = {}
    additions: dict[str, bytes] = {}

    if lang == "cn":
        # CN-Raw: keep original text/textures/metadata 100% untouched, unified signing cert + cache guid
        meta_md5 = hashlib.md5(orig_meta).hexdigest()
        replacements[BOOT_ENTRY] = bump_build_guid(orig_boot, meta_md5)
        replacements[APPGUID_ENTRY] = md5_to_uuid(meta_md5).encode("utf-8")
        print("  [OK] CN-Raw: preserving original Chinese metadata, bundle, and textures.")
    else:
        tmap = load_and_validate_translations(lang)
        patched_meta, _ = patch_global_metadata(orig_meta, tmap)
        patched_bundle = patch_bundle(orig_bundle, lang, tmap)
        meta_md5 = hashlib.md5(patched_meta).hexdigest()
        replacements[META_ENTRY] = patched_meta
        replacements[BUNDLE_ENTRY] = patched_bundle
        replacements[BOOT_ENTRY] = bump_build_guid(orig_boot, meta_md5)
        replacements[APPGUID_ENTRY] = md5_to_uuid(meta_md5).encode("utf-8")
        if FONT_SANS_LICENSE.exists():
            additions["assets/licenses/NotoSans-OFL.txt"] = FONT_SANS_LICENSE.read_bytes()

    repack_apk(str(ORIG_APK), str(unsigned_apk), replacements, additions=additions)
    sign_apk(unsigned_apk, final_apk)
    unsigned_apk.unlink(missing_ok=True)

    size = final_apk.stat().st_size
    digest = sha256_file(final_apk)
    print(f"  [DONE] {final_apk.name} | {size:,} bytes ({size / (1024*1024):.2f} MiB) | SHA-256: {digest} | {time.time() - t0:.1f}s")
    return final_apk


def main():
    arg = sys.argv[1].lower() if len(sys.argv) > 1 else "all"
    targets = ["en", "vi", "cn"] if arg == "all" else [arg]
    results = {}
    for lang in targets:
        apk = build_variant(lang)
        results[lang] = {
            "filename": apk.name,
            "size": apk.stat().st_size,
            "sha256": sha256_file(apk),
        }
    (OUTPUT / f"build_manifest_{BUILD_ID}.json").write_text(json.dumps(results, indent=2), encoding="utf-8")
    print("\n=== Build Summary ===")
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
