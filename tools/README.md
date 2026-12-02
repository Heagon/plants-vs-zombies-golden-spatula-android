# Build Scripts & Localization Source (`tools/`)

This folder contains the reproducible Python build pipeline used to produce the `EN`, `VI`, and `CN-Raw` APKs from the unmodified upstream `v1.3.7` APK:

- `build_golden_spatula.py` — End-to-end builder (translation validation, IL2CPP v31 `global-metadata.dat` rebuild, TrueType Latin/Vietnamese glyph injection, `ResourceManager` icon path aliasing, MonoBehaviour 4-byte binary splicing, 26-texture replacement, LZ4 bundle verification, cache GUID bump, and unified signing).
- `generate_textures.py` — Generates all 26 localized EN & VI UI/SFX textures at exact original dimensions with QA contact sheets.
- `repack.py` — Compression-preserving, 4-byte/4096-byte aligned APK repacker with selective signature stripping.
- `audit_apks.py` — Automated post-build verifier (alignment, v1/v2/v3 signature, unified cert fingerprint, cache GUID, CJK audit, and `ResourceManager` alias count).
- `../translations/translations_master.json` — Master 806-entry EN/VI localization dictionary.
- `../translations/glossary.md` — Shared synergy, plant, equipment, and Auto Chess terminology guide.
