import pandas as pd
import sys

def main():
    path = '/Users/jitterx/Desktop/Junth-Loc.env-repo/artifacts/cross_axis/unified_benchmarks.csv'
    
    print("[*] Validating Telemetry Schema")
    try:
        df = pd.read_csv(path)
    except Exception as e:
        print(f"[!] FAILED: Cannot read {path}")
        sys.exit(1)
        
    # //! SCHEMA_EXACT: 14 cols enforced
    expected_cols = ['platform','axis','config','run_idx','seed','M_peak_bytes','L_p99_ms','E_mean_mJ','P_tvla_max','A_swap_p99_ms','lambda_bits','DRI','DRPQC','SCE']
    
    if list(df.columns) != expected_cols:
        print(f"[!] FAILED: Column mismatch.\nExpected: {expected_cols}\nGot: {list(df.columns)}")
        sys.exit(1)
        
    if not pd.api.types.is_integer_dtype(df['run_idx']):
        print("[!] FAILED: run_idx must be int")
        sys.exit(1)
        
    if not pd.api.types.is_integer_dtype(df['seed']):
        print("[!] FAILED: seed must be int")
        sys.exit(1)
        
    valid_dris = {0.0, 0.2, 0.4, 0.6, 0.8, 1.0}
    invalid_dris = set(df['DRI'].unique()) - valid_dris
    if invalid_dris:
        print(f"[!] FAILED: DRI drift detected: {invalid_dris}")
        sys.exit(1)
        
    print("[+] SCHEMA EXACT: Validated 14 columns, dtypes, and discrete DRI bounds.")
    sys.exit(0)

if __name__ == '__main__':
    main()
