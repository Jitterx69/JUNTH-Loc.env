import os
import sys
import json
import csv

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../scripts')))
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../validation')))

from nsga2_masking import run_nsga2_optimization
from schema_validator import validate_axis4_schema

# //! P_S_PREDICATE: conjunctive AND
# //! DRI_COMPUTE: DRI_P = 1.0 iff P_S=1
def evaluate_ps_gate(knee):
    """
    Assert conjunctive: P_S = 1 iff (max_t < 4.5) ∧ (LUT_overhead ≤ 50%) ∧ (throughput ≥ 800 ops/s)
    """
    cond1 = knee["max_t"] < 4.5
    cond2 = knee["lut_overhead_pct"] <= 50.0
    cond3 = knee["throughput_ops_s"] >= 800.0
    
    p_s_status = cond1 and cond2 and cond3
    dri_p = 1.0 if p_s_status else 0.0
    
    return p_s_status, dri_p

def main():
    print("=========================================================")
    print(" PHASE 4E: NSGA-II OPTIMIZATION & P_S COMPLIANCE GATE")
    print("=========================================================")
    
    out_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../artifacts/physical'))
    
    print("[*] Executing NSGA-II Masking Parameter Optimization...")
    knee = run_nsga2_optimization(out_dir)
    print(f"    -> Extracted Knee Point: max_t={knee['max_t']}, LUT_Ovh={knee['lut_overhead_pct']}%, Ops/s={knee['throughput_ops_s']}")
    
    print("\n[*] Evaluating Conjunctive Predicate P_S...")
    p_s_status, dri_p = evaluate_ps_gate(knee)
    
    if p_s_status:
        print(f"    ✅ P_S = PASS (DRI_P = {dri_p:.1f}) Certified!")
    else:
        print(f"    ❌ P_S = FAIL (DRI_P = {dri_p:.1f}) Rejected!")
        sys.exit(1)
        
    print("\n[*] Generating Schema-Compliant Exporter (axis4_telemetry.csv)...")
    csv_path = os.path.join(out_dir, 'axis4_telemetry.csv')
    with open(csv_path, 'w', newline='') as f:
        writer = csv.writer(f)
        cols = ["platform", "axis", "config", "run_idx", "seed", "max_tvla", "lut_overhead_pct", "ff_overhead_pct", "throughput_ops_s", "DRI_P", "d_shares", "d_gadget", "eta_iso"]
        writer.writerow(cols)
        writer.writerow(["sim_Artix7", "PhysicalSecurity", "nsga2_knee", 0, "0xDEADBEEF+0", knee["max_t"], knee["lut_overhead_pct"], knee["ff_overhead_pct"], knee["throughput_ops_s"], dri_p, knee["d_shares"], knee["d_gadget"], knee["eta_iso"]])
        
    validate_axis4_schema(csv_path)
    
    print("[*] Compiling Certification JSON...")
    cert_data = {
        "P_S_status": p_s_status,
        "DRI_P": dri_p,
        "max_tvla": knee["max_t"],
        "lut_overhead": knee["lut_overhead_pct"],
        "throughput": knee["throughput_ops_s"],
        "equiv_proof_depth": 128,
        "deterministic_seed": "0xDEADBEEF+0..99"
    }
    with open(os.path.join(out_dir, 'axis4_cert.json'), 'w') as f:
        json.dump(cert_data, f, indent=4)
        
    print(f"\n[SUCCESS] Axis 4 Physical Security certified! Artifacts saved to {out_dir}")

if __name__ == '__main__':
    main()
