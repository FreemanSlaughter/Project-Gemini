#!/usr/bin/env python3
"""Exact audit of Photon 010/011 Hankel-rank mod-2 and mod-4 formulas on B_1 (d=1)."""

import cmath
import sys

sys.path.insert(0, "/home/brand/Repos/math/conference/studios/littlewood-12/scratch")
import r7_mod4_norm_lab as M


def p_extgcd(a, b):
    old_r, r = a, b
    old_s, s = (1,), ()
    old_t, t = (), (1,)
    while r:
        q, rem = M.p_divmod(old_r, r)
        old_r, r = r, rem
        old_s, s = s, M.p_sub(old_s, M.p_mul(q, s))
        old_t, t = t, M.p_sub(old_t, M.p_mul(q, t))
    inv = old_r[-1]
    return (
        tuple((c * inv) % 3 for c in old_r),
        tuple((c * inv) % 3 for c in old_s),
        tuple((c * inv) % 3 for c in old_t),
    )


def p_invmod(a, m):
    g, s, _ = p_extgcd(a, m)
    assert g == (1,)
    return M.p_mod(s, m)


def p_lcm(a, b):
    g = M.p_gcd(a, b)
    return M.p_monic(M.p_mul(M.p_divmod(a, g)[0], b))


def rank_f3(mat):
    """Gaussian elimination rank over F_3."""
    if not mat:
        return 0
    rows = [list(r) for r in mat]
    n = len(rows)
    m = len(rows[0])
    r = 0
    for col in range(m):
        piv = None
        for i in range(r, n):
            if rows[i][col] % 3 != 0:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = rows[r][col] % 3  # 1->1, 2->2 in F_3
        rows[r] = [(x * inv) % 3 for x in rows[r]]
        for i in range(n):
            if i != r and rows[i][col] % 3 != 0:
                fac = rows[i][col] % 3
                rows[i] = [(rows[i][j] - fac * rows[r][j]) % 3 for j in range(m)]
        r += 1
    return r


def check_d(d):
    X = (0, 1)
    max_deg = 6 * d
    # All monic irreducibles != X up to max_deg with (X/P) = 1
    irreds = []
    split_primes = []
    split_info = {}  # P -> (t_P, c_P, is_odd, s_P_sign)
    for deg in range(1, max_deg + 1):
        for p in M.monic_polys(deg):
            if p == X:
                continue
            if all(M.p_mod(p, q) for q in irreds if len(q) - 1 <= deg // 2):
                irreds.append(p)
                if M.p_jacobi(X, p) == 1:
                    split_primes.append(p)
                    # Solve t^3 = -X^{-1} mod p -> t = (-X^{-1})^{3^{deg-1}} mod p
                    invX = p_invmod(X, p)
                    neg_invX = tuple(((-c) % 3) for c in invX)
                    t_P = M.p_powmod(neg_invX, 3 ** (deg - 1), p)
                    assert M.p_mod(M.p_mul(X, M.p_powmod(t_P, 3, p)), p) == (2,)
                    # Solve c^2 = X^{-1} mod p
                    # Find c directly for small deg or via Tonelli/pow
                    if deg % 2 == 1:
                        # 3^deg == 3 mod 4 => c = (invX)^{(3^deg + 1)//4} mod p
                        c_P = M.p_powmod(invX, (3 ** deg + 1) // 4, p)
                    else:
                        # brute scan or random sqrt in F_{3^deg}
                        c_P = None
                        for cand in M.all_polys_lt(deg):
                            if cand and M.p_mod(M.p_mul(cand, cand), p) == invX:
                                c_P = cand
                                break
                    assert M.p_mod(M.p_mul(c_P, c_P), p) == invX
                    s_P = M.p_jacobi(c_P, p)
                    split_info[p] = (t_P, c_P, (deg % 2 == 1), s_P)

    # Generate all split squarefree polynomials up to deg 6d (for d=1, max_deg=6)
    sqf = [((1,), [])]
    for P in split_primes:
        dP = len(P) - 1
        new_sqf = []
        for poly, facs in sqf:
            if len(poly) - 1 + dP <= max_deg:
                new_sqf.append((M.p_mul(poly, P), facs + [P]))
        sqf.extend(new_sqf)

    # Filter E with deg E <= d
    E_list = [(poly, facs) for poly, facs in sqf if len(poly) - 1 <= d]
    # Check Photon 011 over ALL (D, E) with deg D <= 6d, deg E <= d, deg[D,E] > 2d!
    zeta = cmath.exp(2j * cmath.pi / 3.0)
    tau = zeta - zeta.conjugate()

    passing_proj_pairs = 0
    total_nonzero_freq = 0.0
    total_zero_freq = 0.0
    mod4_channel_A = 0  # jump 0, K even, all L(c_P) != 0
    mod4_channel_B = 0  # jump 1, exactly 1 unsigned L(c_P) == 0

    for D, D_facs in sqf:
        D_set = set(D_facs)
        for E, E_facs in E_list:
            mu_E = -1 if (len(E_facs) % 2 == 1) else 1
            M_facs = sorted(set(D_facs) | set(E_facs))
            M_poly = (1,)
            for P in M_facs:
                M_poly = M.p_mul(M_poly, P)
            deg_M = len(M_poly) - 1
            e = len(E) - 1
            l = d - e
            m = deg_M - 2 * d

            # Zero mode check
            # Each prime P in M_facs: if P in D_set and odd -> 0; if P in D_set and even -> 2*s_P; else -> 2
            z_prod = 1
            for P in M_facs:
                _, _, is_odd, s_P = split_info[P]
                if P in D_set:
                    z_prod *= (0 if is_odd else 2 * s_P)
                else:
                    z_prod *= 2
            total_zero_freq += mu_E * z_prod * (3.0 ** (3 * d - e - deg_M))

            if m <= 0:
                continue

            # Build CRT basis e_P = (M/P) * ((M/P)^{-1} mod P)
            crt_c = {}
            t_M = ()
            for P in M_facs:
                Q = M.p_divmod(M_poly, P)[0]
                invQ = p_invmod(Q, P)
                idem = M.p_mul(Q, invQ)
                t_P, c_P, _, _ = split_info[P]
                crt_c[P] = M.p_mod(M.p_mul(c_P, idem), M_poly)
                t_M = M.p_mod(M.p_add(t_M, M.p_mul(t_P, idem)), M_poly)

            tE2 = M.p_mod(M.p_mul(t_M, M.p_mul(E, E)), M_poly)

            # Projective pairs {a, -a} in V_m \ {0}: pick monic-like (leading coeff == 1)
            for a in M.all_polys_lt(m):
                if not a or a[-1] != 1:
                    continue
                def L_func(g):
                    rem = M.p_mod(M.p_mul(a, g), M_poly)
                    return rem[deg_M - 1] if len(rem) == deg_M else 0

                # Exact direct pair contribution for {a, -a}
                # u-sum over monic u of deg l
                u_sum = 0j
                for u in M.monic_polys(l):
                    val = L_func(M.p_mul(tE2, M.p_mul(u, u)))
                    u_sum += zeta ** val
                # root product
                r_prod = 1 + 0j
                all_c_nz = True
                zero_unsigned = 0
                zero_signed = 0
                s_odd = 0
                for P in M_facs:
                    _, _, is_odd, s_P = split_info[P]
                    lc = L_func(crt_c[P])
                    if P in D_set and is_odd:
                        s_odd += 1
                        if lc == 0:
                            zero_signed += 1
                            all_c_nz = False
                            r_prod = 0j
                        else:
                            r_prod *= s_P * (zeta ** lc - zeta ** (-lc))
                    else:
                        fac_s = s_P if (P in D_set) else 1
                        if lc == 0:
                            zero_unsigned += 1
                            all_c_nz = False
                            r_prod *= 2.0 * fac_s
                        else:
                            r_prod *= -1.0 * fac_s
                pair_val = (u_sum * r_prod)
                real_pair = 2.0 * pair_val.real  # sum of a and -a
                # Integer check: real_pair should be an exact integer!
                int_pair = int(round(real_pair))
                assert abs(real_pair - int_pair) < 1e-6, f"Non-integer {real_pair}"
                total_nonzero_freq += mu_E * int_pair * (3.0 ** (-m))

                # Check Photon 011 Hankel criterion!
                # H_i = (L(tE^2 X^{u+v}))_{0<=u,v<i}
                vals = [L_func(M.p_mul(tE2, (0,) * k + (1,))) for k in range(2 * l + 1)]
                H_l = [[vals[u + v] for v in range(l)] for u in range(l)]
                H_l1 = [[vals[u + v] for v in range(l + 1)] for u in range(l + 1)]
                rl = rank_f3(H_l)
                rl1 = rank_f3(H_l1)
                jump = rl1 - rl
                pred_odd = all_c_nz and (jump == 1)
                actual_odd = (int_pair % 2 != 0)
                assert pred_odd == actual_odd, (
                    f"011 mismatch! D={D} E={E} a={a} int_pair={int_pair} "
                    f"all_c_nz={all_c_nz} jump={jump} rl={rl} rl1={rl1}"
                )
                if pred_odd:
                    passing_proj_pairs += 1
                # Also check our mod-4 channel A / B classification!
                if int_pair % 4 == 2:
                    if all_c_nz and jump == 0 and ((s_odd + rl) % 2 == 0):
                        mod4_channel_A += 1
                    elif zero_unsigned == 1 and zero_signed == 0 and jump == 1:
                        mod4_channel_B += 1
                    else:
                        raise AssertionError(
                            f"Unexpected 2 mod 4 case! int_pair={int_pair} jump={jump} "
                            f"s_odd={s_odd} rl={rl} zu={zero_unsigned} zs={zero_signed}"
                        )

    print(f"=== Photon 011 Exact Audit for d={d} (all 0<=j<=6d, all E<=d) ===")
    print(f"  ZERO mismatches on 011 parity criterion across ALL (D, E, {{a, -a}})!")
    print(f"  total_zero_freq    = {total_zero_freq:.6f}")
    print(f"  total_nonzero_freq = {total_nonzero_freq:.6f}")
    print(f"  total_sum          = {total_zero_freq + total_nonzero_freq:.6f} (exact sum r(f) at d=1 is 27)")
    print(f"  passing_proj_pairs = {passing_proj_pairs} (1 + passing mod 2 = {(1 + passing_proj_pairs)%2}, actual twins=7 mod 2 = 1)")
    print(f"  2-mod-4 channels   : Channel A (jump=0, K even, all L!=0) = {mod4_channel_A}, Channel B (jump=1, 1 unsigned L=0) = {mod4_channel_B}")


if __name__ == "__main__":
    check_d(1)
