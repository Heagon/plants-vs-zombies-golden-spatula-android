"""Build and verify Golden Spatula B.1.7 using the shared packer read-only."""

import hashlib
import json
import os
import runpy
import shutil
import sys
import zipfile
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace

import build_golden_spatula as game
from verify_placement_assets import verify_apk


def main():
    version = "B.1.7"
    output = game.OUTPUT / f"PvZ-GoldenSpatula-{game.GAME_VERSION}-CN-EN-VI-{version}.apk"
    if output.exists():
        raise FileExistsError(output)
    shared = game.ROOT.parent / "unity_multilang"
    sys.path.insert(0, str(shared))
    sys.dont_write_bytecode = True
    import build_multilang_unity as packer

    password = (
        os.environ.get(packer.KEY_PASS_ENV)
        or os.environ.get("PVZ_KS_PASS")
        or game._resolve_ks_pass()
        or game.KS_PASS
    )
    if not password:
        raise RuntimeError(game.KS_PASS_ERROR)
    if game.sha256_file(game.ORIG_APK) != game.EXPECTED_ORIG_SHA256:
        raise ValueError("Unexpected base APK")

    options = {
        "mode": "create",
        "panelPath": "TopUI/Caidan",
        "templateChild": "Zhucaidan",
        "posX": 0,
        "posY": 232,
        "width": 240,
        "height": 48,
    }
    with TemporaryDirectory(prefix="release-", dir=game.WORK) as scratch:
        stage = Path(scratch)
        os.environ.update(TEMP=scratch, TMP=scratch)
        with zipfile.ZipFile(game.ORIG_APK) as base:
            bundle, metadata = base.read(game.BUNDLE_ENTRY), base.read(game.META_ENTRY)
            boot = base.read(game.BOOT_ENTRY)
        targets = {}
        for lang in ("en", "vi"):
            tmap = game.load_and_validate_translations(lang)
            patched_metadata, _ = game.patch_global_metadata(metadata, tmap)
            patched_bundle = game.patch_bundle(bundle, lang, tmap)
            guid = hashlib.md5(patched_metadata).hexdigest()
            target = stage / f"{lang}.apk"
            game.repack_apk(str(game.ORIG_APK), str(target), {
                game.BUNDLE_ENTRY: patched_bundle,
                game.META_ENTRY: patched_metadata,
                game.BOOT_ENTRY: game.bump_build_guid(boot, guid),
                game.APPGUID_ENTRY: game.md5_to_uuid(guid).encode("utf-8"),
            })
            targets[lang] = target
            del patched_bundle, patched_metadata

        # Build local copies of the menu binaries from the shared source.
        native = stage / "native"
        native.mkdir()
        for name in ("build_native.py", "heagon_langmenu.cpp"):
            shutil.copyfile(shared / "native" / name, native / name)
        runpy.run_path(str(native / "build_native.py"), run_name="__main__")
        # The shared packer resolves both Java sources and native binaries from ROOT.
        shutil.copytree(shared / "java", stage / "java")
        packer.ROOT = stage
        os.environ[packer.KEY_PASS_ENV] = password
        staged = stage / output.name
        packer.build(SimpleNamespace(
            cn_apk=game.ORIG_APK, en_apk=targets["en"], vi_apk=targets["vi"],
            game_title="PvZ Golden Spatula", pack_version=version,
            menu_config=json.dumps(options), output_apk=staged,
            no_sign=False, verify_java=True,
        ))
        verify_apk(staged)
        game.copy_release_apk(staged, output)

    print(f"{output} | {output.stat().st_size} bytes | SHA-256 {game.sha256_file(output)}")


if __name__ == "__main__":
    main()
