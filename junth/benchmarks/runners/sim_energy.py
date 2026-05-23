import sys
import math

def simulate_energy(lam, f, V):
    # //! SIM_FALLBACK: math models only
    print("[WARN_SIMULATION_MODE] Executing mathematical model instead of hardware trace")
    alpha_E = 0.05
    beta_E = 1.2
    gamma_E = 1.5
    return alpha_E * (lam ** beta_E) * (V**2) * f + gamma_E

if __name__ == '__main__':
    print(f"Energy: {simulate_energy(128, 0.6, 1.053)} mJ")
