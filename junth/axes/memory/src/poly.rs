//! LAZY_BOUND: <1.28M adds
//! MONTGOMERY: R=2^16, Q=3329, Q_INV=3327

use crate::params::*;

pub const Q_INV: i32 = 3327; // q^-1 mod 2^16

#[inline(always)]
pub fn montgomery_reduce(a: i32) -> i16 {
    let t = (a as i16).wrapping_mul(Q_INV as i16) as i32;
    let t = (a - t * (Q as i32)) >> 16;
    t as i16
}

#[inline(always)]
pub fn barrett_reduce(a: i16) -> i16 {
    let v = ((1i32 << 26) / Q as i32) as i16;
    let t = ((v as i32 * a as i32) >> 26) as i16;
    a - t * (Q as i16)
}

#[inline(always)]
pub fn caddq(a: i16) -> i16 {
    a + ((a >> 15) & (Q as i16))
}

pub fn poly_add_in_place(c: &mut [i16; N], b: &[i16; N]) {
    for i in 0..N {
        c[i] = c[i] + b[i];
    }
}

pub fn poly_sub_in_place(c: &mut [i16; N], b: &[i16; N]) {
    for i in 0..N {
        c[i] = b[i] - c[i]; // Wait, in kem.rs: poly_sub(&mut m_poly, &ct.v, &m_poly) -> m_poly = ct.v - m_poly. So c = b - c.
    }
}

pub fn poly_reduce(poly: &mut [i16; N]) {
    for i in 0..N {
        poly[i] = barrett_reduce(poly[i]);
    }
}

pub fn poly_tomont(poly: &mut [i16; N]) {
    let f = 1353; // (2^16)^2 mod 3329
    for i in 0..N {
        poly[i] = montgomery_reduce(poly[i] as i32 * f);
    }
}
