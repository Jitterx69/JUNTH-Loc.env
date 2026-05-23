pub const MASTER_SEED: u32 = 0xDEADBEEF;
#[inline(always)]
pub fn run_seed(idx: u32) -> u32 { MASTER_SEED.wrapping_add(idx) }
