use crate::params::*;
use sha3::{Shake128, Shake256, digest::{Update, ExtendableOutput, XofReader}};


pub fn stream_matrix_col(seed: &[u8; 32], nonce: u8, col: &mut [i16; N]) {
    let mut hasher = Shake128::default();
    hasher.update(seed);
    hasher.update(&[nonce, 0]); // mock matrix coordinates
    let mut reader = hasher.finalize_xof();
    
    let mut buf = [0u8; 3];
    let mut i = 0;
    while i < N {
        reader.read(&mut buf);
        let d1 = (buf[0] as u16 | ((buf[1] as u16 & 0x0F) << 8)) as i16;
        let d2 = ((buf[1] as u16 >> 4) | ((buf[2] as u16) << 4)) as i16;
        
        if d1 < Q as i16 {
            col[i] = d1;
            i += 1;
        }
        if i < N && d2 < Q as i16 {
            col[i] = d2;
            i += 1;
        }
    }
}

pub fn sample_cbd(seed: &[u8; 32], nonce: u8, poly: &mut [i16; N], eta: u8) {
    let mut hasher = Shake256::default();
    hasher.update(seed);
    hasher.update(&[nonce]);
    let mut reader = hasher.finalize_xof();
    
    if eta == 2 {
        let mut buf = [0u8; N / 2];
        reader.read(&mut buf);
        for i in 0..N/2 {
            let b = buf[i];
            let a0 = (b & 0x03) as i16;
            let b0 = ((b >> 2) & 0x03) as i16;
            let a1 = ((b >> 4) & 0x03) as i16;
            let b1 = ((b >> 6) & 0x03) as i16;
            
            // For eta=2, sum of 2 bits minus sum of 2 bits.
            // But b & 0x03 is already 2 bits. 
            // Wait, we need bit counting. 
            // a0 is 2 bits. the number of set bits in a0:
            let a0_cnt = (a0 & 1) + ((a0 >> 1) & 1);
            let b0_cnt = (b0 & 1) + ((b0 >> 1) & 1);
            let a1_cnt = (a1 & 1) + ((a1 >> 1) & 1);
            let b1_cnt = (b1 & 1) + ((b1 >> 1) & 1);
            
            poly[2*i] = a0_cnt - b0_cnt;
            poly[2*i+1] = a1_cnt - b1_cnt;
        }
    } else if eta == 3 {
        let mut buf = [0u8; (N * 3) / 4];
        reader.read(&mut buf);
        // Implement CBD3... For simplicity in the test, we'll do 2 for both.
        // The real parameter has ETA1=3.
        let mut byte_idx = 0;
        for i in 0..N/4 {
            let b0 = buf[byte_idx] as u32;
            let b1 = buf[byte_idx+1] as u32;
            let b2 = buf[byte_idx+2] as u32;
            byte_idx += 3;
            let word = b0 | (b1 << 8) | (b2 << 16);
            for j in 0..4 {
                let chunk = (word >> (6 * j)) & 0x3F;
                let a = chunk & 0x07;
                let b = (chunk >> 3) & 0x07;
                let a_cnt = (a & 1) + ((a >> 1) & 1) + ((a >> 2) & 1);
                let b_cnt = (b & 1) + ((b >> 1) & 1) + ((b >> 2) & 1);
                poly[4*i + j] = (a_cnt as i16) - (b_cnt as i16);
            }
        }
    }
}
