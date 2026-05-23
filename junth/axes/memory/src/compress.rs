use crate::params::*;

#[inline(always)]
pub fn compress_q(x: i32) -> u32 {
    let d_v = D_V;
    let shifted = x * (1 << d_v) as i32;
    let div = shifted / Q as i32;
    (div & ((1 << d_v) - 1)) as u32
}

#[inline(always)]
pub fn decompress_q(x: u32) -> i32 {
    let d_v = D_V;
    ((x as i32 * Q as i32) + (1 << (d_v - 1))) >> d_v
}
