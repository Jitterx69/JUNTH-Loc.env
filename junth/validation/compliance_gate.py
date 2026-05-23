import os
import sys
import json
import csv
import math

def main():
    print("=========================================================")
    print(" PHASE 8A: JUNTH COMPLIANCE GATE & DRI ENGINE")
    print("=========================================================")
    
    csv_path = '/Users/jitterx/Desktop/Junth-Loc.env-repo/artifacts/cross_axis/unified_benchmarks.csv'
    out_path = '/Users/jitterx/Desktop/Junth-Loc.env-repo/artifacts/validation/compliance_report.json'
    
    # Read metrics
    metrics = {'M': [], 'L': [], 'E': [], 'P': [], 'A': []}
    lambda_bits = 128
    
    try:
        with open(csv_path, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                m = float(row['M_peak_bytes'])
                l = float(row['L_p99_ms'])
                e = float(row['E_mean_mJ'])
                p = float(row['P_tvla_max'])
                a = float(row['A_swap_p99_ms'])
                lam = int(row['lambda_bits'])
                
                if m > 0: metrics['M'].append(m)
                if l > 0: metrics['L'].append(l)
                if e > 0: metrics['E'].append(e)
                if p > 0: metrics['P'].append(p)
                if a > 0: metrics['A'].append(a)
                lambda_bits = lam
    except Exception as e:
        print(f"Error reading CSV: {e}")
        sys.exit(1)

    # Use robust maximums for absolute compliance bounding
    M_val = max(metrics['M']) if metrics['M'] else 1e9
    L_val = max(metrics['L']) if metrics['L'] else 1e9
    E_val = max(metrics['E']) if metrics['E'] else 1e9
    P_val = max(metrics['P']) if metrics['P'] else 1e9
    A_val = max(metrics['A']) if metrics['A'] else 1e9

    tau = {'M': 65536.0, 'L': 6000.0, 'E': 5.0, 'P': 4.5, 'A': 100.0}
    vals = {'M': M_val, 'L': L_val, 'E': E_val, 'P': P_val, 'A': A_val}
    
    # Compute Indicators
    I = {}
    for k in tau:
        I[k] = 1 if vals[k] <= tau[k] else 0

    # //! DRI_DISCRETE: Σ I_i /5
    dri_raw = sum(I.values()) / 5.0
    # Floating-point drift guard
    if abs(dri_raw - round(dri_raw, 1)) > 1e-12:
        print("[!] FATAL: DRI_COMPUTE_FAIL (Floating-point drift detected)")
        sys.exit(1)
    DRI = round(dri_raw, 1)

    # Compute DRPQC
    w_i = 0.2
    drpqc_raw = 0.0
    for k in tau:
        val = vals[k] if vals[k] > 0 else 1e-9
        drpqc_raw += w_i * min(1.0, tau[k] / val)
    DRPQC = min(100.0, max(0.0, 100.0 * drpqc_raw))

    # Compute SCE
    # //! SCE_UNITS: bits·mJ⁻¹·ms⁻¹·KB⁻¹
    M_KB = vals['M'] / 1024.0
    denom = (vals['E'] * vals['L'] * M_KB)
    if denom == 0:
        denom = 1e-9
    SCE = lambda_bits / denom

    report = {
        "status": "COMPLIANT" if DRI == 1.0 else "NON_COMPLIANT",
        "DRI": DRI,
        "DRPQC": round(DRPQC, 4),
        "SCE": SCE,
        "axes": {},
        "trace": "0xDEADBEEF+0..N"
    }

    print(f"[*] Evaluated Telemetry (Worst-case bounds):")
    
    # //! CONJUNCTIVE: P⃗=(1,1,1,1,1) required
    P_vec = []
    has_failure = False
    
    for k in tau:
        status = "PASS" if I[k] == 1 else "FAIL"
        delta = tau[k] - vals[k]
        report["axes"][k] = {
            "value": vals[k],
            "threshold": tau[k],
            "delta": delta,
            "status": status
        }
        P_vec.append(I[k])
        print(f"    -> {k}: {vals[k]:.4f} (τ={tau[k]}) | Δ={delta:+.4f} | {status}")
        if I[k] == 0:
            has_failure = True

    print(f"\n[*] Conjunctive Gate Vector P⃗ = {tuple(P_vec)}")
    print(f"[*] Computed DRI   : {DRI:.1f}")
    print(f"[*] Computed DRPQC : {DRPQC:.2f} / 100")
    print(f"[*] Computed SCE   : {SCE:.4e} bits·mJ⁻¹·ms⁻¹·KB⁻¹")
    
    with open(out_path, 'w') as f:
        json.dump(report, f, indent=4)
        
    print(f"\n[+] Compliance report exported to: {out_path}")

    if has_failure:
        print("\n[!] FATAL: Conjunctive Compliance Gate Failed. Aborting.")
        sys.exit(1)
        
    print("\n✅ JUNTH COMPLIANCE CERTIFIED.")
    sys.exit(0)

if __name__ == '__main__':
    main()
