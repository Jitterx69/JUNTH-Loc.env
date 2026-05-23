import numpy as np
from scipy.optimize import curve_fit

def power_law(lmbda, alpha, beta, gamma):
    return alpha * (lmbda ** beta) + gamma

def fit_energy_model(lambdas, energies):
    # bounds=([0,1,0],[inf,3,inf])
    popt, _ = curve_fit(power_law, lambdas, energies, bounds=([0, 1.0, 0], [np.inf, 3.0, np.inf]))
    alpha, beta, gamma = popt
    
    # Calculate R^2
    residuals = energies - power_law(lambdas, alpha, beta, gamma)
    ss_res = np.sum(residuals**2)
    ss_tot = np.sum((energies - np.mean(energies))**2)
    r_squared = 1 - (ss_res / ss_tot)
    
    # //! MODEL_FIT: R² ≥ 0.98
    if r_squared < 0.98:
        raise ValueError(f"FIT_UNDERFIT: R^2 = {r_squared:.4f} < 0.98")
        
    return {
        "alpha": alpha,
        "beta": beta,
        "gamma": gamma,
        "R2": r_squared
    }
