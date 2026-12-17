# Complete Debloat & Retained Package Manifest

Kenzo OS physically removes **`60` unwanted directories** (`50` stock ArrowOS/Qualcomm directories + `10` OpenGApps setup/TTS/sync directories) and replaces the outdated stock WebView (`67.0.3396.87`, `130.8 MB`) with **Cromite SystemWebView `138.0.7204.169`**.

All `50` ROM/Qualcomm directories are **permanently deleted inside `system.new.dat.br`** (`system_mod.img`), saving **`~88.4 MiB`** of bloat apps/services plus **`124.7 MiB`** of old WebView payload before `brotli` compression. The `10` OpenGApps setup directories are cleaned cleanly by `updater-script` after `backuptool.sh` restore on dirty flashes.

---

## Summary Count

| Category | Count | Method | Notes |
|---|---:|---|---|
| **Tier-1 Safe Stock Bloat** | `23` | Purged from `system.new.dat.br` | Unused legacy AOSP/Lineage apps & live wallpapers |
| **Tier-2 Approved Bloat** | `13` | Purged from `system.new.dat.br` | Wi-Fi-only / replacement apps (`Dialer`, `Contacts`, `Snap`, etc.) |
| **Dark Mode Overlays** | `5` | Purged from `system.new.dat.br` | Light mode only (all `21` `*Accent` overlays preserved) |
| **Telephony / CNE / DPM / IMS** | `9` | Purged from `system.new.dat.br` | Cellular-only Qualcomm services not needed on Wi-Fi |
| **OpenGApps Setup / Sync Bloat** | `10` | `delete_recursive` in `updater-script` | Cleaned if restored via `addon.d` dirty flash |
| **Replaced Web Engine** | `1` | Replaced in `system.new.dat.br` | Stock WebView `67` -> Cromite WebView `138.0.7204.169` |
| **Total Purged** | **`60` dirs** | — | Machine-readable list in [`configs/debloat_list.json`](../configs/debloat_list.json) |

---

## 1. Purged ROM & Qualcomm Directories (`50` in `system.new.dat.br`)

### Tier 1 — Legacy & Redundant System Apps (`23`)
| Path in `/system` | Component |
|---|---|
| `/system/app/AntHalService` | ANT+ wireless hardware service |
| `/system/app/BasicDreams` | Basic Android screensaver |
| `/system/app/BluetoothMidiService` | Bluetooth MIDI bridge |
| `/system/app/BookmarkProvider` | Legacy browser bookmark provider |
| `/system/app/Browser` | Stock Jelly AOSP web browser |
| `/system/app/BuiltInPrintService` | Built-in IPP print spooling service |
| `/system/app/CarrierDefaultApp` | Default cellular carrier notification handler |
| `/system/app/EasterEgg` | Android Oreo Easter Egg mini-game |
| `/system/app/Email` | Legacy AOSP Email client |
| `/system/app/LiveWallpapersPicker` | Live wallpaper chooser |
| `/system/app/OmniJaws` | Weather provider service |
| `/system/app/OpenWnn` | Japanese IME keyboard + native libs |
| `/system/app/Phonograph` | Stock music player |
| `/system/app/PhotoTable` | Photo screensaver |
| `/system/app/PicoTts` | Legacy offline text-to-speech engine |
| `/system/app/PrintRecommendationService` | Printer plugin discovery |
| `/system/app/PrintSpooler` | Android print queue UI |
| `/system/app/Simple-Gallery` | Preinstalled gallery APK (`13.88 MiB`) |
| `/system/app/WAPPushManager` | Cellular WAP push receiver |
| `/system/app/messaging` | Stock SMS/MMS messaging app (`7.62 MiB`) |
| `/system/priv-app/CallLogBackup` | Call history cloud backup |
| `/system/priv-app/EmergencyInfo` | ICE emergency lockscreen info |
| `/system/priv-app/stats` | ROM telemetry/stats reporter |

### Tier 2 — User-Approved Removals (`13`)
| Path in `/system` | Component |
|---|---|
| `/system/priv-app/Dialer` | Stock phone dialer (`11.05 MiB`) |
| `/system/priv-app/Contacts` | Stock contacts app (`7.08 MiB`) |
| `/system/priv-app/CellBroadcastReceiver` | Cellular emergency broadcasts (`6.14 MiB`) |
| `/system/priv-app/Snap` | Stock Snapdragon camera (`5.31 MiB`) |
| `/system/app/DeskClock` | Stock clock (`4.53 MiB`) |
| `/system/priv-app/StorageManager` | Smart storage cleanup helper (`4.40 MiB`) |
| `/system/app/Calendar` | Stock AOSP calendar (`2.22 MiB`) |
| `/system/priv-app/ManagedProvisioning` | Enterprise work-profile provisioning (`1.44 MiB`) |
| `/system/app/FM2` | FM radio app + native libs (`1.17 MiB`) |
| `/system/app/ExactCalculator` | Stock calculator (`0.64 MiB`) |
| `/system/app/DownloadProviderUi` | Downloads shortcut UI (core `DownloadProvider` kept) |
| `/system/priv-app/OneTimeInitializer` | Legacy first-boot helper |
| `/system/app/WallpaperBackup` | Wallpaper backup agent |

### Dark Mode Overlays (`5`)
- `/system/app/DuiDark`
- `/system/app/GBoardDark`
- `/system/app/SettingsDark`
- `/system/app/SystemDark`
- `/system/vendor/overlay/SysuiDarkTheme`

### Wi-Fi-Only Telephony / CNE / DPM / IMS (`9`)
- `/system/app/QtiTelephonyService`
- `/system/priv-app/CNEService` *(Qualcomm Connectivity Engine)*
- `/system/priv-app/CarrierConfig`
- `/system/priv-app/MmsService`
- `/system/priv-app/dpmserviceapp` *(Qualcomm Data Port Mapper)*
- `/system/priv-app/ims`
- `/system/priv-app/imssettings`
- `/system/priv-app/qcrilmsgtunnel`
- `/system/vendor/app/ims`

---

## 2. Cleaned OpenGApps Setup / Sync Bloat (`10` via `updater-script`)

- `/system/app/GoogleTTS`
- `/system/priv-app/GoogleFeedback`
- `/system/priv-app/GoogleBackupTransport`
- `/system/app/GoogleContactsSyncAdapter`
- `/system/app/GoogleCalendarSyncAdapter`
- `/system/priv-app/CarrierSetup`
- `/system/priv-app/GoogleOneTimeInitializer`
- `/system/priv-app/SetupWizard`
- `/system/priv-app/GmsCoreSetupPrebuilt`
- `/system/priv-app/GooglePartnerSetup`

---

## 3. Essential System & Google Components Kept Intact

To guarantee zero broken system frameworks, clean Wi-Fi/MTP/audio, and full Play Store compatibility:

- **Core ArrowOS & System Providers:** `Trebuchet` (Launcher), `LatinIME` (Keyboard), `Settings`, `SystemUI`, `DocumentsUI`, `DownloadProvider`, `CalendarProvider`, `ContactsProvider`, `MediaProvider`, `ExternalStorageProvider`, `MtpDocumentsProvider`, `HTMLViewer`, `UserDictionaryProvider`, `WallpaperCropper`, `MusicFX`, `CaptivePortalLogin`, `Bluetooth`, `KeyChain`, `PackageInstaller`, `FusedLocation`, `TeleService`/`Telecom`/`TelephonyProvider` *(retained cleanly to prevent SystemUI/Settings framework crashes)*.
- **Theme Accents:** All `21` ArrowOS `*Accent` overlays (`AmberAccent` through `YellowAccent`).
- **Core OpenGApps (when Pico GApps flashed):** `Phonesky` (Play Store), `PrebuiltGmsCorePix` (Google Play Services), `GoogleServicesFramework`, `GooglePackageInstaller`, `ConfigUpdater`, `GoogleExtServices`, `GoogleExtShared`.
