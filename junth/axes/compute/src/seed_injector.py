import numpy as np

# //! DETERMINISTIC_SEED: MASTER_SEED + idx

MASTER_SEED = 0xDEADBEEF

def run_seed(idx: int) -> int:
    return MASTER_SEED + idx

def get_deterministic_vector(size: int, idx: int) -> np.ndarray:
    rng = np.random.default_rng(run_seed(idx))
    return rng.uniform(-1.0, 1.0, size)
