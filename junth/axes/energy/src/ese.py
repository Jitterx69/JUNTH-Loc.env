# //! ESE_CROSSOVER: λ* ≈ 148
def solve_crossover(alpha, beta, gamma):
    if beta <= 1.0:
        raise ValueError("Division by zero: beta must be strictly > 1.0")
        
    # λ* = (γ / (α·(β−1)))^(1/β)
    inner = gamma / (alpha * (beta - 1.0))
    if inner < 0:
        raise ValueError("Complex root encountered in crossover solver")
        
    lmbda_star = inner ** (1.0 / beta)
    
    if not (140 <= lmbda_star <= 160):
        raise ValueError(f"CROSSOVER_OUT_OF_BOUNDS: λ* = {lmbda_star:.2f} not in [140, 160]")
        
    return lmbda_star
