#!/usr/bin/env bash
# //! SET_E: fail-fast pipeline
set -e

echo "========================================================="
echo " RUNNING ALL PHASE 7 FORMAL PROOFS"
echo "========================================================="

cd "$(dirname "$0")"

echo ">> Running 7A (LightKEM)"
python3 lightkem_proof_runner.py

echo ">> Running 7B (FastBoot/DVFS)"
python3 fastboot_accuracy.py
python3 energy_dvfs_bound.py

echo ">> Running 7C (DilithiumShield/TVLA)"
python3 tvla_bound.py

echo ">> Running 7D (CryptoAgile TLA+/ProVerif)"
python3 cryptoagile_proofs.py

echo ">> Running 7E (Aggregation)"
python3 proof_aggregator.py

echo ""
echo "✅ ALL PROOFS EXECUTED AND BUNDLED SUCCESSFULLY."
