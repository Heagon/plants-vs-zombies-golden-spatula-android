# PvZ Golden Spatula `v1.3.7` — All-in-One Multi-Language (`CN + EN + VI`) · Build `B.1.5`

## Highlights / Điểm nổi bật

- **One Unified APK for All 3 Languages (`Tiếng Việt` · `English` · `简体中文`):** Single **`80.07 MiB` (`84.0 MB`)** APK combining Vietnamese, English, and original Chinese with Pure-Java UnityFS v8 binary delta patching + Unity OBB mounting + 0-byte CN symlink.
- **In-Game `OPTIONS` 2-Step Language Picker + Confirm/Cancel (`UnityPlayerActivity`):**
  - Removed the draggable floating corner language pill from gameplay screens for an unobstructed board.
  - Inside **Options (`OPTIONS` / `CÀI ĐẶT` / `选项`)**, tap the active-language button (`Language: English`, `Ngôn ngữ: Tiếng Việt`, or `语言：简体中文`) to open **Popup 1** (active marked `✓` + Cancel) followed by **Popup 2 (Confirm / Cancel)**.
  - Cancelling keeps your game untouched; confirming cleanly invokes `:relaunch` with **zero Android BAL aborts**.
- **100% Save-Safe In-Place Update:** Same package ID (`com.xzz.PlantsVsZombiesGoldenchess`), `versionCode=1`, and unified Release Keystore — install directly over `B.1.0` / `B.1.1` without losing saves.
- **Hardware QA Verified (`TECNO LG8n`, Android 12):** Verified zero floating pill, active-language button, Popup 1, Popup 2 Cancel, Confirm `EN -> VI` clean `:relaunch` into `XẺNG VÀNG` / `Ngôn ngữ: Tiếng Việt`, `0` crashes.

## Checksum & File Info

| File | Exact Byte Size | Size | SHA-256 |
| :--- | :---: | :---: | :--- |
| `PvZ-GoldenSpatula-1.3.7-CN-EN-VI-B.1.5.apk` | `83,956,054` B | `80.07 MiB` (`84.0 MB`) | `c0f1960df7e0ed0910b679c62edde98aeae5498726c7cf7a6a42946f1bf6256e` |

- **Upstream Base APK (`v1.3.7`) SHA-256:** `4c569bfd9229dd2bacc1756c854c546c53319307ac037cb616f1eaec24adedda`
- **Unified Signing Certificate SHA-256:** `0240760843400889e49e0030ea741eace8e6e97d64b47c560d609438943339f2`

## Credits & Copyright Notice / Ghi công & Bản quyền

- **Full Credits & Official Sources:** [`CREDITS.md`](https://github.com/Heagon/plants-vs-zombies-golden-spatula-android/blob/main/CREDITS.md)
- **Original Fan-Game Creators:** **古见xzz (Gujian xzz)** ([Official Bilibili](https://space.bilibili.com/1440934753) · [v1.3.7 Showcase](https://www.bilibili.com/video/BV1JZdRBtEE2/) · [Almanac & Credits](https://www.bilibili.com/video/BV1ACPxeLE5w/) · [3839 Official Page](https://www.3839.com/a/179969.htm)), **对不起贱笑了**, **是怪哉吖**
- **Android Localization & Multi-Language Packaging:** **Heagon** (<https://github.com/Heagon>)
- **Open-Source Tools:** [UnityPy](https://github.com/K0lb3/UnityPy) · [fontTools](https://github.com/fonttools/fonttools) · [Pillow](https://python-pillow.org/) · [uber-apk-signer](https://github.com/patrickfav/uber-apk-signer)
- **Trademark & Non-Commercial Notice:** *Plants vs. Zombies* is a registered trademark of **PopCap Games, Inc. / Electronic Arts Inc.** (<https://www.ea.com/games/plants-vs-zombies>). This is a **100% free, ad-free, non-commercial** fan localization; all original rights remain with their respective owners.
