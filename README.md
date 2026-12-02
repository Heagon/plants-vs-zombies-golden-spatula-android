# PvZ Golden Spatula Android APK – English & Việt hóa

Unofficial **Plants vs. Zombies: Golden Spatula / Auto Chess** (`植物大战僵尸金铲铲版`) Android APK downloads in **English**, **Vietnamese (Việt hóa)**, and **Original Chinese (`CN-Raw`)**.

[Download APK](#downloads) · [Install guide](docs/INSTALL.md) · [Tiếng Việt](README.vi.md) · [简体中文](README.cn.md) · [Credits & original sources](CREDITS.md#original-sources) · [Build history](CHANGELOG.md)

<div align="center">

<img src="assets/hero-en.svg" alt="Plants vs. Zombies: Golden Spatula — Android Edition" width="100%"/>

<br/>

<p>
  <a href="README.md"><img src="assets/lang-en-active.svg" alt="English" height="36"/></a>&nbsp;
  <a href="README.vi.md"><img src="assets/lang-vi.svg" alt="Bản Việt Hóa" height="36"/></a>&nbsp;
  <a href="README.cn.md"><img src="assets/lang-cn.svg" alt="简体中文" height="36"/></a>
</p>

<p>
  <a href="https://github.com/Heagon/plants-vs-zombies-golden-spatula-android/releases/tag/v1.3.7-B.1.0"><img src="https://img.shields.io/badge/Game%20Version-v1.3.7-2ea44f?style=flat-square" alt="v1.3.7"/></a>
  <a href="https://github.com/Heagon/plants-vs-zombies-golden-spatula-android/releases/tag/v1.3.7-B.1.0"><img src="https://img.shields.io/badge/Release-B.1.0-8957e5?style=flat-square" alt="Release B.1.0"/></a>
  <img src="https://img.shields.io/badge/Strings-806%20Localized-d29922?style=flat-square" alt="806 Strings"/>
  <img src="https://img.shields.io/badge/Textures-26%20Rebuilt-1f6feb?style=flat-square" alt="26 Textures"/>
  <img src="https://img.shields.io/badge/Arch-ARM64%20%2B%20ARMv7%20(Unity%202022.3)-6e7681?style=flat-square" alt="ARM64 + ARMv7"/>
</p>

</div>

---

<a id="downloads"></a>
## APK Downloads

The `v1.3.7-B.1.0` release includes all three APKs (`EN`, `VI`, and `CN-Raw`). The `CN-Raw` build keeps all original Chinese text, textures, and `global-metadata.dat` 100% untouched while sharing the same unified signing certificate so you can switch languages in-place without losing saves.

| Edition | Package File | Size | Download |
| :--- | :--- | :---: | :---: |
| **English** · `B.1.0` | `PvZ-GoldenSpatula-1.3.7-EN-B.1.0.apk` | `72.15 MiB` | [<img src="assets/btn-dl-en-stable.svg" height="30" alt="Download EN"/>](https://github.com/Heagon/plants-vs-zombies-golden-spatula-android/releases/download/v1.3.7-B.1.0/PvZ-GoldenSpatula-1.3.7-EN-B.1.0.apk) |
| **Vietnamese** · `B.1.0` | `PvZ-GoldenSpatula-1.3.7-VI-B.1.0.apk` | `72.16 MiB` | [<img src="assets/btn-dl-vi-stable.svg" height="30" alt="Download VI"/>](https://github.com/Heagon/plants-vs-zombies-golden-spatula-android/releases/download/v1.3.7-B.1.0/PvZ-GoldenSpatula-1.3.7-VI-B.1.0.apk) |
| **Chinese Raw** · `B.1.0` | `PvZ-GoldenSpatula-1.3.7-CN-Raw-B.1.0.apk` | `73.94 MiB` | [<img src="assets/btn-dl-cn-stable.svg" height="30" alt="Download CN-Raw"/>](https://github.com/Heagon/plants-vs-zombies-golden-spatula-android/releases/download/v1.3.7-B.1.0/PvZ-GoldenSpatula-1.3.7-CN-Raw-B.1.0.apk) |

### Verify Checksums (`SHA-256`)

| File | Exact Byte Size | SHA-256 Checksum |
| :--- | :---: | :--- |
| `PvZ-GoldenSpatula-1.3.7-EN-B.1.0.apk` | `75,652,182` | `f43986fd5b1c9e25baf2a0f96e650d38dbc92ae820820709d4cb078cc583ce84` |
| `PvZ-GoldenSpatula-1.3.7-VI-B.1.0.apk` | `75,660,375` | `90c7caa30c601903a50bf78bef2e7f12b6a2e202232f2e789e670844c860f998` |
| `PvZ-GoldenSpatula-1.3.7-CN-Raw-B.1.0.apk` | `77,532,166` | `d1dc5dd90251f4372387964fee2ca289bd7da71f7b53fb8cda630e3689cc090d` |

---

## Highlights & Engineering Coverage

- **100% Text Localization (`806 / 806` Strings):** Translated every Plant skill & Almanac description, Synergy/Bond bonus, Equipment & Radiant Artifact effect, Hextech Augment, Achievement, Shop/Reroll HUD, and menu prompt across both `global-metadata.dat` (`473` literals) and `data.unity3d` (`1,061` slots across `731` MonoBehaviours).
- **Full Vietnamese & Latin Typography (`8` Fonts):** Injected full Latin + Vietnamese diacritics (`U+0020–U+024F` + `U+1EA0–U+1EFF`) into all 8 embedded TrueType fonts (`AaErZhiYuan-2`, `FZJZJW`, `LiberationSans`, `Roboto-Bold`, `Super Funnel`, `Anton`, `Bangers`, `Oswald-Bold`) with 0 missing glyphs.
- **26 Localized UI & Battle SFX Textures:** Rebuilt all menu stone buttons, highlight glows, wood signs, Almanac book, Achievement pedestal, Options header, `READY / SET / PLANT!`, and `THE ZOMBIES ATE YOUR BRAINS!` at exact original dimensions.
- **Save-Safe Language Switching:** Unified package ID (`com.xzz.PlantsVsZombiesGoldenchess`), unified signing certificate, identical `versionCode`, and `ResourceManager` icon path aliasing. Verified on physical Android hardware (`TECNO LG8n`, Android 12) across all game modes and `CN-Raw → EN → VI → CN-Raw` in-place switching.

---

## Screenshots (Real Device Verification)

| Main Menu (`EN`) | Almanac (`EN`) | Live Battle (`EN`) |
| :---: | :---: | :---: |
| <img src="screenshots/en_01_menu.png" alt="EN Menu" width="280"/> | <img src="screenshots/en_02_almanac.png" alt="EN Almanac" width="280"/> | <img src="screenshots/en_03_battle.png" alt="EN Battle" width="280"/> |
| **Main Menu (`VI`)** | **Almanac (`VI`)** | **Achievements (`VI`)** |
| <img src="screenshots/vi_01_menu.png" alt="VI Menu" width="280"/> | <img src="screenshots/vi_02_almanac.png" alt="VI Almanac" width="280"/> | <img src="screenshots/vi_03_achieve.png" alt="VI Achievements" width="280"/> |

---

## Documentation

- [Installation, Language Switching & Save Preservation Guide](docs/INSTALL.md)
- [Technical Coverage Audit (`v1.3.7`)](docs/COVERAGE.md)
- [Build Scripts & Localization Source (`tools/`)](tools/README.md)
- [Full Credits & Copyright Disclaimer](CREDITS.md)

---

## Credits & Copyright Notice

- **Original Creators:** **古见xzz (Gujian xzz)** (<https://space.bilibili.com/1440934753>), together with co-creators **对不起贱笑了** and **是怪哉吖**. Official v1.3.7 showcase: <https://www.bilibili.com/video/BV1JZdRBtEE2/> · Creator-listed Android page: <https://www.3839.com/a/179969.htm>.
- **EN / VI Localization & Packaging:** **Heagon** (<https://github.com/Heagon>), built with open-source tooling (`UnityPy`, `fontTools`, `Pillow`, `NumPy`, `SciPy`, `uber-apk-signer`).
- **Trademark Disclaimer:** *Plants vs. Zombies* is a trademark of **PopCap Games / Electronic Arts** (<https://www.ea.com/games/plants-vs-zombies>). This project is strictly a **free, non-commercial fan translation** — never pay for APKs anywhere. See [`CREDITS.md`](CREDITS.md) for complete acknowledgments.
