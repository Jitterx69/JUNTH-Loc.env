#!/bin/bash
# POSIX Telemetry Daemon for JUNTH Energy Axis

LOGFILE="/var/log/junth_energy.log"
mkdir -p $(dirname $LOGFILE) 2>/dev/null || LOGFILE="./junth_energy.log"

echo "run_idx,timestamp,power_mW,energy_mJ" > $LOGFILE

trap "echo 'Graceful SIGTERM shutdown received'; exit 0" SIGTERM SIGINT

RUN_IDX=0
while true; do
    TIMESTAMP=$(date +%s)
    # Mocking read_power execution payload for daemon logging
    MOCK_POWER=$(awk -v min=450 -v max=550 'BEGIN{srand(); print min+rand()*(max-min)}')
    MOCK_ENERGY=$(awk -v p=$MOCK_POWER 'BEGIN{print p * 1.0}')
    
    echo "$RUN_IDX,$TIMESTAMP,$MOCK_POWER,$MOCK_ENERGY" >> $LOGFILE
    
    RUN_IDX=$((RUN_IDX+1))
    sleep 1
done
