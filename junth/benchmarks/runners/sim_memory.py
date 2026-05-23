import sys
import math

def simulate_memory(lam):
    # //! SIM_FALLBACK: math models only
    print("[WARN_SIMULATION_MODE] Executing mathematical model instead of hardware trace")
    alpha_M = 14500.0
    return alpha_M * math.log(lam)

if __name__ == '__main__':
    lam = int(sys.argv[1]) if len(sys.argv) > 1 else 128
    print(f"Memory: {simulate_memory(lam)} bytes")
