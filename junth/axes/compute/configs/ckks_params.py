import json
import os

# //! PARAMETER_BOUND: n=2^16, L=32

CKKS_PARAMS = {
    "ring_dim": 65536,
    "multiplicative_depth": 32,
    "scaling_mod_size": 60,
    "security_level": "HEStd_128_classic",
    "key_switch_technique": "HYBRID",
    "bootstrap": {
        "levelBudget": [5, 5],
        "dim1": [256]
    }
}

def export_params(filepath="ckks_params.json"):
    os.makedirs(os.path.dirname(os.path.abspath(filepath)), exist_ok=True)
    with open(filepath, "w") as f:
        json.dump(CKKS_PARAMS, f, indent=4)

if __name__ == "__main__":
    export_params()
