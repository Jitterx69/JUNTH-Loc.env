//! NTT_INVARIANT: j, j+2^s non-overlap
//! DEGREE_4_RESIDUALS: N=512, Q=3329

use crate::params::*;
use crate::poly::*;

pub const ZETAS: [i16; 128] = [
    2285, 2571, 359, 1517, 1907, 1493, 202, 3042, 182, 1752, 3158, 622, 1855, 1468, 1202, 962,
    1727, 3199, 1871, 2500, 573, 2004, 3065, 2946, 1542, 2918, 3124, 1758, 608, 2597, 2648, 1017,
    1711, 2167, 3203, 1860, 666, 3009, 2813, 8, 2106, 2677, 2777, 1015, 1491, 1293, 1544, 3047,
    961, 398, 725, 1821, 448, 2264, 2652, 1275, 247, 951, 1908, 3222, 853, 90, 3058, 830,
    1739, 644, 872, 2980, 3000, 418, 3254, 156, 1119, 602, 2552, 1483, 778, 246, 147, 1159,
    430, 1103, 2486, 555, 2078, 871, 1779, 3224, 3152, 235, 587, 2907, 1653, 1755, 3038, 2869,
    2051, 794, 1530, 2144, 2851, 2459, 1510, 854, 108, 308, 996, 991, 1869, 2371, 1701, 1522,
    220, 874, 1659, 2142, 1218, 1994, 136, 2114, 2232, 817, 610, 2726, 2007, 1285, 1864, 384
];

#[inline(always)]
pub fn ntt(poly: &mut [i16; N]) {
    let mut len = 256;
    let mut k = 1;
    while len >= 4 {
        for start in (0..N).step_by(2 * len) {
            let zeta = ZETAS[k];
            k += 1;
            for j in start..start + len {
                let t = montgomery_reduce(poly[j + len] as i32 * zeta as i32);
                poly[j + len] = poly[j] - t;
                poly[j] = poly[j] + t;
            }
        }
        len /= 2;
    }
}

#[inline(always)]
pub fn invntt(poly: &mut [i16; N]) {
    let mut len = 4;
    let mut k = 127;
    while len <= 256 {
        for start in (0..N).step_by(2 * len) {
            let zeta = ZETAS[k];
            k -= 1;
            for j in start..start + len {
                let t = poly[j];
                poly[j] = barrett_reduce(t + poly[j + len]);
                poly[j + len] = poly[j + len] - t;
                poly[j + len] = montgomery_reduce(poly[j + len] as i32 * zeta as i32);
            }
        }
        len *= 2;
    }
    // Multiply by f = 128^-1 mod Q
    let f = 3303; 
    for i in 0..N {
        poly[i] = montgomery_reduce(poly[i] as i32 * f);
    }
}

#[inline(always)]
fn fqmul(a: i16, b: i16) -> i16 {
    montgomery_reduce(a as i32 * b as i32)
}

#[inline(always)]
fn basemul_core(a: &[i16], b: &[i16], zeta: i16) -> [i16; 4] {
    let a0 = a[0]; let a1 = a[1]; let a2 = a[2]; let a3 = a[3];
    let b0 = b[0]; let b1 = b[1]; let b2 = b[2]; let b3 = b[3];
    
    let c0 = fqmul(a0, b0) + fqmul(zeta, fqmul(a1, b3) + fqmul(a2, b2) + fqmul(a3, b1));
    let c1 = fqmul(a0, b1) + fqmul(a1, b0) + fqmul(zeta, fqmul(a2, b3) + fqmul(a3, b2));
    let c2 = fqmul(a0, b2) + fqmul(a1, b1) + fqmul(a2, b0) + fqmul(zeta, fqmul(a3, b3));
    let c3 = fqmul(a0, b3) + fqmul(a1, b2) + fqmul(a2, b1) + fqmul(a3, b0);
    
    [barrett_reduce(c0), barrett_reduce(c1), barrett_reduce(c2), barrett_reduce(c3)]
}

#[inline(always)]
pub fn basemul(r: &mut [i16; N], a: &[i16; N], b: &[i16; N]) {
    for i in 0..64 {
        let zeta = ZETAS[64 + i];
        
        let p0 = 2 * i * 4;
        let c0 = basemul_core(&a[p0..p0+4], &b[p0..p0+4], zeta);
        r[p0] = c0[0]; r[p0+1] = c0[1]; r[p0+2] = c0[2]; r[p0+3] = c0[3];
        
        let p1 = (2 * i + 1) * 4;
        let minus_zeta = (Q as i16) - zeta;
        let c1 = basemul_core(&a[p1..p1+4], &b[p1..p1+4], minus_zeta);
        r[p1] = c1[0]; r[p1+1] = c1[1]; r[p1+2] = c1[2]; r[p1+3] = c1[3];
    }
}
