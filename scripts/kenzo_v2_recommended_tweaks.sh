#!/system/bin/sh
# Optional Kenzo OS v2.0 Recommended Post-Boot Tweaks Preset
# Run once via root shell (ADB or Termux) or copy desired lines to /data/adb/service.d/
# Safe on Xiaomi Redmi Note 3 (kenzo / kate) with Kenzo-OS Kernel v1.1 or v2.0.

set -e

echo "=== Applying Kenzo OS v2.0 Optional Tweaks ==="

# 1. Snappier 0.5x UI animation scales
settings put global window_animation_scale 0.5
settings put global transition_animation_scale 0.5
settings put global animator_duration_scale 0.5
echo "[OK] Animation scales set to 0.5x"

# 2. Tighter Doze standby constants (note: GMS Phenotype may sync defaults on Wi-Fi)
settings put global device_idle_constants \
  "light_after_inactive_to=180000,light_pre_idle_to=180000,inactive_to=600000,sensing_to=0,locating_to=0,motion_inactive_to=300000,idle_after_inactive_to=300000"
echo "[OK] Doze constants applied"

# 3. Safe Boeffla Wi-Fi wakelock blocker (only if supported by kernel)
WL="/sys/class/misc/boeffla_wakelock_blocker/wakelock_blocker"
if [ -w "$WL" ]; then
  echo "qcom_rx_wakelock;wlan_wow_wl;wlan_extscan_wl" > "$WL"
  echo "[OK] Boeffla safe wakelock blocklist applied"
fi

# 4. Subtle KCAL display tuning (neutral white balance, slight vivid/contrast bump)
KCAL="/sys/devices/platform/kcal_ctrl.0"
if [ -d "$KCAL" ]; then
  [ -w "$KCAL/kcal_enable" ] && echo 1 > "$KCAL/kcal_enable"
  [ -w "$KCAL/kcal" ] && echo "256 256 256" > "$KCAL/kcal"
  [ -w "$KCAL/kcal_sat" ] && echo 265 > "$KCAL/kcal_sat"
  [ -w "$KCAL/kcal_cont" ] && echo 258 > "$KCAL/kcal_cont"
  [ -w "$KCAL/kcal_val" ] && echo 255 > "$KCAL/kcal_val"
  echo "[OK] Subtle KCAL profile applied"
fi

# 5. Clean +2 dB Sound Control boost (audio HAL resets on boot — re-apply after boot if wanted)
SC="/sys/kernel/sound_control"
if [ -d "$SC" ]; then
  [ -w "$SC/headphone_gain" ] && echo "2 2" > "$SC/headphone_gain"
  [ -w "$SC/speaker_gain" ] && echo "2" > "$SC/speaker_gain"
  echo "[OK] Sound Control +2 dB boost applied"
fi

# 6. Optional: limit heavy background app spam (edit package name as needed)
# cmd appops set com.alphainventor.filemanager RUN_IN_BACKGROUND ignore

echo "=== Done! ==="
