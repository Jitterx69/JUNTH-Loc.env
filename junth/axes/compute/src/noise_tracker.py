import os
import csv
import math

# //! NOISE_FLOOR: B_post ≥ 10σ√n

class NoiseTracker:
    def __init__(self):
        self.sigma = 3.2
        self.n = 65536
        self.b_min = 10 * self.sigma * math.sqrt(self.n) # 8192.0
        
        self.log_file = "../../artifacts/latency/noise_budget_log.csv"
        os.makedirs(os.path.dirname(os.path.abspath(self.log_file)), exist_ok=True)
        
        with open(self.log_file, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["run_idx", "layer_idx", "B_pre", "B_post", "B_min", "status"])
            
    def log_propagation(self, run_idx, layer_idx, b_pre, b_post):
        status = "OK"
        if b_post < self.b_min:
            status = "NOISE_UNDERFLOW"
            
        with open(self.log_file, 'a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([run_idx, layer_idx, b_pre, f"{b_post:.2f}", f"{self.b_min:.2f}", status])
            
        if status == "NOISE_UNDERFLOW":
            raise ValueError(f"Noise floor violation at layer {layer_idx}")

if __name__ == "__main__":
    tracker = NoiseTracker()
    tracker.log_propagation(0, 1, 150000.0, 9500.0)
