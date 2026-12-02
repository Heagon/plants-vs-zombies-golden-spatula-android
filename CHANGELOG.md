# Changelog

All releases follow immutable `v<GameVersion>-B.<major>.<minor>` tagging (never overwriting prior APK assets).

## `v1.3.7-B.1.0` — Initial EN / VI / CN-Raw Release

- **Upstream Base:** 植物大战僵尸金铲铲版 (*Plants vs. Zombies: Golden Spatula / Auto Chess*) `v1.3.7` by **古见xzz** (<https://space.bilibili.com/1440934753>), with **对不起贱笑了** & **是怪哉吖**.
  - Upstream APK SHA-256: `4c569bfd9229dd2bacc1756c854c546c53319307ac037cb616f1eaec24adedda`
- **Full Localization (`EN` & `VI`):**
  - Translated all **806** unique player-facing strings (`473` IL2CPP v31 `global-metadata.dat` literals + `1,061` text slots across `731` MonoBehaviours covering UI, Plants, Synergies/Bonds, Equipment, Hextech Augments, and Achievements) with 0 leftover CJK and 100% placeholder/rich-text tag parity.
  - Protected `103` non-player literals (Unity debug logs, .NET calendar/Unicode tables) and skipped `SwfClipAsset`.
- **Vietnamese & Latin Typography:**
  - Injected full Latin + Vietnamese glyphs (`U+0020–U+024F` + `U+1EA0–U+1EFF`) into all **8** embedded TrueType fonts (`AaErZhiYuan-2`, `FZJZJW`, `LiberationSans`, `Roboto-Bold`, `Super Funnel`, `Anton`, `Bangers`, `Oswald-Bold`) with 0 missing codepoints.
- **Asset & Runtime Stability:**
  - Added `102` translated path aliases to `globalgamemanagers` `ResourceManager.m_Container` while preserving original Chinese paths so synergy icons (`Resources.Load("Icons/" + bondName)`) load cleanly in EN & VI.
  - Rebuilt all **26** baked UI & battle SFX textures at exact original dimensions (`Adventure`, `Survival`, `Puzzle`, `Mini-Games`, `Almanac`, `Achievements`, `Options`, `Help`, `Quit`, `Welcome Back`, `Logo`, `Ready/Set/Plant`, `Zombies Won`).
- **Save-Safe Three-Edition Packaging:**
  - Published all 3 editions (`EN`, `VI`, `CN-Raw`) under the exact same package ID (`com.xzz.PlantsVsZombiesGoldenchess`), unified signing certificate, and identical `versionCode`, with per-edition `unity_app_guid` & `boot.config` cache refresh.
