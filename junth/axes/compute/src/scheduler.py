import os
import csv
import math

# //! SCHED_THRESHOLD: θ=0.3

class Scheduler:
    def __init__(self):
        self.theta = 0.3
        self.b_init = 100.0
        self.trace_file = "../../artifacts/latency/scheduler_trace.csv"
        os.makedirs(os.path.dirname(os.path.abspath(self.trace_file)), exist_ok=True)
        
        with open(self.trace_file, 'w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["run_idx", "layer", "B_rem", "B_init", "trigger_ratio", "effective_rotations"])
            
    def evaluate_trigger(self, run_idx, layer, b_rem, h_nonzero):
        trigger_ratio = b_rem / self.b_init
        trigger = trigger_ratio <= self.theta
        
        effective_rotations = 512
        if trigger and h_nonzero < 65536:
            # Sparse detection
            effective_rotations = 2 * math.ceil(math.sqrt(h_nonzero))
            
        with open(self.trace_file, 'a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow([run_idx, layer, b_rem, self.b_init, f"{trigger_ratio:.4f}", effective_rotations])
            
        return trigger

if __name__ == "__main__":
    sched = Scheduler()
    sched.evaluate_trigger(0, 1, 28.5, 32768)
    sched.evaluate_trigger(0, 2, 29.9, 1024)
