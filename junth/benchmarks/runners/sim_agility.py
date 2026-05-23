import sys

def simulate_agility(lam):
    # //! SIM_FALLBACK: math models only
    print("[WARN_SIMULATION_MODE] Executing mathematical model instead of hardware trace")
    return 45.0 + 0.1 * lam

if __name__ == '__main__':
    print(f"Agility: {simulate_agility(128)} ms")
