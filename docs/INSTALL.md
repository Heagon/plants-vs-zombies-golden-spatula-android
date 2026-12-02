# Installation, Language Switching & Save Preservation Guide

## 1. Requirements
- **Device:** Android 5.1+ (`arm64-v8a` and `armeabi-v7a` both supported).
- **Storage:** ~150 MB free space.
- **Permissions:** Enable *Install unknown apps* for your browser or file manager.

## 2. Clean Installation
1. Download your preferred APK from [GitHub Releases](https://github.com/Heagon/plants-vs-zombies-golden-spatula-android/releases):
   - **English:** `PvZ-GoldenSpatula-1.3.7-EN-B.1.0.apk`
   - **Vietnamese (Việt hóa):** `PvZ-GoldenSpatula-1.3.7-VI-B.1.0.apk`
   - **Original Chinese (`CN-Raw`):** `PvZ-GoldenSpatula-1.3.7-CN-Raw-B.1.0.apk`
2. Tap the downloaded APK and choose **Install**.
3. Verify the SHA-256 checksum against the table in `README.md` or the GitHub Release notes.

> **Note if switching from an original upstream APK:** The upstream APK from Bilibili / 3839 is signed with the original author's certificate, whereas all three builds in this repository share Heagon's unified release certificate. Uninstall the upstream build once before installing any build from this repo; afterwards, you can freely switch between `CN-Raw`, `EN`, and `VI` in-place without uninstalling.

## 3. Updating In-Place & Switching Languages Without Losing Saves
All three builds (`EN`, `VI`, `CN-Raw`) share:
- The exact same Android package ID (`com.xzz.PlantsVsZombiesGoldenchess`)
- The exact same release signing certificate
- The exact same Android `versionCode` within each release
- Per-edition Unity IL2CPP cache invalidation (`unity_app_guid` + `boot.config` `build-guid`)

To switch between **English ↔ Vietnamese ↔ Chinese (`CN-Raw`)** or upgrade to a newer `B.x.y` build:
1. **Do NOT uninstall** the current app.
2. Simply install the new APK directly over the existing installation (or via `adb install -r <apk>`).
3. Launch the game — Unity automatically refreshes `global-metadata.dat` and `data.unity3d` while keeping your saved progress and achievements intact.
