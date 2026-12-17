# Prebuilt SystemWebView Payload

`webview.apk` is **excluded from Git tracking** via `.gitignore` because the dual-arch (`arm64-v8a` + `armeabi-v7a`) Cromite SystemWebView APK is `275,433,696` bytes (`262.7 MiB`), exceeding GitHub's `100 MiB` per-file Git object limit.

- **Included Prebuilt in Release ZIP:** `ArrowOS-8.1-kenzo-FINAL.zip` in [GitHub Releases](../../releases) already bakes this exact APK directly inside `system.new.dat.br` at `/system/app/webview/webview.apk`.
- **Rebuilding from Source:** Download **Cromite SystemWebView** (`com.android.webview`, `arm64 + arm` multi-arch build with `minSdkVersion <= 27`, tested on `138.0.7204.169` / `versionCode 720416901` / `targetSdk 35`) from the official Cromite releases and place it here as `configs/system/app/webview/webview.apk` before running `scripts/build_slim_sys.py`.
  > Note: Chromium/Cromite builds `v139+`/`v153+` raised `minSdkVersion` to `29` (Android 10) and will fail to parse on Android 8.1 Oreo (`SDK 27`). Always use a build with `minSdk <= 27`.
