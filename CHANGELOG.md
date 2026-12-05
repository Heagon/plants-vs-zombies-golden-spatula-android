# Changelog

All releases follow immutable `v<GameVersion>-B.<major>.<minor>` tagging (never overwriting prior APK assets).

## [`v1.3.7-B.1.7`](https://github.com/Heagon/plants-vs-zombies-golden-spatula-android/releases/tag/v1.3.7-B.1.7) — Fix Sun-shroom & Board Placement + Bond Icon Aliases (`All-in-One CN · EN · VI`)

- **Single Unified APK (`PvZ-GoldenSpatula-1.3.7-CN-EN-VI-B.1.7.apk`, `83,956,068` B / `80.07 MiB`):**
  - SHA-256: `6b1e8cf39d513e63ad959c4460a6f071ef8b2dd7fbfa3cc0d9a90e20e8e5f6fa`
  - **Root-Cause Fix for Sun-shroom (`Nấm Mặt Trời`) & Plant Placement:** Resolved all 17 localized synergy/bond icon sprite aliases per language across `BondDisplaySystem`, `Jbuimanager`, and `Plantsx` (fixing `ArgumentNullException: Icon cannot be null` on `Truy Đuổi`, `Đỡ Đòn`, `Đấu Sĩ`, `Ánh Kim`, `Vua Nấm`, `Lá Xanh`, `Xạ Thủ` inside `PlantingSystem.NotifyPlantPlaced`) and restored native `橄榄帽` / `铁桶` literals in `ZombieHealth.FadeOutRoutine`.
  - **HUD Fit & Asset Audit (`tools/verify_placement_assets.py`):** Shortened truncated Vietnamese HUD labels (`KN` / `Xạ Thủ`) and added strict pre-release checks covering every bond sprite and all 3 `Ygg_1`–`Ygg_3` Sun-shroom prefabs.
  - **Hardware QA Verified (`TECNO LG8n`):** Purchased and placed **Nấm Mặt Trời (`Ygg_1`)** and **Nấm Phun (`Xpg_1`)** cleanly on the lawn with `0` Unity `Failed to load sprite` or `ArgumentNullException` errors in `adb logcat`. ([Release Notes](RELEASE_NOTES-1.3.7-B.1.7.md))
- **Full Credits & Official Sources:** [`CREDITS.md`](CREDITS.md) — Original game by **古见xzz** (<https://space.bilibili.com/1440934753>), **对不起贱笑了**, **是怪哉吖**; *Plants vs. Zombies* © **EA / PopCap** (<https://www.ea.com/games/plants-vs-zombies>). Non-commercial fan localization.

## [`v1.3.7-B.1.5`](https://github.com/Heagon/plants-vs-zombies-golden-spatula-android/releases/tag/v1.3.7-B.1.5) — Options 2-Step Language Picker + Confirm/Cancel (`All-in-One CN · EN · VI`)

- **Single Unified APK (`PvZ-GoldenSpatula-1.3.7-CN-EN-VI-B.1.5.apk`, `83,956,054` B / `80.07 MiB`):**
  - SHA-256: `c0f1960df7e0ed0910b679c62edde98aeae5498726c7cf7a6a42946f1bf6256e`
  - Replaced the draggable floating corner language pill with an **in-game Options 2-step Language Picker + Confirm/Cancel `AlertDialog`**, showing the active language (`Language: English` / `Ngôn ngữ: Tiếng Việt` / `语言：简体中文`) on the Options button and `✓` on the active option.
  - Cancelling keeps the current session untouched; confirming cleanly invokes `:relaunch` with zero Android BAL aborts.
  - Real-device verified on TECNO LG8n (`install -r` save-safe): `EN -> Popup 1 -> Popup 2 -> CANCEL -> CONFIRM -> VI` (`XẺNG VÀNG` / `Ngôn ngữ: Tiếng Việt`). ([Release Notes](RELEASE_NOTES-1.3.7-B.1.5.md))
- **Full Credits & Official Sources:** [`CREDITS.md`](CREDITS.md) — Original game by **古见xzz** (<https://space.bilibili.com/1440934753>), **对不起贱笑了**, **是怪哉吖**; *Plants vs. Zombies* © **EA / PopCap** (<https://www.ea.com/games/plants-vs-zombies>). Non-commercial fan localization.

## `v1.3.7-B.1.1` — Unified Multi-Language APK (`CN + EN + VI` in 1 APK)

- **Single Unified APK (`PvZ-GoldenSpatula-1.3.7-CN-EN-VI-B.1.1.apk`, `82,763,854` B / `78.93 MB`):**
  - SHA-256: `ea89218b629bf8703e2b14a46bda1d1c4f71c8b4cd30dd985d13e13eef5466d2`
  - Combines **Tiếng Việt**, **English**, and **简体中文 (CN-Raw)** into a single download (+4.99 MB over CN-Raw instead of 218 MB across 3 separate APKs) using pure-Java UnityFS v8 binary delta patching (`UDLT`) + Unity OBB mounting + 0-byte POSIX symlink for CN.
  - Built-in dark-themed Language Picker on first launch + draggable translucent in-game corner pill (`VI` / `EN` / `中文`) to switch languages anytime with automatic process restart.
  - Same package ID (`com.xzz.PlantsVsZombiesGoldenchess`), `versionCode=1`, and unified Release Keystore — save-safe `adb install -r` over `B.1.0`.
  - Real-device verified on TECNO LG8n (Android 12): `VI ↔ EN ↔ CN` full round-trip, Almanac `global-metadata.dat` refresh, 0 crashes.
- **Full Credits & Official Sources:** [`CREDITS.md`](CREDITS.md) — Original game by **古见xzz** (<https://space.bilibili.com/1440934753>), **对不起贱笑了**, **是怪哉吖**; *Plants vs. Zombies* © **EA / PopCap** (<https://www.ea.com/games/plants-vs-zombies>). Non-commercial fan localization.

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
