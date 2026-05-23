MASTER_SEED = 0xDEADBEEF
def run_seed(idx: int) -> int: return (MASTER_SEED + idx) & 0xFFFFFFFF
