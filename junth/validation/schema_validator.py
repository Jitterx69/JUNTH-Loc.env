import csv
import sys
import os

REQUIRED_COLUMNS = [
    "platform", "axis", "config", "run_idx", "seed",
    "M_peak_bytes", "L_p99_ms", "E_mean_mJ", "P_tvla_max", "A_swap_p99_ms", "lambda_bits"
]

def validate_schema(csv_path):
    print(f"[*] Validating Schema for {os.path.basename(csv_path)}...")
    try:
        with open(csv_path, 'r') as f:
            reader = csv.reader(f)
            header = next(reader)
            
            if header != REQUIRED_COLUMNS:
                print(f"[!] Schema mismatch.\nExpected: {REQUIRED_COLUMNS}\nFound: {header}")
                sys.exit(1)
            
            row_count = 0
            for row in reader:
                if len(row) != len(REQUIRED_COLUMNS):
                    print(f"[!] Malformed row {row_count}: length mismatch.")
                    sys.exit(1)
                row_count += 1
                
        print(f"    -> Schema exact match. Validated {row_count} rows.")
        return True
    except Exception as e:
        print(f"[!] Validation failed: {e}")
        sys.exit(1)

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: python3 schema_validator.py <path_to_csv>")
        sys.exit(1)
    validate_schema(sys.argv[1])
