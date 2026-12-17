"""2-second red-witness verification of:
1. Golfer 026 exact closed-form G_v(s) across EVERY radical dimension b:
   G_v(s) = 3^{(v+b)/2} eps_j eps_r (p/q) chi_3(lc rho)^r  (eps_l = 1 even, i odd)
   Wait: check convention of eps_l in F_3: G(1, q) for monic deg j is 3^{floor(j/2)} * (i sqrt(3))^{j mod 2},
   which IS 3^{j/2} * eps_j where eps_j = 1 (even), i (odd)!
2. Photon 029 exact short-symbol reciprocity identity (even when (B, rho_0) > 1!):
   (p/q) = (H/q)(p_0/s_0)(a/B)(t_0/rho_0) chi_3((-1)^{N + N R + N beta + beta R} gamma^{N - beta})
   with H = (X, p) = (rho, t), deg A < beta, A a - B C = 1, N = deg X_0 >= beta, R = deg rho_0 > 0."""

import random
from collections import Counter
from signed_bundle_and_genus1_probe import (
    monic_polys, p_mul, p_sub, p_add, p_divmod, p_gcd, p_deg, int_to_poly
)
from verify_023_and_six_or_nine import (
    e_add, e_mul, e_pow_w, res_frac, jacobi_f3, last_convergent
)

def p_extgcd(a, b):
    """Return (g, x, y) with g monic and a*x + b*y = g."""
    x0, x1 = (1,), ()
    y0, y1 = (), (1,)
    r0, r1 = a, b
    while r1:
        q, r2 = p_divmod(r0, r1)
        x0, x1 = x1, p_sub(x0, p_mul(q, x1))
        y0, y1 = y1, p_sub(y0, p_mul(q, y1))
        r0, r1 = r1, r2
    inv = r0[-1]
    g = tuple((c * inv) % 3 for c in r0)
    x0 = tuple((c * inv) % 3 for c in x0)
    y0 = tuple((c * inv) % 3 for c in y0)
    return g, x0, y0

def monic_assoc(p):
    if not p:
        return ()
    inv = p[-1]
    return tuple((c * inv) % 3 for c in p)

def chi3(c):
    c %= 3
    return 0 if c == 0 else (1 if c == 1 else -1)

def run_checks():
    m, beta, v = 4, 6, 4
    Y = beta - v  # = 2
    test_Bs = [
        (2, 1, 0, 0, 0, 0, 1),  # T^6 + T + 2 (irreducible)
        (0, 1, 0, 1, 0, 0, 1),  # T^6 + T^3 + T (composite)
        (1, 0, 2, 0, 1, 0, 1),  # composite
        (1, 0, 0, 0, 0, 0, 1),  # (T^2 + 1)^3
    ]
    rng = random.Random(99)
    ok_026 = 0
    tot_026 = 0
    ok_029 = 0
    tot_029 = 0
    common_prime_029 = 0

    # Notice: in Eisenstein (a, b) = a + b*w:
    # 1 = (1, 0), i*sqrt(3) = (1, 2), so (i*sqrt(3))^2 = (-3, 0)!
    # Wait: eps_j * eps_r * 3^{(v+b)/2}:
    # Since j + r + b = v (check: j + (t - b) + b = j + t = v!):
    # 3^{(v+b)/2} eps_j eps_r = 3^b * (3^{j/2} eps_j) * (3^{r/2} eps_r)!
    # Let's check exact Eisenstein value of 3^{l/2} eps_l:
    # l even -> 3^{l/2} * (1, 0)
    # l odd  -> 3^{(l-1)/2} * (1, 2)  (since i * sqrt(3) = 1 + 2w!)
    def scale_eps(l):
        if l % 2 == 0:
            return (3 ** (l // 2), 0)
        p3 = 3 ** ((l - 1) // 2)
        return (p3, 2 * p3)

    for B in test_Bs:
        tested_a = 0
        while tested_a < 4:
            a = int_to_poly(rng.randint(1, 3 ** beta - 1))
            if len(p_gcd(a, B)) != 1:
                continue
            tested_a += 1
            # Compute A, C with A a - B C = 1 and deg A < beta
            g, A0, negC0 = p_extgcd(a, B)
            assert g == (1,)
            _, A = p_divmod(A0, B)
            # B C = A a - 1
            C, rem = p_divmod(p_sub(p_mul(A, a), (1,)), B)
            assert rem == ()
            assert p_deg(A) < beta

            for s in monic_polys(m - 1):
                tot_026 += 1
                num = p_mul(a, s)
                # Direct G_v(s)
                lhs = (0, 0)
                for w_int in range(3 ** v):
                    w = int_to_poly(w_int)
                    d = res_frac(p_mul(num, p_mul(w, w)), B)
                    lhs = e_add(lhs, e_pow_w(d))

                # Golfer 026 RHS:
                p_c, q_c = last_convergent(num, B, v)
                j = p_deg(q_c)
                t = v - j
                rho = p_sub(p_mul(num, q_c), p_mul(B, p_c))
                assert (not rho) or (p_deg(rho) < Y)
                g_deg = (Y - p_deg(rho)) if rho else 10 ** 9
                b = min(t, g_deg)
                r = t - b
                # Verify j + r + b == v
                assert j + r + b == v
                jac = jacobi_f3(p_c, q_c) if j > 0 else 1
                chi_rho = (chi3(rho[-1]) ** r) if r > 0 else 1
                # 3^{(v+b)/2} eps_j eps_r = 3^b * scale_eps(j) * scale_eps(r)
                val_jr = e_mul(scale_eps(j), scale_eps(r))
                sgn = jac * chi_rho * (3 ** b)
                rhs = (val_jr[0] * sgn, val_jr[1] * sgn)
                assert lhs == rhs, f"026 mismatch! j={j}, r={r}, b={b}, lhs={lhs}, rhs={rhs}"
                ok_026 += 1

                # Photon 029 check: X = q_c * s, H = gcd(X, p_c), divide by H -> X_0, p_0, s_0, rho_0, t_0
                # Check conditions of 029: rho != 0, N = deg X_0 >= beta, R = deg rho_0 > 0, (p_0, q_c) = 1
                X = p_mul(q_c, s)
                # Compute t_lat from X = A rho + B t_lat (and p = C rho + a t_lat)
                t_lat, rem_t = p_divmod(p_sub(X, p_mul(A, rho)), B)
                assert rem_t == ()
                assert p_add(p_mul(C, rho), p_mul(a, t_lat)) == p_c
                H = p_gcd(X, p_c)
                assert H == p_gcd(rho, t_lat)
                X0, _ = p_divmod(X, H)
                p0, _ = p_divmod(p_c, H)
                s0, _ = p_divmod(s, H)
                rho0, _ = p_divmod(rho, H)
                t0, _ = p_divmod(t_lat, H)
                N = p_deg(X0)
                R = p_deg(rho0) if rho0 else -1
                if rho0 and N >= beta and R >= 0 and j > 0:
                    tot_029 += 1
                    if len(p_gcd(B, rho0)) > 1:
                        common_prime_029 += 1
                    gamma = rho0[-1]
                    # (p/q) = (H/q) (p_0/s_0) (a/B) (t_0/rho_0) chi_3((-1)^{N + N R + N beta + beta R} gamma^{N - beta})
                    # Note: symbol denominators use monic associates!
                    j_pq = jacobi_f3(p_c, q_c)
                    j_Hq = jacobi_f3(H, q_c)
                    j_p0s0 = jacobi_f3(p0, monic_assoc(s0)) if p_deg(s0) > 0 else 1
                    j_aB = jacobi_f3(a, B)
                    j_t0rho0 = jacobi_f3(t0, monic_assoc(rho0)) if R > 0 else 1
                    par = (N + N * R + N * beta + beta * R) % 2
                    sgn_factor = (-1 if par else 1) * (chi3(gamma) ** (N - beta))
                    rhs_029 = j_Hq * j_p0s0 * j_aB * j_t0rho0 * sgn_factor
                    assert j_pq == rhs_029, (
                        f"029 mismatch! B={B}, a={a}, s={s}, N={N}, R={R}, gamma={gamma}, "
                        f"j_pq={j_pq}, rhs={rhs_029}, (B,rho0)={p_gcd(B, rho0)}"
                    )
                    ok_029 += 1

    print(f"Verified Golfer 026 exact closed-form G_v(s) across ALL ranks: {ok_026}/{tot_026} EXACT!")
    print(f"Verified Photon 029 exact short-symbol reciprocity identity:   {ok_029}/{tot_029} EXACT (incl. {common_prime_029} cases with (B, rho_0) > 1)!")

if __name__ == "__main__":
    run_checks()
