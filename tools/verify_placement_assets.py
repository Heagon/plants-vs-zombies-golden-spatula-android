"""Reconstruct and audit the placement assets from a signed multilang APK."""

import argparse
import io
import json
import subprocess
import struct
import re
import zipfile
from collections import Counter, defaultdict
from pathlib import Path
from tempfile import TemporaryDirectory

import UnityPy
from PIL import ImageFont
from UnityPy.classes import PPtr

from build_golden_spatula import (
    ALLOW_MB_CLASSES, ASCII_LOWER, BUNDLE_ENTRY, CJK_RE, HUD_BEST_FIT, JAVA_EXE,
    META_ENTRY, OBJECT_NAME_LITERALS, ORIG_APK, PLACEHOLDER_RE, ROOT, TAG_RE, WORK,
    load_and_validate_translations, patch_hud_best_fit, plant_fields, read_unity_string,
    splice_framed_strings,
)

# v1.3.7 metadata literal slots for the board bond names. These drive the
# initialized display keys independently of the serialized Plantsx lists.
BOND_LITERAL_IDS = (
    9189, 9191, 9212, 9379, 9383, 9415, 9417, 9501, 9531,
    9556, 9559, 9562, 9570, 9601, 9607, 9613, 9627,
)
PLACEMENT_CLASSES = {
    "PlantingSystem", "PlantManager", "PlantsJ", "SjplantManager", "SuijiCard", "Card",
    "BondDisplaySystem", "Jbuimanager", "BondItemUI",
}
VI_HUD_LABELS = {"出售": "Bán", "经验": "KN", "射手": "Xạ Thủ"}
VI_BONDS = {"Truy Đuổi", "Đỡ Đòn", "Đấu Sĩ", "Ánh Kim", "Xạ Thủ"}


def objects(bundle):
    return {(obj.assets_file.name, obj.path_id): obj for obj in UnityPy.load(bundle).objects}


def script_name(obj, scripts):
    file_id, path_id = struct.unpack_from("<iq", obj.get_raw_data(), 16)
    file = obj.assets_file
    name = file.name if file_id == 0 else file.externals[file_id - 1].path.rsplit("/", 1)[-1]
    return scripts.get((name, path_id))


def literal_bytes(metadata):
    off, size, data, data_size = struct.unpack_from("<IIII", metadata, 8)
    assert off + size <= len(metadata) and data + data_size <= len(metadata)
    for length, index in struct.iter_unpack("<II", metadata[off:off + size]):
        assert index + length <= data_size
        yield metadata[data + index:data + index + length]


def check_text(source, localized):
    assert not CJK_RE.search(localized), localized
    assert Counter(PLACEHOLDER_RE.findall(source)) == Counter(PLACEHOLDER_RE.findall(localized))
    tags = TAG_RE.findall(localized.lower())
    assert Counter(TAG_RE.findall(source.lower())) == Counter(tags)
    stack = []
    for tag in tags:
        name = re.match(r"</?([a-z]+)", tag)[1]
        if tag.startswith("</"):
            assert stack and stack.pop() == name, localized
        else:
            stack.append(name)
    assert not stack, localized


def hud_size(rect):
    width, height = rect.m_SizeDelta.x, rect.m_SizeDelta.y
    stretch_x = rect.m_AnchorMax.x - rect.m_AnchorMin.x
    stretch_y = rect.m_AnchorMax.y - rect.m_AnchorMin.y
    if stretch_x or stretch_y:
        parent_width, parent_height = hud_size(rect.m_Father.deref().read())
        width += stretch_x * parent_width
        height += stretch_y * parent_height
    return width, height


def check_hud_fit(obj, raw, label):
    def read_reference(offset):
        file_id, path_id = struct.unpack_from("<iq", raw, offset)
        return PPtr(m_FileID=file_id, m_PathID=path_id, assetsfile=obj.assets_file).deref().read()

    game_object = read_reference(0)
    rect = next(pair.component.deref().read() for pair in game_object.m_Component
                if pair.component.deref().type.name == "RectTransform")
    width, height = hud_size(rect)
    font_size, _, best_fit, minimum = struct.unpack_from("<4i", raw, 100)
    # At the smallest permitted size the entire label must fit on one line.
    font = ImageFont.truetype(io.BytesIO(bytes(read_reference(88).m_FontData)),
                              minimum if best_fit else font_size)
    left, top, right, bottom = font.getbbox(label)
    text_width = max(right, font.getlength(label)) - min(left, 0)
    text_height = max(bottom - top, sum(font.getmetrics()))
    assert text_width <= width and text_height <= height, (label, text_width, text_height, width, height)


def verify_localization(base_bundle, base_meta, bundle, metadata, translations, lang):
    base, localized = objects(base_bundle), objects(bundle)
    assert base.keys() == localized.keys(), "Unity object identities changed"
    scripts = {key: obj.read().m_ClassName for key, obj in base.items() if obj.type.name == "MonoScript"}
    counts = Counter()
    plant_bonds = set()
    sample_plants = set()
    for key, obj in base.items():
        target = localized[key]
        kind = obj.type.name
        assert target.type.name == kind, key
        before, after = obj.get_raw_data(), target.get_raw_data()
        if kind == "MonoBehaviour":
            cls = script_name(obj, scripts)
            if cls == "Plantsx":
                old, new = plant_fields(before), plant_fields(after)
                assert old[:3] == new[:3], (key, old[:3], new[:3])
                assert before[:old[6]] == after[:new[6]], key
                assert before[old[8]:] == after[new[8]:], key
                assert len(old[5]) == len(new[5])
                for src, dst in zip([*old[3:5], *old[5]], [*new[3:5], *new[5]], strict=True):
                    assert dst == translations.get(src, src), (key, src, dst)
                    if lang != "cn":
                        check_text(src, dst)
                plant_bonds.update(old[5])
                if old[0].startswith(("Ygg_", "Peashooter")):
                    sample_plants.add(old[0])
                counts["plant components"] += 1
            elif key in HUD_BEST_FIT:
                assert cls == "Text", key
                if lang != "cn":
                    translated, _ = splice_framed_strings(before, translations)
                    assert patch_hud_best_fit(translated, HUD_BEST_FIT[key]) == after, key
                original_label, _ = read_unity_string(before, 144)
                label, _ = read_unity_string(after, 144)
                assert label == translations.get(original_label, original_label), (key, label)
                if lang == "vi":
                    assert label == VI_HUD_LABELS[original_label], (key, label)
                check_hud_fit(target, after, label)
                counts["HUD labels"] += 1
            elif cls not in ALLOW_MB_CLASSES:
                assert before == after, (cls, key)
                if cls in PLACEMENT_CLASSES:
                    counts["placement/shop components"] += 1
                    if cls in {"BondDisplaySystem", "Jbuimanager", "BondItemUI"}:
                        counts[cls] += 1
        elif kind == "ResourceManager":
            original_entries = obj.read_typetree()["m_Container"]
            entries = target.read_typetree()["m_Container"]
            resource_file = target.assets_file
        elif kind not in {"Font", "Texture2D"}:
            assert before == after, (kind, key)
            if kind in {"GameObject", "TagManager"}:
                counts[kind] += 1

    assert {"Ygg_1", "Ygg_2", "Ygg_3"} <= sample_plants
    assert any(plant.startswith("Peashooter") for plant in sample_plants)
    assert all(counts[cls] for cls in ("BondDisplaySystem", "Jbuimanager", "BondItemUI"))
    assert counts["HUD labels"] == len(HUD_BEST_FIT)
    assert entries[:len(original_entries)] == original_entries, "Base resource paths or pointers changed"
    paths = defaultdict(set)
    for path, pointer in entries:
        file_id, path_id = pointer["m_FileID"], pointer["m_PathID"]
        if not path.startswith("icons/"):
            continue
        assert path_id and 0 <= file_id <= len(resource_file.externals), (path, pointer)
        file_name = resource_file.name if file_id == 0 else Path(resource_file.externals[file_id - 1].path).name
        obj = localized[(file_name, path_id)]
        if obj.type.name == "Sprite":
            assert obj.read().m_RD.texture.deref().type.name == "Texture2D", (path, pointer)
            paths[path].add((file_name, path_id))

    base_literals = list(literal_bytes(base_meta))
    localized_literals = list(literal_bytes(metadata))
    runtime_bonds = {base_literals[i].decode(): localized_literals[i].decode() for i in BOND_LITERAL_IDS}
    assert len(runtime_bonds) == len(BOND_LITERAL_IDS) and runtime_bonds.keys() == plant_bonds
    if lang == "vi":
        assert VI_BONDS <= set(runtime_bonds.values()), VI_BONDS - set(runtime_bonds.values())
    for bond, translated in sorted(runtime_bonds.items()):
        assert translated == translations.get(bond, bond), (bond, translated)
        source = paths[f"icons/{bond.lower()}"]
        assert len(source) == 1, (lang, bond, source)
        for name in {translated.lower(), translated.translate(ASCII_LOWER)}:
            alias = paths[f"icons/{name}"]
            assert source == alias, (lang, bond, translated, name, source, alias)
    counts["bond Sprite mappings"] = len(runtime_bonds)
    counts["placement repro prefabs"] = len(sample_plants)
    counts["base resource entries"] = len(original_entries)

    header_end, = struct.unpack_from("<I", base_meta, 8)
    for pair in range(24, header_end, 8):
        old_offset, old_size = struct.unpack_from("<II", base_meta, pair)
        new_offset, new_size = struct.unpack_from("<II", metadata, pair)
        assert old_size == new_size
        assert base_meta[old_offset:old_offset + old_size] == metadata[new_offset:new_offset + new_size]
    for before, after in zip(base_literals, localized_literals, strict=True):
        source = before.decode("utf-8")
        if source in translations and source not in OBJECT_NAME_LITERALS:
            target = after.decode("utf-8")
            assert target == translations[source]
            check_text(source, target)
            counts["localized literals"] += 1
        else:
            assert before == after, source
            if source in OBJECT_NAME_LITERALS:
                counts["protected object-name literals"] += 1
    print(f"{lang.upper()} placement and locale audit passed: {dict(counts)}", flush=True)


def verify_apk(apk_path: Path) -> None:
    """Use the on-device Java patcher implementation on the release's deltas."""
    with zipfile.ZipFile(ORIG_APK) as base, zipfile.ZipFile(apk_path) as apk:
        base_bundle, base_meta = base.read(BUNDLE_ENTRY), base.read(META_ENTRY)
        cn_bundle, cn_meta = apk.read(BUNDLE_ENTRY), apk.read(META_ENTRY)
        assert (cn_bundle, cn_meta) == (base_bundle, base_meta), "Embedded CN content changed"
        config = json.loads(apk.read("assets/multilang/config.json"))
    verify_localization(base_bundle, base_meta, cn_bundle, cn_meta, {}, "cn")

    sources = ROOT.parent / "unity_multilang/java/src/com/heagon/multilang"
    with TemporaryDirectory(prefix="placement-audit-", dir=WORK) as scratch:
        work = Path(scratch)
        subprocess.run([
            JAVA_EXE.with_name("javac.exe"), "-encoding", "UTF-8", "-d", work,
            *sorted(sources.glob("*.java")),
        ], check=True)
        for lang in ("en", "vi"):
            reconstructed = work / f"{lang}.zip"
            result = subprocess.run([
                JAVA_EXE, "-Xmx128m", "-cp", work, "com.heagon.multilang.MultiLangPatcher",
                apk_path, lang, reconstructed, config["languages"][lang]["metaSha256"],
            ], stdout=subprocess.PIPE)
            result.check_returncode()
            with zipfile.ZipFile(reconstructed) as patched:
                verify_localization(
                    base_bundle, base_meta, patched.read(BUNDLE_ENTRY), patched.read(META_ENTRY),
                    load_and_validate_translations(lang, save_snapshot=False), lang,
                )
            reconstructed.unlink()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("apk", type=Path)
    verify_apk(parser.parse_args().apk)
