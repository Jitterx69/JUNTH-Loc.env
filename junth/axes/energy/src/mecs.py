# //! MECS_DERIV: dÊ/dλ
def calculate_mecs(alpha, beta, lambdas):
    # MECS(λ) = α·β·λ^(β−1)
    results = {}
    for lmbda in lambdas:
        mecs = alpha * beta * (lmbda ** (beta - 1.0))
        results[lmbda] = mecs
    return results
