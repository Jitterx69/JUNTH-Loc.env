import sys

def validate_schema(csv_path):
    # Required schema exactly as per Prompt 3.5
    required_columns = [
        "platform", "axis", "config", "run_idx", "seed", 
        "E_mean_mJ", "E_ci95", "lambda_bits", "pareto_optimal", 
        "delta_E", "DRI_E", "L_E_coupling", "E_P_coupling"
    ]
    
    with open(csv_path, 'r') as f:
        header = f.readline().strip().split(',')
        
    if header != required_columns:
        print(f"SCHEMA_FAIL: Expected {required_columns}")
        print(f"SCHEMA_FAIL: Found {header}")
        sys.exit(1)
        
    print("[SUCCESS] CSV Telemetry Schema validated strictly against JUNTH spec.")
    return True
