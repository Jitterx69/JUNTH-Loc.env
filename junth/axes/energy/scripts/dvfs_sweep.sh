#!/bin/bash
# JUNTH DVFS Sweep Protocol (Phase 3B)

echo "========================================================="
echo " PHASE 3B: DVFS SWEEP PROTOCOL & RAW ENERGY ACQUISITION"
echo "========================================================="

# Detect if we are on Apple Silicon (HARDWARE_ABSENT)
if [[ $(uname -m) == "arm64" && $(uname -s) == "Darwin" ]]; then
    echo "[!] FLAG: HARDWARE_ABSENT. cpufreq-set unavailable on macOS."
    echo "[*] Redirecting to simulation substrate dvfs_simulator.py..."
    python3 dvfs_simulator.py
    python3 aggregate_dvfs.py
    exit 0
fi

FREQS=(600 800 1000 1200 1500)
RUNS=30

# Thermal Governor Isolation
echo performance | sudo tee /sys/devices/system/cpu/cpu*/cpufreq/scaling_governor >/dev/null

echo "freq_mhz,voltage_v,run_idx,energy_mj,cycles,timestamp" > ../../../../artifacts/energy/dvfs_sweep.csv

for FREQ in "${FREQS[@]}"; do
    sudo cpufreq-set -f ${FREQ}000
    sleep 0.01 # STABILISE_MS=10
    
    VOLT=$(vcgencmd measure_volts core | grep -o '[0-9.]*')
    
    if [[ "$VOLT" == "0.0" ]]; then
        echo "FATAL: Voltage reads 0.0. Thermal sensor disconnected."
        exit 1
    fi
    
    for IDX in $(seq 1 $RUNS); do
        # Hardware trigger hook
        python3 ../src/mlkem_trigger.py --seed "0xDEADBEEF+$IDX" >> ../../../../artifacts/energy/dvfs_sweep.csv
    done
done

python3 aggregate_dvfs.py
