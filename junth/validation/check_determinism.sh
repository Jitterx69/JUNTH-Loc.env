#!/bin/bash
set -e

echo "========================================================="
echo " PHASE 8B: DETERMINISTIC REPRODUCIBILITY HARNESS"
echo "========================================================="

cd /Users/jitterx/Desktop/Junth-Loc.env-repo/junth

echo "[*] Execution 1..."
python3 benchmarks/harness.py --seed 0xDEADBEEF --runs 30
hash1=$(sha256sum ../artifacts/cross_axis/unified_benchmarks.csv | awk '{print $1}')

echo "[*] Execution 2..."
python3 benchmarks/harness.py --seed 0xDEADBEEF --runs 30
hash2=$(sha256sum ../artifacts/cross_axis/unified_benchmarks.csv | awk '{print $1}')

# //! HASH_VERIFY: sha256sum deterministic
if [ "$hash1" == "$hash2" ]; then
    echo "[+] DETERMINISM_PASS: $hash1"
    echo "{\"status\": \"DETERMINISM_PASS\", \"hash\": \"$hash1\"}" > ../artifacts/validation/determinism_gate.json
else
    echo "[!] DRIFT_DETECTED: $hash1 != $hash2"
    exit 1
fi
