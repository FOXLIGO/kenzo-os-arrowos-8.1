#!/system/bin/sh
if [ -z "$_KENZO_KSU" ] && [ -x /data/adb/ksu/bin/busybox ]; then
  export _KENZO_KSU=1
  exec /data/adb/ksu/bin/busybox runcon u:r:ksu:s0 /system/bin/sh "$0" "$@"
fi

apply_kenzo_tweaks() {
  PF="$(settings get global Phenotype_flags)"
  case "$PF" in
    *device_idle_constants*)
      NEW_PF="$(echo "$PF" | tr ":" "\n" | grep -vx "device_idle_constants" | tr "\n" ":" | sed "s/:$//")"
      settings put global Phenotype_flags "$NEW_PF"
      ;;
  esac
  DOZE_VAL="light_after_inactive_to=180000,light_pre_idle_to=180000,inactive_to=600000,sensing_to=0,locating_to=0,motion_inactive_to=300000,idle_after_inactive_to=300000"
  CUR_DOZE="$(settings get global device_idle_constants)"
  if [ "$CUR_DOZE" != "$DOZE_VAL" ]; then
    settings put global device_idle_constants "$DOZE_VAL"
  fi
  CUR_IME="$(settings get secure default_input_method)"
  if [ -z "$CUR_IME" ] || [ "$CUR_IME" = "null" ] || [ "$CUR_IME" = "com.android.inputmethod.latin/.LatinIME" ]; then
    ime enable helium314.keyboard/.latin.LatinIME >/dev/null 2>&1
    ime set helium314.keyboard/.latin.LatinIME >/dev/null 2>&1
    settings put secure enabled_input_methods "helium314.keyboard/.latin.LatinIME"
    settings put secure default_input_method "helium314.keyboard/.latin.LatinIME"
  fi
  SC="/sys/kernel/sound_control"
  if [ -d "$SC" ]; then
    [ -w "$SC/headphone_gain" ] && echo "2 2" > "$SC/headphone_gain"
    [ -w "$SC/speaker_gain" ] && echo "2" > "$SC/speaker_gain"
  fi
}

(
  while [ "$(getprop sys.boot_completed)" != "1" ]; do
    sleep 2
  done
  sleep 15
  apply_kenzo_tweaks
  sleep 60
  apply_kenzo_tweaks
  sleep 240
  apply_kenzo_tweaks
) &
