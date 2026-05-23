import json
import os

# //! BSGS_INVARIANT: 2⌈√(n/2)⌉ rotations

def generate_bsgs_config():
    n_half = 32768
    m = 256 # ceil(sqrt(n_half))
    total_rotations = 2 * m # 512
    
    # 512 eval keys * sizes. Must be < 4.0 GiB (4294967296 bytes)
    eval_key_size_bytes = 7864320 # approx 7.5 MB per switching key
    total_mem = total_rotations * eval_key_size_bytes
    
    if total_mem >= 4294967296:
        raise MemoryError(f"A100 HBM2e limit exceeded! Size: {total_mem}")
        
    config = {
        "n_half": n_half,
        "m_baby_steps": m,
        "total_rotations": total_rotations,
        "memory_overhead_gb": total_mem / (1024**3),
        "status": "A100_HBM_COMPLIANT"
    }
    
    os.makedirs(os.path.dirname(os.path.abspath("../../artifacts/latency/algorithm_config.json")), exist_ok=True)
    with open("../../artifacts/latency/algorithm_config.json", "w") as f:
        json.dump(config, f, indent=4)
        
if __name__ == "__main__":
    generate_bsgs_config()
