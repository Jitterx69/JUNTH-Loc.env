def mod_exp(base, exp, mod):
    res = 1
    base = base % mod
    while exp > 0:
        if (exp % 2) == 1:
            res = (res * base) % mod
        exp = exp >> 1
        base = (base * base) % mod
    return res

def bitrev(x, bits):
    res = 0
    for i in range(bits):
        res = (res << 1) | (x & 1)
        x >>= 1
    return res

def main():
    q = 3329
    n = 512
    # We want a primitive 256-th root of unity because 3328 is divisible by 256.
    # 3328 / 256 = 13.
    # Let's find a primitive 3328-th root of unity first.
    # Primitive root of 3329 is 17.
    # Let's check 17:
    g = 17
    assert mod_exp(g, 3328, q) == 1
    assert mod_exp(g, 3328 // 2, q) != 1
    
    # 256-th primitive root:
    zeta = mod_exp(g, 13, q)
    assert mod_exp(zeta, 256, q) == 1
    assert mod_exp(zeta, 128, q) == q - 1
    
    print(f"Primitive 256-th root: {zeta}")
    
    # Generate bit-reversed zeta table for NTT.
    # We need 128 zetas for the 7 layers of NTT (for 128 degree-3 polynomials)
    # The powers of zeta are zeta^bitrev(i, 7) for i=1..127?
    # Actually, the standard Kyber way:
    zetas = []
    for i in range(128):
        # We use bitrev of i for 7 bits
        # Wait, standard Kyber uses 7 bits bitrev for 128 zetas.
        br = bitrev(i, 7)
        zetas.append(mod_exp(zeta, br, q))
        
    print("ZETAS:")
    print(", ".join(str(z) for z in zetas))

    # Montgomery constants
    R = 2**16
    R_mod_q = R % q
    R2_mod_q = (R * R) % q
    
    # Q_INV mod 2^16
    q_inv = 0
    # q * q_inv = -1 mod 2^16
    # 3329 * q_inv = 65535 mod 65536
    # Let's find it:
    for i in range(65536):
        if (q * i) % 65536 == 65535:
            q_inv = i
            break
            
    # Or q^-1 mod 2^16 = -3327 
    # since 3329 * -3327 = -11075583. -11075583 % 65536 = 1. Wait.
    # 3329 * x = 1 mod 2^16
    # 3329 = 1 mod 2^8 no, 3329 = 13 * 256 + 1. 
    # Let's let python find it.
    print(f"MONTGOMERY R2 mod Q: {R2_mod_q}")
    print(f"Q_INV: {q_inv}")

if __name__ == '__main__':
    main()
