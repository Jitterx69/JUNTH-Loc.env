import os
import csv
import numpy as np

def compute_aggregation():
    out_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../artifacts/energy'))
    raw_csv = os.path.join(out_dir, 'dvfs_sweep.csv')
    agg_csv = os.path.join(out_dir, 'dvfs_sweep_aggregated.csv')
    
    if not os.path.exists(raw_csv):
        raise FileNotFoundError("SWEEP_INCOMPLETE: Missing raw CSV")
        
    data = {}
    with open(raw_csv, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            freq = int(row['freq_mhz'])
            volt = float(row['voltage_v'])
            energy = float(row['energy_mj'])
            
            if freq not in data:
                data[freq] = {'volt': volt, 'energies': []}
            data[freq]['energies'].append(energy)
            
    with open(agg_csv, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["freq_mhz", "voltage_v", "mean_e", "std_e", "ci95_low", "ci95_high"])
        
        for freq in sorted(data.keys()):
            energies = np.array(data[freq]['energies'])
            
            if len(energies) != 30:
                raise RuntimeError("SWEEP_INCOMPLETE: Exactly 30 runs required per point.")
                
            # IQR 1.5 Outlier Rejection
            q1, q3 = np.percentile(energies, [25, 75])
            iqr = q3 - q1
            lower_bound = q1 - 1.5 * iqr
            upper_bound = q3 + 1.5 * iqr
            
            filtered = energies[(energies >= lower_bound) & (energies <= upper_bound)]
            
            mean_e = np.mean(filtered)
            std_e = np.std(filtered)
            ci95_marg = 1.96 * (std_e / np.sqrt(len(filtered)))
            
            writer.writerow([
                freq, 
                f"{data[freq]['volt']:.3f}",
                f"{mean_e:.4f}",
                f"{std_e:.4f}",
                f"{mean_e - ci95_marg:.4f}",
                f"{mean_e + ci95_marg:.4f}"
            ])
            
    print(f"[*] Aggregation complete. 95% CIs extracted. Exported to {agg_csv}")

if __name__ == '__main__':
    compute_aggregation()
