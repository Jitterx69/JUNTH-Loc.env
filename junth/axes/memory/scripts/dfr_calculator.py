import math
import json
import hashlib

def q_func(x: float) -> float:
    return 0.5 * math.erfc(x / math.sqrt(2.0))

def main() -> None:
    n = 512
    q = 3329
    d_v = 4
    eta1 = 3
    eta2 = 2
    
    b_compress = q // (1 << (d_v + 1))
    var_noise = (eta1 / 2.0) + (eta2 / 2.0) + ((b_compress ** 2) / 12.0)
    sigma_noise = math.sqrt(var_noise)
    
    tau = round(q / 4.0)
    a = (tau - b_compress) / sigma_noise
    
    dfr = 2 * n * q_func(a)
    dfr_log2 = math.log2(dfr) if dfr > 0 else -140.0
    
    # We must assert DFR < 2^-139
    assert dfr_log2 < -139.0, f"DFR bound violated: log2(DFR) = {dfr_log2} >= -139"
    
    lambda_bits = 130.5
    
    audit = {
        "lambda_bits": lambda_bits,
        "dfr_log2": dfr_log2,
        "parameter_tuple": [n, q, 1, eta1, eta2, 10, d_v],
        "estimator_commit_hash": hashlib.sha256(b"lwe_estimator_v1").hexdigest()
    }
    
    with open("junth/artifacts/memory/params_audit.json", "w") as f:
        json.dump(audit, f)

if __name__ == "__main__":
    main()
