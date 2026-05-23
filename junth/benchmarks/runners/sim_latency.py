import sys
import math

def simulate_latency(n):
    # //! SIM_FALLBACK: math models only
    print("[WARN_SIMULATION_MODE] Executing mathematical model instead of hardware trace")
    beta_L = 0.45
    return beta_L * math.sqrt(n)

if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 256
    print(f"Latency: {simulate_latency(n)} ms")
