#!/system/bin/sh
[ -w /sys/module/adreno_idler/parameters/adreno_idler_active ] && echo N > /sys/module/adreno_idler/parameters/adreno_idler_active
