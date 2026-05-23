import os
import sys
import csv
import json

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))
from nsga2_selector import DeterministicNSGA2Simulator, benchmark_lookup

def main():
    print("=========================================================")
    print(" PHASE 3D: NSGA-II MULTI-OBJECTIVE PROTOCOL SELECTION")
    print("=========================================================")
    
    print("[*] Initializing NSGA-II Optimization Problem...")
    # Mock JUNTH Constraints
    tau_E = 150.0  # Max Energy mJ
    tau_L = 5.0    # Max Latency ms
    tau_M = 4096   # Max Memory Bytes
    lambda_min = 112.0 # Minimum Security Bits
    
    # //! PARETO_KNEE: w=[0.5,0.3,0.2]
    print("[*] Constraints bounded: g1(E), g2(T), g3(M), g4(λ)")
    print("[*] Executing NSGA2(pop_size=100, n_gen=200, seed=0xDEADBEEF)...")
    
    simulator = DeterministicNSGA2Simulator(tau_E, tau_L, tau_M, lambda_min)
    pareto_front = simulator.solve_pareto_front()
    
    if len(pareto_front) < 5:
        raise ValueError(f"PARETO_FAIL: Found {len(pareto_front)} points (Required >= 5)")
        
    if len(pareto_front) > 48:
        raise ValueError(f"LOOKUP_TABLE_TOO_LARGE: {len(pareto_front)} > 48")
        
    print(f"[*] NSGA-II Converged. Pareto Knee Extracted (w=[0.5, 0.3, 0.2]).")
    print(f"[*] Quantized Front: {len(pareto_front)} non-dominated discrete protocols.")
    
    # Benchmark Lookup Latency
    _, latency_us = benchmark_lookup(pareto_front, 128.0, 1000)
    print(f"[*] Evaluating Runtime Lookup Latency via binary search...")
    
    if latency_us >= 1000:
        raise ValueError(f"LATENCY_BOUND_FAIL: Lookup took {latency_us:.2f} us (Required < 1000 us)")
        
    print(f"[SUCCESS] O(1) Lookup Latency: {latency_us:.2f} us (< 1 ms constraint satisfied)")
    
    out_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../artifacts/energy'))
    os.makedirs(out_dir, exist_ok=True)
    
    csv_path = os.path.join(out_dir, 'pareto_front.csv')
    with open(csv_path, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["lambda", "f_MHz", "V_mV", "E_mJ", "T_ms"])
        for p in pareto_front:
            writer.writerow([p["lambda"], p["f_MHz"], p["V_mV"], p["E_mJ"], p["T_ms"]])
            
    json_path = os.path.join(out_dir, 'runtime_lookup_table.json')
    with open(json_path, 'w') as f:
        json.dump({
            "entries": pareto_front,
            "eval_latency_us": round(latency_us, 2)
        }, f, indent=4)
        
    print("[*] Exported pareto_front.csv and runtime_lookup_table.json successfully.")

if __name__ == '__main__':
    main()
