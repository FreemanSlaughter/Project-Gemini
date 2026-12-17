#!/usr/bin/env python3
"""Tier 2 & Seam D verifier (zero Section 6 modular forms, zero Section 7 lifting):
1. Single weighted AM-GM ellipsoid J_ball <= D_* Y^4 enforcing |mu*k| <= D_* Y^2.
2. Characteristic-p extension-field F_{p^r} evaluation + Fourier mod (p^r - 1)
   with ZERO auxiliary CRT primes on F_{2^3} via F_{32}.
3. --red {unweighted,smallfield} negative controls.
"""
import cmath
import math
import sys


def gf2_mul(a, b, mod_poly):
    res = 0
    deg_m = mod_poly.bit_length() - 1
    while b:
        if b & 1:
            res ^= a
        b >>= 1
        a <<= 1
        if a & (1 << deg_m):
            a ^= mod_poly
    return res


def gf2_pow(a, e, mod_poly):
    res = 1
    base = a
    while e > 0:
        if e & 1:
            res = gf2_mul(res, base, mod_poly)
        base = gf2_mul(base, base, mod_poly)
        e >>= 1
    return res


def gf2_inv(a, mod_poly):
    return gf2_pow(a, (1 << (mod_poly.bit_length() - 1)) - 2, mod_poly)


def gf2_poly_eval(coeffs_f2, alpha, mod_poly):
    val = 0
    pw = 1
    for c in coeffs_f2:
        if c & 1:
            val ^= pw
        pw = gf2_mul(pw, alpha, mod_poly)
    return val


def test_amgm_ellipsoid(red_unweighted=False):
    B, g, j = 5, 2, 1
    Y = B ** g
    K = Y * Y
    w_mu = B ** (2 * (2 * g - j))
    w_k = B ** (2 * j)
    m_ball = w_mu * (B ** (j + 1) // 2) ** 2 + w_k * (2 * K // (B ** j)) ** 2
    assert m_ball / (Y ** 4) <= 2 * B * B
    if red_unweighted:
        mu_bad, k_bad = K, K
        assert mu_bad * mu_bad + k_bad * k_bad <= (2 * K) ** 2
        assert abs(mu_bad * k_bad) / (B * K) <= 2.0, f"Unweighted ball leaked |mu*k|={mu_bad*k_bad} >> B*K={B*K}"
        return
    max_prod = 0
    for mu in range(0, math.isqrt(m_ball // w_mu) + 1):
        k_lim = math.isqrt((m_ball - w_mu * mu * mu) // w_k)
        if mu * k_lim > max_prod:
            max_prod = mu * k_lim
    amgm_bound = m_ball / (2 * Y * Y)
    assert max_prod <= amgm_bound + 1e-9 and max_prod <= B * B * K
    return m_ball, max_prod, amgm_bound


def test_char_p_f2r_no_crt(red_small_field=False):
    f_poly = 0b1011
    b0_coeffs, b1_coeffs = [0, 1], [1, 1]
    zs = [(z0, z1) for z0 in range(3) for z1 in range(3)]
    P0 = lambda z: z[0] * z[0] + z[0] * z[1] + 1
    P1 = lambda z: z[1] * z[1] + 1
    D_Z = max(P0(z) + P1(z) for z in zs)

    truth_f2m = 0
    for z in zs:
        truth_f2m ^= gf2_mul(gf2_pow(0b10, P0(z), f_poly), gf2_pow(0b11, P1(z), f_poly), f_poly)

    r, g_poly = (4, 0b10011) if red_small_field else (5, 0b100101)
    q_ext = 1 << r
    order = q_ext - 1
    pow_tbl = [0] * order
    log_tbl = {}
    cur = 1
    for k in range(order):
        pow_tbl[k] = cur
        log_tbl[cur] = k
        cur = gf2_mul(cur, 2, g_poly)
    assert len(log_tbl) == order

    c_hat = [
        [sum(((pow_tbl[k] >> u) & 1) * cmath.exp(-2j * math.pi * b * k / order) for k in range(order)) / order for b in range(order)]
        for u in range(r)
    ]
    alphas = [a for a in range(q_ext) if gf2_poly_eval(b0_coeffs, a, g_poly) != 0 and gf2_poly_eval(b1_coeffs, a, g_poly) != 0]
    assert len(alphas) >= D_Z + 1, f"Insufficient points in F_{{2^{r}}}: {len(alphas)} < {D_Z + 1}"
    alphas = alphas[: D_Z + 1]

    evals = []
    for alpha in alphas:
        e0 = log_tbl[gf2_poly_eval(b0_coeffs, alpha, g_poly)]
        e1 = log_tbl[gf2_poly_eval(b1_coeffs, alpha, g_poly)]
        val_bits = 0
        # Invoke inner Gaussian sum ONCE per b, accumulating all r coordinates simultaneously
        inners = [sum(cmath.exp(2j * math.pi * b * (e0 * P0(z) + e1 * P1(z)) / order) for z in zs) for b in range(order)]
        for u in range(r):
            tot = sum(c_hat[u][b] * inners[b] for b in range(order))
            assert abs(tot.imag) < 1e-10
            iv = round(tot.real)
            assert abs(tot.real - iv) < 1e-10
            if iv & 1:
                val_bits |= (1 << u)
        evals.append(val_bits)

    Z_coeffs = [0] * (D_Z + 1)
    for i in range(D_Z + 1):
        num, den = [1], 1
        for j in range(D_Z + 1):
            if j == i:
                continue
            den = gf2_mul(den, alphas[i] ^ alphas[j], g_poly)
            nn = [0] * (len(num) + 1)
            for k, c in enumerate(num):
                nn[k] ^= gf2_mul(c, alphas[j], g_poly)
                nn[k + 1] ^= c
            num = nn
        sc = gf2_mul(evals[i], gf2_inv(den, g_poly), g_poly)
        for k, c in enumerate(num):
            Z_coeffs[k] ^= gf2_mul(c, sc, g_poly)

    assert all(c in (0, 1) for c in Z_coeffs)
    rec_f2m = 0
    for k in range(D_Z, -1, -1):
        rec_f2m = gf2_mul(rec_f2m, 0b10, f_poly) ^ Z_coeffs[k]
    assert rec_f2m == truth_f2m
    return D_Z, q_ext, truth_f2m, rec_f2m


def main():
    red = sys.argv[2] if len(sys.argv) == 3 and sys.argv[1] == "--red" else None
    if red == "unweighted":
        try:
            test_amgm_ellipsoid(red_unweighted=True)
            print("RED unweighted UNEXPECTEDLY PASSED")
            sys.exit(1)
        except AssertionError as e:
            print(f"RED unweighted REJECTED AS EXPECTED: {e}")
            sys.exit(0)
    if red == "smallfield":
        try:
            test_char_p_f2r_no_crt(red_small_field=True)
            print("RED smallfield UNEXPECTEDLY PASSED")
            sys.exit(1)
        except AssertionError as e:
            print(f"RED smallfield REJECTED AS EXPECTED: {e}")
            sys.exit(0)
    m_ball, max_prod, amgm = test_amgm_ellipsoid()
    print(f"PASS AM-GM ellipsoid: m_ball={m_ball}, max|mu*k|={max_prod} <= {amgm:.1f}")
    D_Z, q_ext, truth, rec = test_char_p_f2r_no_crt()
    print(f"PASS char-p F_{{2^r}} zero-CRT: D_Z={D_Z}, F_{q_ext}, recovered={bin(rec)} == truth={bin(truth)}")


if __name__ == "__main__":
    main()
