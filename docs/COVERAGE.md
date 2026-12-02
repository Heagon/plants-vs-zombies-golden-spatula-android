# Technical Localization Coverage Audit (`v1.3.7`)

## Upstream Source Provenance
- **Original Game:** 植物大战僵尸金铲铲版 (*Plants vs. Zombies: Golden Spatula / Auto Chess*) `v1.3.7`
- **Original Creator:** 古见xzz (<https://space.bilibili.com/1440934753>) with 对不起贱笑了 & 是怪哉吖
- **Package ID:** `com.xzz.PlantsVsZombiesGoldenchess`
- **Engine:** Unity `2022.3.56f1c1` · IL2CPP v31 · UnityFS (`data.unity3d`) · `arm64-v8a` + `armeabi-v7a`
- **Upstream APK Size:** `75,080,391` bytes
- **Upstream MD5:** `E6D49B06D995ADC9CB34B218599ABC57`
- **Upstream SHA-256:** `4c569bfd9229dd2bacc1756c854c546c53319307ac037cb616f1eaec24adedda`

## Localization Coverage Summary
| Layer | Scope | Status |
| :--- | :--- | :--- |
| **String Catalog** | `806 / 806` unique player-facing strings (`473` IL2CPP metadata literals + `1,061` text slots across `731` MonoBehaviours) | **100%** (0 empty, 0 leftover CJK, 100% placeholder & rich-text tag parity) |
| **Protected Identifiers** | `103` non-player literals in `global-metadata.dat` (Unity debug logs, .NET calendar/Unicode tables, `SwfClipAsset` skipped) | **Protected** |
| **Embedded TrueType Fonts** | `8` TrueType fonts (`AaErZhiYuan-2`, `FZJZJW`, `LiberationSans`, `Roboto-Bold`, `Super Funnel`, `Anton`, `Bangers`, `Oswald-Bold`) injected with full Latin + Vietnamese (`U+0020–U+024F` + `U+1EA0–U+1EFF`) | **100% Glyph Coverage** (`0` missing EN/VI codepoints) |
| **ResourceManager Path Aliasing** | `102` translated aliases added to `globalgamemanagers` `ResourceManager.m_Container` (`icons/<bond>`, `enhancements/...`) while preserving original CN paths | **Verified** (`585 -> 687` entries) |
| **Baked UI & Battle SFX Textures** | `26 / 26` textures rebuilt at exact original dimensions (`Adventure`, `Survival`, `Puzzle`, `Mini-Games`, `Almanac`, `Achievements`, `Options`, `Help`, `Quit`, `Welcome Back`, `Logo`, `Ready/Set/Plant`, `Zombies Won`) | **100%** (manifest-gated) |
| **APK Alignment & Signing** | 4-byte `STORED` alignment, v1/v2/v3 unified signature (`uber-apk-signer`), `unity_app_guid` + `boot.config` cache refresh | **Passed** (`0` alignment errors) |
