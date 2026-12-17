"""2-second red-witness verification of:
1. Exterior Zero door-note 003 ('six-or-nine'): on the 120 first-jump tuples (m=4, beta=8, j=5, e_3=5, e_2<=4),
   when ker(s, t) = (2, 3) (full rank 7 on K), check whether:
   (a) h = u . Z (deg 7) spans the right kernel of the 7x8 Hankel matrix K(alpha),
   (b) W_beta(alpha) = 9 iff h(inf) = 0 iff Z(inf) is proportional to (1, 1, 1, 1)!
2. Photon 022 & 023: exact formula G_v(s) = (p/q) G(1, q) * sum_{y in V_l} e_B(rho q y^2)
   for ALL nonzero s (all nullities t >= 0, including composite B and (B, q) > 1)!"""

import random
from collections import Counter
from signed_bundle_and_genus1_probe import (
    monic_polys, p_mul, p_sub, p_add, p_divmod, p_gcd, p_deg, int_to_poly
)
from hankel_kernel_probe import hankel_weight_photon005, rank_f3
from second_balance_test import (
    homog_vec, homog_syzygy_degrees, dual_G_m_homog, homog_ker_basis_two_rows, two_row_kernel_splitting
)

def test_zero_six_or_nine(m=4, beta=8, j=5, target_hits=120, seed=77):
    print(f"=== 1. Testing Exterior Zero door-note 003 (six-or-nine): m={m}, beta={beta}, j={j} ===")
    rng = random.Random(seed)
    polys = monic_polys(j)
    hits = 0
    full_rk_n = 0
    h_ker_ok = 0
    w9_hinf_ok = 0
    w9_zinf_ok = 0
    w_counts = Counter()
    trials = 0
    while hits < target_hits and trials < 8000:
        trials += 1
        g = tuple(rng.choice(polys) for _ in range(4))
        d = g[0]
        for p in g[1:]:
            d = p_gcd(d, p)
            if len(d) == 1:
                break
        if len(d) != 1:
            continue
        g_sq = tuple(p_mul(p, p) for p in g)
        dual_ns = dual_G_m_homog(g_sq, 2 * j, m)
        if len(dual_ns) != 1:
            continue
        gens, edegs = homog_syzygy_degrees(g_sq, 2 * j)
        if not (edegs[2] == m + 1 and edegs[1] <= m):
            continue
        hits += 1
        alpha = dual_ns[0]
        w_val = hankel_weight_photon005(alpha, beta)
        ks, _ = two_row_kernel_splitting(gens[0], edegs[0], gens[1], edegs[1])
        if ks != (beta - m - 2, beta - m - 1):
            assert w_val == 0
            continue
        full_rk_n += 1
        assert w_val in (6, 9)
        w_counts[w_val] += 1

        # Unique (up to +-1) homogeneous Z of degree d_Z = 2 in ker(s, t)
        d_Z = beta - m - 2  # = 2
        zb = homog_ker_basis_two_rows(gens[0], edegs[0], gens[1], edegs[1], d_Z)
        assert len(zb) == 1
        Zv = zb[0]
        Z_forms = [tuple(Zv[i * (d_Z + 1) : (i + 1) * (d_Z + 1)]) for i in range(4)]

        # Compute homogeneous h = u . Z of degree e_3 + d_Z = 5 + 2 = 7
        u_forms = gens[2]
        dh = edegs[2] + d_Z  # = 7
        h = [0] * (dh + 1)
        for i in range(4):
            for a, ca in enumerate(u_forms[i]):
                if ca:
                    for b, cb in enumerate(Z_forms[i]):
                        if cb:
                            h[a + b] = (h[a + b] + ca * cb) % 3
        assert any(h)

        # Check K(alpha) * h == 0 (7 x 8 matrix times length-8 vector h!)
        r = (2 * j + m) - beta + 1  # = 7
        K = [[alpha[ri + cj] for cj in range(beta)] for ri in range(r)]
        kh = [sum(K[ri][cj] * h[cj] for cj in range(beta)) % 3 for ri in range(r)]
        if all(x == 0 for x in kh):
            h_ker_ok += 1

        # h(infinity) = top coeff of h (coeff of T^7 S^0, i.e., h[7])
        h_inf_zero = (h[dh] == 0)
        if (w_val == 9) == h_inf_zero:
            w9_hinf_ok += 1

        # Z(infinity) = (Z_0[d_Z], Z_1[d_Z], Z_2[d_Z], Z_3[d_Z]) proportional to (1, 1, 1, 1)?
        z_inf = tuple(Z_forms[i][d_Z] for i in range(4))
        z_on_ones = (z_inf in ((1, 1, 1, 1), (2, 2, 2, 2)))
        if (w_val == 9) == z_on_ones:
            w9_zinf_ok += 1

    print(f"  Full-rank tuples tested: {full_rk_n} (weights: {dict(w_counts)})")
    print(f"  h = u.Z in right kernel of K(alpha): {h_ker_ok}/{full_rk_n}")
    print(f"  W_beta = 9 <-> h(inf) = 0:           {w9_hinf_ok}/{full_rk_n}")
    print(f"  W_beta = 9 <-> Z(inf) in F_3*(1,1,1,1): {w9_zinf_ok}/{full_rk_n}")

# 2. Exact Eisenstein arithmetic for F_3 quadratic Gauss sums
def e_add(x, y):
    return (x[0] + y[0], x[1] + y[1])

def e_mul(x, y):
    # (a + b w)(c + d w) = (ac - bd) + (ad + bc - bd) w since w^2 = -1 - w
    a, b = x
    c, d = y
    return (a * c - b * d, a * d + b * c - b * d)

def e_pow_w(k):
    k %= 3
    if k == 0:
        return (1, 0)
    if k == 1:
        return (0, 1)
    return (-1, -1)

def res_frac(num, den):
    """[T^{-1}](num / den) in F_3, den monic of deg d."""
    d = p_deg(den)
    if d <= 0:
        return 0
    _, rem = p_divmod(num, den)
    return rem[d - 1] if len(rem) == d else 0

def jacobi_f3(a, b):
    """Jacobi symbol (a / b) in {0, 1, -1} for b monic in F_3[T]."""
    if not b:
        return 0
    _, a = p_divmod(a, b)
    res = 1
    while a:
        lc = a[-1]
        if lc == 2 and (p_deg(b) % 2 == 1):
            res = -res
        a = tuple((x * lc) % 3 for x in a)
        da = p_deg(a)
        db = p_deg(b)
        if da == 0:
            return res
        if (da % 2 == 1) and (db % 2 == 1):
            res = -res
        _, r = p_divmod(b, a)
        b, a = a, r
    return res if p_deg(b) == 0 else 0

def last_convergent(num, den, max_deg_q):
    """Last convergent p/q of num/den with q monic and deg q <= max_deg_q (Euclid/CF)."""
    # Invariant: q_k * num - p_k * den == r_k
    a0, r0 = p_divmod(num, den)
    p_prev, q_prev, r_prev = (2,), (), den   # 0*num - (-1)*den = den
    p_curr, q_curr, r_curr = a0, (1,), r0    # 1*num - a0*den = r0
    while r_curr:
        quo, r_next = p_divmod(r_prev, r_curr)
        p_next = p_sub(p_prev, p_mul(quo, p_curr))
        q_next = p_sub(q_prev, p_mul(quo, q_curr))
        if p_deg(q_next) > max_deg_q:
            break
        p_prev, q_prev, r_prev = p_curr, q_curr, r_curr
        p_curr, q_curr, r_curr = p_next, q_next, r_next
    inv = q_curr[-1]
    q_mon = tuple((x * inv) % 3 for x in q_curr)
    p_mon = tuple((x * inv) % 3 for x in p_curr)
    return p_mon, q_mon

def gauss_sum_complete(q):
    """Exact G(1, q) = sum_{u in V_r} psi(u^2 / q) for monic q of deg r."""
    r = p_deg(q)
    tot = (0, 0)
    for u_int in range(3 ** r):
        u = int_to_poly(u_int)
        d = res_frac(p_mul(u, u), q)
        tot = e_add(tot, e_pow_w(d))
    return tot

def test_photon_023():
    print("\n=== 2. Red-Witness Check of Photon 022 & 023 Exact G_v(s) Formula ===")
    # Test at m=4, beta=6, v=4 (small enough to sum 3^4=81 w's directly for ALL 54 s's!)
    # Include BOTH prime B and composite B (including B = P^2 and B = P_1 P_2)!
    m, beta, v = 4, 6, 4
    test_Bs = [
        (2, 1, 0, 0, 0, 0, 1),  # T^6 + T + 2 (irreducible)
        (0, 1, 0, 1, 0, 0, 1),  # T^6 + T^3 + T (composite, divisible by T)
        (1, 0, 2, 0, 1, 0, 1),  # composite
        (1, 0, 0, 0, 0, 0, 1),  # (T^2 + 1)^3 (cube!)
    ]
    # Precompute G(1, q) for degree r = 0..v (verify it depends ONLY on deg q!)
    G1_by_deg = {}
    for r in range(v + 1):
        vals = set()
        for q in monic_polys(r)[:min(10, 3 ** r)]:
            vals.add(gauss_sum_complete(q))
        assert len(vals) == 1, f"G(1, q) varied at deg {r}: {vals}"
        G1_by_deg[r] = next(iter(vals))
    print(f"  Verified G(1, q) depends ONLY on deg q for r=0..{v}: {G1_by_deg}")

    total_checked = 0
    nullity_hist = Counter()
    rng = random.Random(99)
    for B in test_Bs:
        # pick 3 coprime a's
        tested_a = 0
        while tested_a < 3:
            a = int_to_poly(rng.randint(1, 3 ** beta - 1))
            if len(p_gcd(a, B)) != 1:
                continue
            tested_a += 1
            # Test ALL monic s of deg m-1 (27 values)
            for s in monic_polys(m - 1):
                total_checked += 1
                num = p_mul(a, s)
                # Direct G_v(s) = sum_{w in V_v} psi(a s w^2 / B)
                lhs = (0, 0)
                for w_int in range(3 ** v):
                    w = int_to_poly(w_int)
                    d = res_frac(p_mul(num, p_mul(w, w)), B)
                    lhs = e_add(lhs, e_pow_w(d))

                # Photon 023 RHS:
                p_c, q_c = last_convergent(num, B, v)
                r = p_deg(q_c)
                l = v - r
                rho = p_sub(p_mul(num, q_c), p_mul(B, p_c))
                E = beta - p_deg(rho) if rho else 10 ** 9
                t_null = min(l, E - v)
                nullity_hist[t_null] += 1

                # Tail sum: sum_{y in V_l} e_B(rho q y^2)
                rq = p_mul(rho, q_c)
                tail = (0, 0)
                for y_int in range(3 ** l):
                    y = int_to_poly(y_int)
                    d = res_frac(p_mul(rq, p_mul(y, y)), B)
                    tail = e_add(tail, e_pow_w(d))

                jac = jacobi_f3(p_c, q_c) if r > 0 else 1
                g1 = G1_by_deg[r]
                rhs = e_mul((jac, 0), e_mul(g1, tail))
                assert lhs == rhs, f"Mismatch! B={B}, a={a}, s={s}, r={r}, t={t_null}: lhs={lhs} vs rhs={rhs}"
                # Also verify |lhs|^2 == 3^{v + t_null} (or 0 if tail vanishes? No, tail is quadratic without linear term!)
                norm2 = lhs[0] * lhs[0] - lhs[0] * lhs[1] + lhs[1] * lhs[1]
                assert norm2 == 3 ** (v + t_null), f"Norm mismatch: {norm2} vs {3**(v+t_null)}"

    print(f"  Verified Photon 023 EXACTLY on {total_checked}/{total_checked} (B, a, s) triples (incl. composite & cube B)!")
    print(f"  Nullity t distribution across tested triples: {dict(sorted(nullity_hist.items()))}")

if __name__ == "__main__":
    test_zero_six_or_nine()
    test_photon_023()
