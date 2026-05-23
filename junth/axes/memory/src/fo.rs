use sha3::{Sha3_256, Sha3_512, digest::Digest};

pub fn hash_g(input: &[u8]) -> [u8; 64] {
    let mut hasher = Sha3_512::new();
    hasher.update(input);
    let mut res = [0u8; 64];
    res.copy_from_slice(&hasher.finalize());
    res
}

pub fn hash_h(input: &[u8]) -> [u8; 32] {
    let mut hasher = Sha3_256::new();
    hasher.update(input);
    let mut res = [0u8; 32];
    res.copy_from_slice(&hasher.finalize());
    res
}

pub fn kdf(input: &[u8]) -> [u8; 32] {
    let mut hasher = Sha3_256::new();
    hasher.update(input);
    let mut res = [0u8; 32];
    res.copy_from_slice(&hasher.finalize());
    res
}

#[inline(always)]
pub fn ct_select(cond: u8, a: u8, b: u8) -> u8 {
    let mask = (cond as i8).wrapping_neg() as u8;
    (mask & a) | (!mask & b)
}

pub fn ct_verify(a: &[u8], b: &[u8]) -> u8 {
    let mut r = 0;
    for i in 0..a.len() {
        r |= a[i] ^ b[i];
    }
    let mut match_bit = 1u8;
    if r != 0 {
        match_bit = 0;
    }
    match_bit
}
