# PvZ Golden Spatula v1.3.7 — All-in-One Multi-Language (`CN + EN + VI`) · Build `B.1.1`

## Highlights / Điểm nổi bật

- **One APK for All 3 Languages (`Tiếng Việt` · `English` · `简体中文`):** Download a single **`78.93 MB`** APK (+4.99 MB over CN-Raw, saving ~139 MB compared to 3 separate APKs) and switch freely between Vietnamese, English, and original Chinese inside the app.
- **Pure-Java UnityFS v8 Delta Engine + Official Unity OBB Mounting:**
  - **简体中文 (CN):** Instant launch using a 0-byte POSIX symlink to the base APK — zero extra storage.
  - **Tiếng Việt (VI) & English (EN):** Patches `data.unity3d` and `global-metadata.dat` in ~2 seconds on first launch (bit-exact SHA-256 verified), caches locally, and opens instantly on subsequent launches.
  - Built-in dark-themed Language Picker + draggable translucent corner pill (`VI` / `EN` / `中文`) to switch languages anytime with clean process restart.
- **100% Save-Safe In-Place Update:** Same package ID (`com.xzz.PlantsVsZombiesGoldenchess`), `versionCode=1`, and unified Release Keystore — install directly over `B.1.0` (`EN`, `VI`, or `CN-Raw`) without losing saves.
- **Real-Device Verified (TECNO LG8n · Android 12):** Full `VI ↔ EN ↔ CN` round-trip, Almanac `global-metadata.dat` refresh, `zipalign -p 4` & v1/v2/v3 signature verified, 0 crashes.

## Checksum & File Info

| File | Size | SHA-256 |
| :--- | ---: | :--- |
| `PvZ-GoldenSpatula-1.3.7-CN-EN-VI-B.1.1.apk` | `82,763,854` B (`78.93 MB`) | `ea89218b629bf8703e2b14a46bda1d1c4f71c8b4cd30dd985d13e13eef5466d2` |

- **Upstream Base APK (`v1.3.7`) SHA-256:** `4c569bfd9229dd2bacc1756c854c546c53319307ac037cb616f1eaec24adedda`
- **Unified Signing Certificate SHA-256:** `0240760843400889e49e0030ea741eace8e6e97d64b47c560d609438943339f2`

## Credits & Copyright Notice / Ghi công & Bản quyền

- **Full Credits & Official Sources:** [`CREDITS.md`](https://github.com/Heagon/plants-vs-zombies-golden-spatula-android/blob/main/CREDITS.md)
- **Original Fan-Game Creators:** **古见xzz (Gujian xzz)** ([Official Bilibili](https://space.bilibili.com/1440934753) · [v1.3.7 Showcase](https://www.bilibili.com/video/BV1JZdRBtEE2/)), **对不起贱笑了**, **是怪哉吖**
- **Android Localization & Multi-Language Packaging:** **Heagon** ([GitHub](https://github.com/Heagon))
- **Open-Source Tools:** [UnityPy](https://github.com/K0lb3/UnityPy) · [fontTools](https://github.com/fonttools/fonttools) · [Pillow](https://python-pillow.org/) · [uber-apk-signer](https://github.com/patrickfav/uber-apk-signer) · [Noto Sans](https://fonts.google.com/noto/specimen/Noto+Sans) (SIL OFL 1.1)
- **Trademark & Non-Commercial Notice:** *Plants vs. Zombies* is a registered trademark of **PopCap Games, Inc. / Electronic Arts Inc.** (<https://www.ea.com/games/plants-vs-zombies>). This is a **100% free, ad-free, non-commercial** fan localization; all original rights remain with their respective owners.
