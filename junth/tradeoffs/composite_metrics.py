import os
import csv
import json
import sys

TAU = {'M': 65536.0, 'L': 6000.0, 'E': 5.0, 'P': 4.5, 'A': 100.0}
WEIGHTS = {'M': 0.2, 'L': 0.2, 'E': 0.2, 'P': 0.2, 'A': 0.2}

def compute_metrics(csv_path):
    print("[*] Computing Composite Deployment Metrics...")
    
    if not os.path.exists(csv_path):
        print(f"[!] Error: {csv_path} not found.")
        sys.exit(1)
        
    runs = []
    with open(csv_path, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            runs.append(row)
            
    print(f"    -> Ingested {len(runs)} telemetry rows.")
    
    global_DRI = 0.0
    global_DRPQC = 0.0
    global_SCE = 0.0
    
    for row in runs:
        m = float(row['M_peak_bytes'])
        l = float(row['L_p99_ms'])
        e = float(row['E_mean_mJ'])
        p = float(row['P_tvla_max'])
        a = float(row['A_swap_p99_ms'])
        lam = float(row['lambda_bits'])
        
        # Guard against zero divisions
        epsilon = 1e-6
        m_guard = max(m, epsilon)
        l_guard = max(l, epsilon)
        e_guard = max(e, epsilon)
        p_guard = max(p, epsilon)
        a_guard = max(a, epsilon)
        
        # Indicator functions
        I_M = 1 if m <= TAU['M'] else 0
        I_L = 1 if l <= TAU['L'] else 0
        I_E = 1 if e <= TAU['E'] else 0
        I_P = 1 if p <= TAU['P'] else 0
        I_A = 1 if a <= TAU['A'] else 0
        
        # //! DRI_DISCRETE: conjunctive AND sum
        dri = 0.2 * (I_M + I_L + I_E + I_P + I_A)
        global_DRI += dri
        
        # //! DRPQC_CLAMP: [0,100]
        term_M = WEIGHTS['M'] * min(1.0, TAU['M'] / m_guard)
        term_L = WEIGHTS['L'] * min(1.0, TAU['L'] / l_guard)
        term_E = WEIGHTS['E'] * min(1.0, TAU['E'] / e_guard)
        term_P = WEIGHTS['P'] * min(1.0, TAU['P'] / p_guard)
        term_A = WEIGHTS['A'] * min(1.0, TAU['A'] / a_guard)
        
        drpqc = 100.0 * (term_M + term_L + term_E + term_P + term_A)
        drpqc = max(0.0, min(100.0, drpqc))
        global_DRPQC += drpqc
        
        # //! SCE_UNITS: bits·mJ⁻¹·ms⁻¹·KB⁻¹
        m_kb = m_guard / 1024.0
        sce = lam / (e_guard * l_guard * m_kb)
        global_SCE += sce
        
    num_runs = len(runs)
    avg_DRI = global_DRI / num_runs
    avg_DRPQC = global_DRPQC / num_runs
    avg_SCE = global_SCE / num_runs
    
    print(f"\n[*] Global Averaged Metrics:")
    print(f"    -> DRI(x):   {avg_DRI:.2f} [Discrete Interval]")
    print(f"    -> DRPQC(x): {avg_DRPQC:.2f} / 100")
    print(f"    -> SCE(x):   {avg_SCE:.6f} bits·mJ⁻¹·ms⁻¹·KB⁻¹")
    
    report = {
        "global_averages": {
            "DRI": avg_DRI,
            "DRPQC": avg_DRPQC,
            "SCE": avg_SCE
        },
        "thresholds": TAU,
        "telemetry_rows": num_runs
    }
    
    out_dir = os.path.dirname(csv_path)
    with open(os.path.join(out_dir, 'composite_metrics.json'), 'w') as f:
        json.dump(report, f, indent=4)
        
    print(f"\n[SUCCESS] composite_metrics.json exported to {out_dir}")

if __name__ == '__main__':
    csv_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../artifacts/cross_axis/unified_benchmarks.csv'))
    compute_metrics(csv_path)
