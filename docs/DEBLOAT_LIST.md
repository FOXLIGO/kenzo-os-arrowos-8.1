# Complete Debloat & Retained Package Manifest (Kenzo OS v2.0)

**Kenzo OS v2.0** builds on the `60` purged base directories (`50` ROM/Qualcomm directories baked out of `system.new.dat.br` + `10` OpenGApps setup/TTS/sync directories cleaned in `updater-script`) and adds **Phase A & B** slimming (`vim`, `17` unused accents, `186` stock audio files, `63` rare/CJK fonts, and stock `LatinIME`).

---

## Summary Count

| Category | Count | Method | Notes |
|---|---:|---|---|
| **Tier-1 Safe Stock Bloat** | `23` | Purged from `system.new.dat.br` | Unused legacy AOSP/Lineage apps & live wallpapers |
| **Tier-2 Approved Bloat** | `13` | Purged from `system.new.dat.br` | Wi-Fi-only / replacement apps (`Dialer`, `Contacts`, `Snap`, etc.) |
| **Dark Mode Overlays** | `5` | Purged from `system.new.dat.br` | Light mode only |
| **Telephony / CNE / DPM / IMS** | `9` | Purged from `system.new.dat.br` | Cellular-only Qualcomm services not needed on Wi-Fi |
| **OpenGApps Setup / Sync Bloat** | `10` | `delete_recursive` in `updater-script` | Cleaned if restored via `addon.d` dirty flash |
| **Phase A Extra Slimming (`v2.0`)** | `17` accents, `186` audio, `63` fonts, `vim` | Purged from `system.new.dat.br` | Kept `4` accents, `14` audio tones, `110` fonts (incl. Devanagari) |
| **Replaced Core Components** | `5` | Baked into `system.new.dat.br` | `Cromite WebView 138`, **`HeliBoard v4.2`**, `113` Mozilla CAs, `tzdata2026e`, `NotoColorEmoji v2.047` |
| **Total Base Dirs Purged** | **`60` dirs** | — | Machine-readable base list in [`configs/debloat_list.json`](../configs/debloat_list.json) |

---

## 1. Base Purged ROM & Qualcomm Directories (`50` in `system.new.dat.br`)

### Tier 1 — Legacy & Redundant System Apps (`23`)
`AntHalService`, `BasicDreams`, `BluetoothMidiService`, `BookmarkProvider`, `Browser`, `BuiltInPrintService`, `CarrierDefaultApp`, `EasterEgg`, `Email`, `LiveWallpapersPicker`, `OmniJaws`, `OpenWnn`, `Phonograph`, `PhotoTable`, `PicoTts`, `PrintRecommendationService`, `PrintSpooler`, `Simple-Gallery`, `WAPPushManager`, `messaging`, `priv-app/CallLogBackup`, `priv-app/EmergencyInfo`, `priv-app/stats`.

### Tier 2 — User-Approved Removals (`13`)
`priv-app/Dialer`, `priv-app/Contacts`, `priv-app/CellBroadcastReceiver`, `priv-app/Snap`, `DeskClock`, `priv-app/StorageManager`, `Calendar`, `priv-app/ManagedProvisioning`, `FM2`, `ExactCalculator`, `DownloadProviderUi`, `priv-app/OneTimeInitializer`, `WallpaperBackup`.

### Dark Mode Overlays (`5`)
`app/DuiDark`, `app/GBoardDark`, `app/SettingsDark`, `app/SystemDark`, `vendor/overlay/SysuiDarkTheme`.

### Wi-Fi-Only Telephony / CNE / DPM / IMS (`9`)
`app/QtiTelephonyService`, `priv-app/CNEService`, `priv-app/CarrierConfig`, `priv-app/MmsService`, `priv-app/dpmserviceapp`, `priv-app/ims`, `priv-app/imssettings`, `priv-app/qcrilmsgtunnel`, `vendor/app/ims`.

---

## 2. Phase A & B Extra Slimming (New in `v2.0`)
- **Removed `/system/app/LatinIME`** (`36.8 MB`) → replaced with **`HeliBoard v4.2`** (`/system/app/HeliBoard/`)
- **Removed `vim`:** `/system/usr/share/vim` and `/system/xbin/vim` (`1.6 MB`)
- **Removed `17` unused `*Accent` overlays:** `Amber`, `BlueGrey`, `Brown`, `Cyan`, `DeepOrange`, `DeepPurple`, `Green`, `Grey`, `Indigo`, `LightBlue`, `LightGreen`, `Lime`, `Orange`, `Pink`, `Purple`, `Red`, `Yellow`
- **Removed `186` stock audio files:**
  - `97` ringtones (`5` kept: `Ring_Synth_04`, `Orion`, `Andromeda`, `DreamTheme`, `Ring_Classic_02`)
  - `70` notifications (`5` kept: `pixiedust`, `Argon`, `Cobalt`, `Drip`, `F1_New_SMS`)
  - `19` alarms (`4` kept: `Alarm_Classic`, `Alarm_Beep_01`, `Oxygen`, `Platinum`)
  - All `19` UI sounds preserved
- **Removed `63` rare/CJK fonts** (incl. `NotoSansCJK-Regular.ttc`; pruned `64` matching `<family>` blocks from `fonts.xml`; kept all Latin, Roboto, Indian/Devanagari, Arabic, Hebrew, Thai, Symbols & Emoji — `110` total fonts)
- **Hygiene:** `updater-script` removes `/system/addon.d/99-magisk.sh` if present on dirty flash so legacy Magisk hooks never patch over SukiSU.

---

## 3. Cleaned OpenGApps Setup / Sync Bloat (`10` via `updater-script`)
`GoogleTTS`, `GoogleFeedback`, `GoogleBackupTransport`, `GoogleContactsSyncAdapter`, `GoogleCalendarSyncAdapter`, `CarrierSetup`, `GoogleOneTimeInitializer`, `SetupWizard`, `GmsCoreSetupPrebuilt`, `GooglePartnerSetup`.

---

## 4. Essential System & Google Components Kept Intact
- **Core System:** `Trebuchet` (Launcher), **`HeliBoard v4.2`** (Keyboard), rebranded `Settings`, `SystemUI`, `DocumentsUI`, `DownloadProvider`, `CalendarProvider`, `ContactsProvider`, `MediaProvider`, `ExternalStorageProvider`, `MtpDocumentsProvider`, `HTMLViewer`, `UserDictionaryProvider`, `WallpaperCropper`, `MusicFX`, `CaptivePortalLogin`, `Bluetooth`, `KeyChain`, `FusedLocation`, `TeleService`/`Telecom`/`TelephonyProvider` *(kept for framework stability)*.
- **Kept Accents (`4`):** `BlackAccent`, `BlueAccent`, `TealAccent`, `WhiteAccent`.
- **Core OpenGApps (when Pico flashed):** `Phonesky` (Play Store), `PrebuiltGmsCorePix` (GMS), `GoogleServicesFramework`, `GooglePackageInstaller`, `ConfigUpdater`, `GoogleExtServices`, `GoogleExtShared`.
