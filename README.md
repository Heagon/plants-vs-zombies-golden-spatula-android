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
  <a href="https://github.com/Heagon/plants-vs-zombies-golden-spatula-android/releases/tag/v1.3.7-B.1.7"><img src="https://img.shields.io/badge/Game%20Version-v1.3.7-2ea44f?style=flat-square" alt="v1.3.7"/></a>
  <a href="https://github.com/Heagon/plants-vs-zombies-golden-spatula-android/releases/tag/v1.3.7-B.1.7"><img src="https://img.shields.io/badge/Release-B.1.7-8957e5?style=flat-square" alt="Release B.1.7"/></a>
  <img src="https://img.shields.io/badge/Strings-806%20Localized-d29922?style=flat-square" alt="806 Strings"/>
  <img src="https://img.shields.io/badge/Textures-26%20Rebuilt-1f6feb?style=flat-square" alt="26 Textures"/>
  <img src="https://img.shields.io/badge/Arch-ARM64%20%2B%20ARMv7%20(Unity%202022.3)-6e7681?style=flat-square" alt="ARM64 + ARMv7"/>
</p>

</div>

---

<a id="downloads"></a>
## APK Downloads (`v1.3.7-B.1.7` · All-in-One `CN · EN · VI`)

One unified **`80.07 MiB` (`84.0 MB`)** APK combining **English**, **Vietnamese (`Tiếng Việt`)**, and **Original Simplified Chinese (`简体中文`)**. `B.1.7` fixes Sun-shroom (`Nấm Mặt Trời`) & board plant placement (`ArgumentNullException: Icon cannot be null` on `BondDisplaySystem` sprites) and fits HUD labels (`KN`, `Xạ Thủ`) cleanly. Open **Options** inside the game and tap the active-language button to pick a language with a **2-step Confirm / Cancel popup** (zero floating pills, clean `:relaunch`, save-safe over `B.1.5` / `B.1.1` / `B.1.0`).

| Edition | Package File | Size | Download |
| :--- | :--- | :---: | :---: |
| **All-in-One (`CN · EN · VI`)** · `B.1.7` | `PvZ-GoldenSpatula-1.3.7-CN-EN-VI-B.1.7.apk` | `80.07 MiB` (`84.0 MB`) | [<img src="assets/btn-dl-en-stable.svg" height="30" alt="Download All-in-One APK"/>](https://github.com/Heagon/plants-vs-zombies-golden-spatula-android/releases/download/v1.3.7-B.1.7/PvZ-GoldenSpatula-1.3.7-CN-EN-VI-B.1.7.apk) |

### Verify Checksums (`SHA-256`)

| File | Exact Byte Size | SHA-256 Checksum |
| :--- | :---: | :--- |
| `PvZ-GoldenSpatula-1.3.7-CN-EN-VI-B.1.7.apk` | `83,956,068` | `6b1e8cf39d513e63ad959c4460a6f071ef8b2dd7fbfa3cc0d9a90e20e8e5f6fa` |

- **Signing Certificate SHA-256:** `0240760843400889e49e0030ea741eace8e6e97d64b47c560d609438943339f2`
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
