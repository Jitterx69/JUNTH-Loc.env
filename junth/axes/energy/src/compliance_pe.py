# //! P_E_PREDICATE: conjunctive AND
# //! DRI_COMPUTE: DRI_E = 1.0 iff P_E=1
def evaluate_pe_gate(e_op, tau_e, in_pareto, delta_e):
    """
    P_E = 1 iff (E_op ≤ τ_E) ∧ (configuration ∈ Pareto_front) ∧ (δ_E ≤ 0.05)
    """
    cond1 = e_op <= tau_e
    cond2 = in_pareto
    cond3 = delta_e <= 0.05
    
    p_e_status = cond1 and cond2 and cond3
    
    # Strict binary DRI assignment
    dri_e = 1.0 if p_e_status else 0.0
    
    return p_e_status, dri_e
