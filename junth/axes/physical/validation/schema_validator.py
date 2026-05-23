import sys

def validate_axis4_schema(csv_path):
    required_columns = [
        "platform", "axis", "config", "run_idx", "seed", 
        "max_tvla", "lut_overhead_pct", "ff_overhead_pct", 
        "throughput_ops_s", "DRI_P", "d_shares", "d_gadget", "eta_iso"
    ]
    
    with open(csv_path, 'r') as f:
        header = f.readline().strip().split(',')
        
    if header != required_columns:
        print(f"SCHEMA_FAIL: Expected {required_columns}")
        print(f"SCHEMA_FAIL: Found {header}")
        sys.exit(1)
        
    print("[SUCCESS] CSV Telemetry Schema validated strictly against JUNTH spec.")
    return True
