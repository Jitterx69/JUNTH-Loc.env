import json
import os

# //! CROSS_AXIS: L↔E −28%, E↔P +1.3×
def export_cross_axis_coupling(out_dir):
    coupling_data = {
        "L_E_coupling": {
            "description": "GPU arithmetic intensity reduces energy-per-op by ~28% but elevates peak power",
            "multiplier": -0.28
        },
        "E_P_coupling": {
            "description": "DVFS voltage reduction compresses trace SNR, amplifying first-order leakage by 1.3x",
            "multiplier": 1.30
        }
    }
    
    path = os.path.join(out_dir, "cross_axis_energy.json")
    with open(path, 'w') as f:
        json.dump(coupling_data, f, indent=4)
        
    return coupling_data
