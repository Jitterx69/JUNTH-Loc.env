# //! THEOREM_7.1: δ_E ≤ 0.05
def assert_theorem71_compliance(sigma2_e, eps2_cal, tau2_e, prob_drift):
    # δ_E ≤ σ²_E / (ε²_cal · τ²_E) + Pr[MECS(λ*)·Δλ > τ_E − Ê(λ_min)]
    # We combine the Chebyshev concentration bound with the thermal drift bound
    delta_e = (sigma2_e / (eps2_cal * tau2_e)) + prob_drift
    
    if delta_e > 0.05:
        raise ValueError(f"COMPLIANCE_PROB_FAIL: δ_E = {delta_e:.4f} > 0.05")
        
    return delta_e
