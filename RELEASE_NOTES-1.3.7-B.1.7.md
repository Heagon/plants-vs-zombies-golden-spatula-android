# PvZ Golden Spatula `v1.3.7` — All-in-One Multi-Language (`CN + EN + VI`) · Build `B.1.7`

## What's Fixed & Highlights · Sửa Lỗi & Điểm Nổi Bật

- **Fixed Sun-shroom (`Nấm Mặt Trời`) & Board Plant Placement (`build_golden_spatula.py`, `verify_placement_assets.py`):**
  - Resolved missing localized synergy/bond icon sprite aliases (`Truy Đuổi`, `Đỡ Đòn`, `Đấu Sĩ`, `Ánh Kim`, `Vua Nấm`, `Lá Xanh`, `Xạ Thủ`) so all `17` bond sprites per language (`BondDisplaySystem` / `Jbuimanager` / `Plantsx`) resolve cleanly without throwing `ArgumentNullException: Icon cannot be null` inside `PlantingSystem.NotifyPlantPlaced`.
  - Eliminated board lockups where placing **Nấm Mặt Trời (`Ygg_1`)** left `Loại Cây` stuck at `0/3`, rendered blank white bond icons, and snapped subsequent plants back to staging slots.
  - Restored protected native lookup literals (`橄榄帽`, `铁桶` in `ZombieHealth.FadeOutRoutine`) and shortened truncated Vietnamese HUD labels (`KN`, `Xạ Thủ` via `translations/overrides_vi.json`) to fit serialized UI rectangles cleanly.
- **Unified All-in-One APK (`Tiếng Việt` · `English` · `简体中文`) + 2-Step Options Picker:**
  - Single **`80.07 MiB` (`84.0 MB`)** APK with Pure-Java UnityFS v8 binary delta patching + Unity OBB mounting + 0-byte CN symlink, **Options** 2-step Confirm / Cancel language picker, zero floating corner pill, and **100% save-safe in-place updates** (`install -r`).
- **Hardware QA Verified (`TECNO LG8n`, Android 12):** Verified live purchase and grass-tile placement of **Nấm Mặt Trời (`Ygg_1(Clone)`)** alongside **Nấm Phun (`Xpg_1(Clone)`)** with **zero** `Failed to load sprite` or `ArgumentNullException` errors in `adb logcat`, working `Ánh Kim Lv. 1` / `Vua Nấm Lv. 2` / `Đấu Sĩ Lv. 1` icons, and clean `KN` / `Đổi` HUD labels.

## Checksum & File Info

| File | Exact Byte Size | Size | SHA-256 |
| :--- | :---: | :---: | :--- |
| `PvZ-GoldenSpatula-1.3.7-CN-EN-VI-B.1.7.apk` | `83,956,068` B | `80.07 MiB` (`84.0 MB`) | `6b1e8cf39d513e63ad959c4460a6f071ef8b2dd7fbfa3cc0d9a90e20e8e5f6fa` |

- **Upstream Base APK (`v1.3.7`) SHA-256:** `4c569bfd9229dd2bacc1756c854c546c53319307ac037cb616f1eaec24adedda`
- **Unified Signing Certificate SHA-256:** `0240760843400889e49e0030ea741eace8e6e97d64b47c560d609438943339f2`

## Credits & Copyright Notice / Ghi công & Bản quyền

- **Full Credits & Official Sources:** [`CREDITS.md`](https://github.com/Heagon/plants-vs-zombies-golden-spatula-android/blob/main/CREDITS.md)
- **Original Fan-Game Creators:** **古见xzz (Gujian xzz)** ([Official Bilibili](https://space.bilibili.com/1440934753) · [v1.3.7 Showcase](https://www.bilibili.com/video/BV1JZdRBtEE2/) · [Almanac & Credits](https://www.bilibili.com/video/BV1ACPxeLE5w/) · [3839 Official Page](https://www.3839.com/a/179969.htm)), **对不起贱笑了**, **是怪哉吖**
- **Android Localization & Multi-Language Packaging:** **Heagon** (<https://github.com/Heagon>)
- **Open-Source Tools:** [UnityPy](https://github.com/K0lb3/UnityPy) · [fontTools](https://github.com/fonttools/fonttools) · [Pillow](https://python-pillow.org/) · [uber-apk-signer](https://github.com/patrickfav/uber-apk-signer)
- **Trademark & Non-Commercial Notice:** *Plants vs. Zombies* is a registered trademark of **PopCap Games, Inc. / Electronic Arts Inc.** (<https://www.ea.com/games/plants-vs-zombies>). This is a **100% free, ad-free, non-commercial** fan localization; all original rights remain with their respective owners.
