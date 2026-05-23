#!/bin/bash
# JUNTH ESP32-S3 Sweep Protocol Mirror (Phase 3B)

echo "========================================================="
echo " PHASE 3B: ESP32-S3 CROSS-PLATFORM MIRROR"
echo "========================================================="

if [[ $(uname -s) == "Darwin" ]]; then
    echo "[!] FLAG: HARDWARE_ABSENT. ESP32 UART unconnected."
    exit 0
fi

# Uses ESP-IDF to mirror the RPi sweep protocol via serial flash
idf.py build flash monitor
# rtc_clk_cpu_freq_get() and cpu_freq_set() are invoked inside the firmware
