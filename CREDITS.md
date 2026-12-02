# Credits & Copyright Notice / Ghi Công Tác Giả & Bản Quyền

---

<a id="original-sources"></a>
## Nguồn chính chủ / Original sources / 原作者与来源

- [古见xzz · PvZ Golden Spatula (植物大战僵尸金铲铲版)](https://space.bilibili.com/1440934753)
- [古见xzz · PvZ Golden Spatula v1.3.7 showcase / 实机演示 (BV1JZdRBtEE2)](https://www.bilibili.com/video/BV1JZdRBtEE2/)
- [古见xzz · Almanac, Notice & Credits video / 图鉴·公告·制作者名单 (BV1ACPxeLE5w)](https://www.bilibili.com/video/BV1ACPxeLE5w/)
- [好游快爆 (3839) · Creator-listed Android distribution page (v1.3.7)](https://www.3839.com/a/179969.htm)
- [Plants vs. Zombies · EA / PopCap](https://www.ea.com/games/plants-vs-zombies)
- [Heagon · English & Vietnamese Android localization and packaging](https://github.com/Heagon)

**Nguồn font / Font provenance.** Body UI typography injects **Noto Sans Medium** (SIL Open Font License 1.1, bundled in `assets/licenses/NotoSans-OFL.txt`). Display headlines and localized texture artwork use the community font `PvZ2_VH_Bold.ttf`, whose upstream license/redistribution terms have not been independently verified.

### Quyền sử dụng / Rights and permissions / 权利与许可

Đây là bản Anh hóa và Việt hóa Android không chính thức do cộng đồng thực hiện. Toàn bộ quyền đối với thương hiệu, tài nguyên trò chơi gốc, nội dung do nhóm tác giả phát triển và các thành phần bên thứ ba thuộc các chủ thể tương ứng. Dẫn nguồn và phát hành miễn phí không thay thế quyền phân phối lại tệp APK hoặc tài nguyên. Nếu cần đính chính ghi công hoặc báo vấn đề về bản quyền, vui lòng [liên hệ qua GitHub Issues](https://github.com/Heagon/plants-vs-zombies-golden-spatula-android/issues).

This is an unofficial Android fan localization. Game assets, trademarks, and third-party materials remain the property of their respective rights holders. Attribution and free distribution do not grant a redistribution license. Review upstream creator permissions and the [EA policy for Plants vs. Zombies mods](https://help.ea.com/en/articles/plants-vs-zombies/mod-policy/) before redistributing game files.

本项目是非官方 Android 本地化版本。商标、游戏素材及第三方内容的权利均归各自权利人所有。署名与免费发布并不代表获得官方再分发许可。

---

## 1. Original Fan-Game Creators (Tác Giả Gốc)

This repository distributes **unofficial free English & Vietnamese Android localization builds** (plus a unified-signature `CN-Raw` Chinese build) of **Plants vs. Zombies: Golden Spatula / Auto Chess** (`植物大战僵尸金铲铲版` / `植物大战僵尸花园战棋`, v1.3.7).

All original gameplay mechanics, Auto Chess star-up/synergy/Hextech/equipment systems, art, UI, balancing, and upstream builds belong to their original creators:

- **古见xzz (Gujian xzz)** — Lead Creator & Developer of `植物大战僵尸金铲铲版` (PC / Android)
  - Official Bilibili Space: <https://space.bilibili.com/1440934753>
  - Official Community Channel: `pd99245230` (QQ Group: `782636495`)
- **对不起贱笑了** — Co-Creator / Development Team
- **是怪哉吖** — Co-Creator / Development Team

---

## 2. English & Vietnamese Android Localization

- **Localization, Typography, Texture Reconstruction & Release Packaging:** **Heagon** (<https://github.com/Heagon>)
- Scope:
  - 100% EN & VI localization across **806** deduplicated player-facing strings (`global-metadata.dat` IL2CPP v31 literals + `data.unity3d` MonoBehaviours across UI, Plants, Synergies/Bonds, Equipment, Hextech Augments, and Achievements).
  - Full Latin + Vietnamese glyph injection (`U+0020–U+024F` + `U+1EA0–U+1EFF`) into all embedded TrueType fonts (`AaErZhiYuan-2`, `FZJZJW`, `LiberationSans`, `Roboto-Bold`, `Super Funnel`, `Anton`, `Bangers`, `Oswald-Bold`).
  - `ResourceManager` icon/enhancement path aliasing so synergy icons (`Resources.Load("Icons/" + bondName)`) resolve seamlessly in English and Vietnamese.
  - Complete reconstruction & localization of all **26** baked UI & battle SFX textures (`Adventure`, `Survival`, `Puzzle`, `Mini-Games`, `Almanac`, `Achievements`, `Options`, `Help`, `Quit`, `Welcome Back`, `Logo`, `Ready/Set/Plant`, `Zombies Won`).
  - Unified signing certificate (`com.xzz.PlantsVsZombiesGoldenchess`), identical `versionCode`, and per-edition Unity metadata cache invalidation (`unity_app_guid` + `boot.config`) for save-safe in-place switching between `CN-Raw`, `EN`, and `VI`.

---

## 3. Open-Source Libraries & Tooling

- **[UnityPy](https://github.com/K0lb3/UnityPy)** — UnityFS bundle inspection, Font/Texture2D/ResourceManager patching, and LZ4 recompression.
- **[fontTools](https://github.com/fonttools/fonttools)** — TrueType glyph outline scaling and Vietnamese diacritic injection.
- **[Pillow](https://python-pillow.org/)**, **[NumPy](https://numpy.org/)**, & **[SciPy](https://scipy.org/)** — Inpainting and UI/SFX texture localization.
- **[uber-apk-signer](https://github.com/patrickfav/uber-apk-signer)** — Android APK v1/v2/v3 signing and Zipalign verification.
- **[Noto Sans](https://fonts.google.com/noto/specimen/Noto+Sans)** — SIL Open Font License 1.1 (`NotoSans-Medium.ttf`).

---

## 4. Trademark & Non-Commercial Disclaimer

- **Plants vs. Zombies** and all related franchise characters, plants, zombies, and base game assets are trademarks and copyrights of **PopCap Games, Inc. / Electronic Arts Inc.**
- This project is a **100% free, non-commercial, fan-made localization**. It contains **no ads, no paywalls, no telemetry, and no monetization**.
- Never pay for APKs anywhere. Always verify downloads against official creator channels and the SHA-256 checksums published in GitHub Releases.
