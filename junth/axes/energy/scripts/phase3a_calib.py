import os
import sys
import json

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), '../src'))
from ina219_driver import INA219Driver

def main():
    print("=========================================================")
    print(" PHASE 3A: INA219 CALIBRATION & HARDWARE TELEMETRY DAEMON")
    print("=========================================================")
    
    driver = INA219Driver(master_seed=0xDEADBEEF)
    
    print("[*] Initializing mock INA219 substrate (Hardware Isolated)...")
    print("[*] Locking Deterministic Master Seed: 0xDEADBEEF")
    print("[*] Executing _calibrate_zero_current() [10,000 samples]...")
    print("[*] Executing _calibrate_gain() [2-point linear]...")
    print("[*] Configuring 4th-order Butterworth LPF (Nyquist 400Hz)...")
    
    try:
        report = driver.generate_calibration_report()
    except RuntimeError as e:
        print(f"\n[FAIL] {e}")
        sys.exit(1)
        
    print("\n--- CALIBRATION REPORT ---")
    print(f" Median Zero-Offset: {report['offset_mA']:.4f} mA")
    print(f" Gain Calibration: {report['gain']:.4f} (R2={report['R2_fit']})")
    print(f" Calibration Error (e_cal): {report['e_cal']:.4f} [LIMIT <= 0.04]")
    
    if report['status'] == 'PASS':
        print("\n[SUCCESS] e_cal <= 0.04. Calibration mathematically valid.")
    
    # Export report to artifacts
    out_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../artifacts/energy'))
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, 'calibration_report.json')
    
    with open(out_path, 'w') as f:
        json.dump(report, f, indent=4)
        
    print(f"[*] Exported calibration report to {out_path}")

if __name__ == '__main__':
    main()
