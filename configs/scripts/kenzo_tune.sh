#!/system/bin/sh
# Kenzo OS live boot tuning:
# Boeffla wakelock blocklist + subtle KCAL + Sound Control
# + Snapdragon 650 interactive governor + LZ4 ZRAM VM + Net/TCP tuning
# Wrapped in non-blocking subshell so init.qcom.post_boot.sh cannot overwrite.

(
  while [ "$(getprop sys.boot_completed)" != "1" ]; do
    sleep 2
  done
  sleep 15

  WL="/sys/class/misc/boeffla_wakelock_blocker/wakelock_blocker"
  [ -w "$WL" ] && echo "qcom_rx_wakelock;wlan_wow_wl;wlan_extscan_wl" > "$WL"

  KCAL="/sys/devices/platform/kcal_ctrl.0"
  if [ -d "$KCAL" ]; then
    [ -w "$KCAL/kcal_enable" ] && echo 1 > "$KCAL/kcal_enable"
    [ -w "$KCAL/kcal" ] && echo "256 256 256" > "$KCAL/kcal"
    [ -w "$KCAL/kcal_sat" ] && echo 265 > "$KCAL/kcal_sat"
    [ -w "$KCAL/kcal_cont" ] && echo 258 > "$KCAL/kcal_cont"
    [ -w "$KCAL/kcal_val" ] && echo 255 > "$KCAL/kcal_val"
  fi

  SC="/sys/kernel/sound_control"
  if [ -d "$SC" ]; then
    [ -w "$SC/headphone_gain" ] && echo "2 2" > "$SC/headphone_gain"
    [ -w "$SC/speaker_gain" ] && echo "2" > "$SC/speaker_gain"
  fi

  # 1. Cool & Snappy interactive governor (Snapdragon 650)
  C0="/sys/devices/system/cpu/cpu0/cpufreq/interactive"
  if [ -d "$C0" ]; then
    [ -w "$C0/go_hispeed_load" ] && echo 90 > "$C0/go_hispeed_load"
    [ -w "$C0/hispeed_freq" ] && echo 1017600 > "$C0/hispeed_freq"
    [ -w "$C0/target_loads" ] && echo "75 1017600:85 1305600:95" > "$C0/target_loads"
    [ -w "$C0/timer_rate" ] && echo 30000 > "$C0/timer_rate"
    [ -w "$C0/above_hispeed_delay" ] && echo 20000 > "$C0/above_hispeed_delay"
    [ -w "$C0/min_sample_time" ] && echo 40000 > "$C0/min_sample_time"
  fi

  C4="/sys/devices/system/cpu/cpu4/cpufreq/interactive"
  if [ -d "$C4" ]; then
    [ -w "$C4/go_hispeed_load" ] && echo 95 > "$C4/go_hispeed_load"
    [ -w "$C4/hispeed_freq" ] && echo 1113600 > "$C4/hispeed_freq"
    [ -w "$C4/target_loads" ] && echo "85 1113600:90 1382400:95" > "$C4/target_loads"
    [ -w "$C4/timer_rate" ] && echo 40000 > "$C4/timer_rate"
    [ -w "$C4/above_hispeed_delay" ] && echo "20000 1382400:40000" > "$C4/above_hispeed_delay"
    [ -w "$C4/min_sample_time" ] && echo 40000 > "$C4/min_sample_time"
  fi

  # 2. Optimal LZ4 ZRAM VM settings
  [ -w /proc/sys/vm/swappiness ] && echo 70 > /proc/sys/vm/swappiness
  [ -w /proc/sys/vm/page-cluster ] && echo 0 > /proc/sys/vm/page-cluster
  [ -w /proc/sys/vm/vfs_cache_pressure ] && echo 100 > /proc/sys/vm/vfs_cache_pressure
  [ -w /proc/sys/vm/dirty_background_ratio ] && echo 5 > /proc/sys/vm/dirty_background_ratio
  [ -w /proc/sys/vm/dirty_ratio ] && echo 20 > /proc/sys/vm/dirty_ratio

  # 3. FQ_CODEL & TCP tuning (guarded for Linux 3.10 compatibility)
  [ -w /proc/sys/net/core/default_qdisc ] && echo fq_codel > /proc/sys/net/core/default_qdisc
  if [ -w /proc/sys/net/ipv4/tcp_congestion_control ] && [ -r /proc/sys/net/ipv4/tcp_available_congestion_control ]; then
    AVAIL=$(cat /proc/sys/net/ipv4/tcp_available_congestion_control)
    case " $AVAIL " in
      *" bbr "*) echo bbr > /proc/sys/net/ipv4/tcp_congestion_control ;;
      *" westwood "*) echo westwood > /proc/sys/net/ipv4/tcp_congestion_control ;;
    esac
  fi
) &
