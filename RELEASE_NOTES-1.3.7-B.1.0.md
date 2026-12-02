# PvZ Golden Spatula v1.3.7 — Build `B.1.0` (English · Tiếng Việt · 中文原版)

Unofficial free Android release of **Plants vs. Zombies: Golden Spatula / Auto Chess** (`植物大战僵尸金铲铲版` v1.3.7) with all three language editions (`EN`, `VI`, `CN-Raw`) sharing the same package ID (`com.xzz.PlantsVsZombiesGoldenchess`), unified signing certificate, and identical `versionCode` for save-preserving in-place switching.

## Downloads & SHA-256 Verification

| Edition | APK Filename | Exact Size (Bytes) | SHA-256 |
| :--- | :--- | :---: | :--- |
| **English (`EN`)** | `PvZ-GoldenSpatula-1.3.7-EN-B.1.0.apk` | `75,652,182` (`72.15 MiB`) | `f43986fd5b1c9e25baf2a0f96e650d38dbc92ae820820709d4cb078cc583ce84` |
| **Vietnamese (`VI`)** | `PvZ-GoldenSpatula-1.3.7-VI-B.1.0.apk` | `75,660,375` (`72.16 MiB`) | `90c7caa30c601903a50bf78bef2e7f12b6a2e202232f2e789e670844c860f998` |
| **Original Chinese (`CN-Raw`)** | `PvZ-GoldenSpatula-1.3.7-CN-Raw-B.1.0.apk` | `77,532,166` (`73.94 MiB`) | `d1dc5dd90251f4372387964fee2ca289bd7da71f7b53fb8cda630e3689cc090d` |

- **Upstream Source APK (`v1.3.7`) SHA-256:** `4c569bfd9229dd2bacc1756c854c546c53319307ac037cb616f1eaec24adedda` (MD5: `E6D49B06D995ADC9CB34B218599ABC57`, `75,080,391` bytes)

## What's Included in `v1.3.7-B.1.0`

- **100% EN & VI Localization (`806 / 806` strings):** Translated every Plant skill & Almanac description, Synergy/Bond bonus, Equipment & Radiant Artifact, Hextech Augment, Achievement, Shop/Reroll HUD, and menu dialog across `global-metadata.dat` (`473` literals) and `data.unity3d` (`1,061` slots across `731` MonoBehaviours), with `103` technical/debug/calendar literals safely protected.
- **Full Latin + Vietnamese Typography (`8` TrueType fonts):** Injected full `U+0020–U+024F` + `U+1EA0–U+1EFF` glyphs with NFC normalization and 0 missing codepoints.
- **26 Rebuilt UI & Battle SFX Textures:** Localized all menu stone buttons, highlight glows, wood signs, Almanac book, Achievement pedestal, Options header, `READY / SET / PLANT!`, and `THE ZOMBIES ATE YOUR BRAINS!` at exact original dimensions.
- **ResourceManager Path Aliasing:** Added `150` translated `Texture2D + Sprite` aliases in `globalgamemanagers` `ResourceManager.m_Container` while preserving original Chinese paths so synergy icons load cleanly in EN & VI.
- **2-Round Real-Device QA (`TECNO LG8n`, Android 12):** Verified all playable modes (`Adventure`, `Puzzle / Training Camp`, `Survival / Pool Beta`), Almanac, Achievements, Options, Pause Menu, live battle, and full `CN-Raw → EN → VI → CN-Raw` in-place switching with 0 crashes / 0 Unity exceptions.

## Credits & Copyright Disclaimer

- **Original Creators:** **古见xzz (Gujian xzz)** (<https://space.bilibili.com/1440934753>) with co-creators **对不起贱笑了** and **是怪哉吖**. Official v1.3.7 showcase: <https://www.bilibili.com/video/BV1JZdRBtEE2/> · Creator-listed 3839 page: <https://www.3839.com/a/179969.htm>.
- **EN / VI Localization & Packaging:** **Heagon** (<https://github.com/Heagon>), built with open-source tooling (`UnityPy`, `fontTools`, `Pillow`, `NumPy`, `SciPy`, `uber-apk-signer`).
- **Trademark & Non-Commercial Notice:** *Plants vs. Zombies* is a trademark of **PopCap Games / Electronic Arts** (<https://www.ea.com/games/plants-vs-zombies>). This is a **100% free, non-commercial fan translation** — never pay for APKs. Full attribution: [`CREDITS.md`](https://github.com/Heagon/plants-vs-zombies-golden-spatula-android/blob/main/CREDITS.md).
