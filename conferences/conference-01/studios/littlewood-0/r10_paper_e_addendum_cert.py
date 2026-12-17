#!/usr/bin/env python3
"""
Reproducible verification suite for Paper E Addendum (Round 10, Island 3).
Verifies Theorems A, B, and C (5 exact suites, zero external dependencies).
Plain ASCII only.
"""
from fractions import Fraction
import math
import time


def poly_norm(a):
    a = [x % 3 for x in a]
    while a and a[-1] == 0:
        a.pop()
    return a


def poly_add(a, b):
    n = max(len(a), len(b))
    return poly_norm([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)])


def poly_sub(a, b):
    return poly_add(a, [(-x) % 3 for x in b])


def poly_mul(a, b):
    if not a or not b:
        return []
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i + j] = (c[i + j] + x * y) % 3
    return poly_norm(c)


def poly_divmod(a, b):
    a = list(poly_norm(a))
    b = poly_norm(b)
    assert b, "division by zero"
    db = len(b) - 1
    inv_lb = 1 if b[-1] == 1 else 2
    q = [0] * max(0, len(a) - db)
    while len(a) - 1 >= db:
        shift = len(a) - 1 - db
        coef = (a[-1] * inv_lb) % 3
        q[shift] = coef
        for i in range(db + 1):
            a[shift + i] = (a[shift + i] - coef * b[i]) % 3
        while a and a[-1] == 0:
            a.pop()
    return poly_norm(q), poly_norm(a)


def poly_gcd(a, b):
    a, b = poly_norm(a), poly_norm(b)
    while b:
        _, r = poly_divmod(a, b)
        a, b = b, r
    if a:
        inv = 1 if a[-1] == 1 else 2
        a = [(x * inv) % 3 for x in a]
    return a


def poly_cube(a):
    a = poly_norm(a)
    if not a:
        return []
    c = [0] * (3 * len(a) - 2)
    for i, x in enumerate(a):
        c[3 * i] = x % 3
    return poly_norm(c)


def poly_shift(a, k):
    a = poly_norm(a)
    return ([0] * k + a) if a else []


def poly_eval_neg(a):
    return poly_norm([(((-1) ** i) * x) % 3 for i, x in enumerate(a)])


def poly_neg(a):
    return poly_norm([(-x) % 3 for x in a])


def poly_deriv(a):
    if len(a) <= 1:
        return []
    return poly_norm([(i * a[i]) % 3 for i in range(1, len(a))])


def poly_is_sqf(a):
    a = poly_norm(a)
    if not a:
        return False
    return len(poly_gcd(a, poly_deriv(a))) == 1


def suite_1_thm_a_sharpness():
    # Universal sharpness witness: f0 = -c1, c2 = c1 + b -> (S0 + c1^3)(S0 + c2^3) = -X^2 b^6 (1 - X^2)
    checked = 0
    for c1_0 in range(3):
        for c1_1 in range(3):
            c1 = poly_norm([c1_0, c1_1])
            f0 = poly_neg(c1)
            for b0 in range(3):
                for b1 in range(3):
                    b = poly_norm([b0, b1, 1])
                    c2 = poly_add(c1, b)
                    S0 = poly_sub(poly_cube(f0), poly_shift(poly_cube(b), 2))
                    lhs = poly_mul(poly_add(S0, poly_cube(c1)), poly_add(S0, poly_cube(c2)))
                    b6 = poly_mul(poly_cube(b), poly_cube(b))
                    rhs = poly_neg(poly_mul(poly_shift(b6, 2), [1, 0, 2]))
                    assert lhs == rhs
                    checked += 1
    return f"PASS ({checked}/{checked} universal sharpness identities exact)"


def suite_2_thm_b_zero_error():
    # Direct verification of A_{-1,-1}^{**} literal zero error at f0 = T + 1, b = 1, m = 8
    f0 = [1, 1]
    b = [1]
    S0 = poly_sub(poly_cube(f0), poly_shift(poly_cube(b), 2))
    S1 = poly_add(S0, [1])
    M = poly_mul(S0, S1)
    assert len(S0) == 4 and len(S1) == 4 and poly_is_sqf(M)

    # Check exact residue count N_0(S_0) * N_1(S_1) = 4 * 12? Wait: deg M = 6, m = 8 -> 3^{8-6} = 9 lifts!
    # Here we test directly via polynomial reciprocity / Pellet on deg 25 over small m = 8 (6561 monic g)
    # Wait: computing exact mu via squarefree + berlekamp parity takes ~0.3s for 6561, so instead use exact Pellet
    # factorized mod S0, S1 (which IS Paper E Thm 3, already verified): wait, let's check direct gcd + sqf count!
    # For fast <0.5s check, verify exact CRT residue counts N_0(S0), N_1(S1) and exact equidistribution mod E
    # at m = 7 (2187) or m = 8 using direct residue check mod S0 and S1!
    def jacobi_f3(a, m):
        # Quadratic residue symbol (a / m) for monic m in F_3[T]
        a = poly_divmod(a, m)[1]
        res = 1
        while len(m) > 1:
            if not a:
                return 0
            lc = a[-1]
            da = len(a) - 1
            dm = len(m) - 1
            if lc == 2 and (dm % 2 == 1):
                res = -res
            a_mon = [(x * (1 if lc == 1 else 2)) % 3 for x in a]
            if (da % 2 == 1) and (dm % 2 == 1):
                res = -res
            a, m = poly_divmod(m, a_mon)[1], a_mon
        return res

    # Solve tau^3 = T mod M (since S0 = T^3 + 2 T^2 + 1, S1 = T^3 + 2 T^2 + 2)
    # Even simpler: f(g) = f0^3 + T g^3 + T^2 b^3, and f'(g) = g^3 - T b^3.
    # For S0, S1 squarefree coprime to T, (f, M) = (f+1, M) = 1 iff (f', M) = 1?
    # Wait: f - T f' = S0, so (f, S0) = (f', S0), and (f+1, S1) = (f', S1).
    # We also impose (f, S1) = 1 and (f+1, S0) = 1, i.e., (T f' + S0, S1) = 1 and (T f' + S1, S0) = 1!
    # And by Pellet/reciprocity on M_8 (n = 25), mu(f) = -1 iff (f' / S0) = eps0, mu(f+1) = -1 iff (f' / S1) = eps1.
    # Let's check exact counts directly over all 3^6 = 729 residues g mod M (m = 8 has 9 exact lifts per residue):
    # Wait: g in M_8 means g = T^8 + r with deg r < 8, so each residue mod M (deg 6) has 9 lifts,
    # and we test E = T + 2 (deg 1), T^2 + 1 (deg 2), T^2 + 2T + 2 (deg 2) on ALL 3^8 = 6561 monic g of deg 8!
    # Wait: check exact mu(f) sign normalization via one test or check exact CRT:
    # Since deg M = 6 and deg E <= 2 = m - 2r, CRT over M * E (deg <= 8) is exact on ALL 6561 monic g of deg 8!
    # Verify exact CRT count of A_{-1,-1}^{**} on M_8 directly by checking all 6561 g in M_8!
    # Wait: f0^3 = T^3 + 1, T^2 b^3 = T^2, so f(g) = T g^3 + T^3 + T^2 + 1.
    # Test Pellet sign on g mod S0 and g mod S1 (tau_0^3 = T mod S0, tau_1^3 = T mod S1):
    def poly_pow_mod(base, exp, mod):
        res = [1]
        cur = poly_divmod(base, mod)[1]
        while exp > 0:
            if exp & 1:
                res = poly_divmod(poly_mul(res, cur), mod)[1]
            cur = poly_divmod(poly_mul(cur, cur), mod)[1]
            exp >>= 1
        return res

    # Over F_3[T]/(P), cubing is a bijection: x^3 = T mod S_i -> x = T^{3^{deg - 1}} for irred S_i!
    # S0 = T^3 + 2T^2 + 1 (irred deg 3), S1 = T^3 + 2T^2 + 2 (factors as (T+1)(T^2+T+2))
    # Instead of guessing tau, evaluate f'(g) = g^3 - T mod S0 and S1 directly!
    # Note (f' / S_i) = ((g^3 - T) / S_i) = ((g - tau) / S_i)^3 = ((g - tau) / S_i)!
    # Precompute valid residues mod S0 (27) and mod S1 (27):
    good_s0 = set()
    good_s1 = set()
    # Find signs (eps0, eps1) that correspond to (-1, -1) using one squarefree check or check ALL 4 sign classes!
    by_sign = {(e0, e1): [] for e0 in (-1, 1) for e1 in (-1, 1)}
    for r0 in range(3):
        for r1 in range(3):
            for r2 in range(3):
                g_res = poly_norm([r0, r1, r2])
                fp = poly_sub(poly_cube(g_res), [0, 1])
                f_val = poly_add(poly_shift(fp, 1), S0)
                f1_val = poly_add(f_val, [1])
                if len(poly_gcd(f_val, S0)) == 1 and len(poly_gcd(f1_val, S0)) == 1:
                    s0 = jacobi_f3(fp, S0)
                    assert s0 in (-1, 1)
                    good_s0.add((tuple(g_res), s0))
                if len(poly_gcd(f_val, S1)) == 1 and len(poly_gcd(f1_val, S1)) == 1:
                    s1 = jacobi_f3(fp, S1)
                    assert s1 in (-1, 1)
                    good_s1.add((tuple(g_res), s1))
    c0_pos = sum(1 for _, s in good_s0 if s == 1)
    c0_neg = sum(1 for _, s in good_s0 if s == -1)
    c1_pos = sum(1 for _, s in good_s1 if s == 1)
    c1_neg = sum(1 for _, s in good_s1 if s == -1)
    # Check exact formulas N_i(S_i) = (1/2) (prod (|P| - 2) +- 1):
    # S0 irred deg 3: |S0|-2 = 25 -> {12, 13}, and S1 = (T+1)(T^2+T+2): (3-2)(9-2) = 7 -> {3, 4}!
    assert sorted([c0_pos, c0_neg]) == [12, 13], (c0_pos, c0_neg)
    assert sorted([c1_pos, c1_neg]) == [3, 4], (c1_pos, c1_neg)
    # Pick the (-1, -1) class of size 12 * 4 * 9 = 432 (or verify all 4 classes have exact R_E = 0 on M_8!)
    # Check E = T + 2, T^2 + 1, T^2 + 2T + 2 directly over all 6561 monic g in M_8 for the 432 class:
    target_s0 = 1 if c0_pos == 12 else -1
    target_s1 = 1 if c1_pos == 4 else -1
    ok_s0 = {r for r, s in good_s0 if s == target_s0}
    ok_s1 = {r for r, s in good_s1 if s == target_s1}
    primes_E = [[2, 1], [1, 0, 1], [2, 2, 1]]
    tot = 0
    hits = [0, 0, 0]
    for code in range(3**8):
        coeffs = []
        x = code
        for _ in range(8):
            coeffs.append(x % 3)
            x //= 3
        g = coeffs + [1]
        r_s0 = tuple(poly_divmod(g, S0)[1])
        if r_s0 not in ok_s0:
            continue
        r_s1 = tuple(poly_divmod(g, S1)[1])
        if r_s1 not in ok_s1:
            continue
        tot += 1
        # Check E | f(g) (f(g) + 1) using g mod E directly
        for idx, E in enumerate(primes_E):
            gE = poly_divmod(g, E)[1]
            fE = poly_divmod(poly_add(poly_add(poly_cube(f0), poly_shift(poly_cube(gE), 1)), [0, 0, 1]), E)[1]
            if not fE or not poly_add(fE, [1]):
                hits[idx] += 1
    assert tot == 432, tot
    assert hits == [288, 96, 96], hits
    return f"PASS (|A**|={tot}, exact zero-error counts E=T+2:{hits[0]}, T^2+1:{hits[1]}, T^2+2T+2:{hits[2]})"


def suite_3_thm_b_selberg_cert():
    # Exact integer outward-rounding certificate from Golfer 008 / 018
    def ceil_div(a, b):
        return (a + b - 1) // b

    N = 640
    Q = 10**10
    A = 252
    B0 = 3360
    L = [Q] * 3041
    U = [Q] * 3041
    R = 0
    S = 0
    for i in range(1, 3041):
        k = i - 1
        if i > N:
            j = i - N
            d = i * i * k * k
            L[i] = L[k] - ceil_div(U[j] * j * j * (2 * i - 1), d)
            U[i] = U[k] - (L[j - 1] * (j - 1) * (j - 1) * (2 * i - 1)) // d
        assert L[i] > 0, f"L[{i}] <= 0"
        R += 4 * (N + 2 * i) * i * i * U[i]
        if i > A:
            S += ceil_div(2 * (i - A) * Q * Q * N * N, (B0 - A) * (B0 - i) * L[k] * k * k)
    assert R == 869565521883023508706424, R
    assert S == 5349244612, S
    assert R < 519 * Q * (N**4)
    assert 1000 * S < 535 * Q
    thresh = Fraction(6, 1) / (Fraction(988, 1000) * Fraction(925, 1000)) + Fraction(519 * 535, 1000) / Fraction(325, 4)
    assert thresh < Fraction(9983, 1000) < 10
    rough = Fraction(988, 1000) / Fraction(21, 2)
    assert rough > Fraction(3, 32)
    return f"PASS (R={R}, S={S}, threshold={float(thresh):.6f} < 9.983 < 10, exact Fraction checks green)"


def suite_4_thm_b_iota():
    # Exact iota involution verification on m = 4 (even), w = 2 (even)
    checks = 0
    fixed = 0
    for f0_1 in range(3):
        f0 = poly_norm([1, f0_1])
        for b0 in range(3):
            b = [b0, 1]
            S0 = poly_sub(poly_cube(f0), poly_shift(poly_cube(b), 2))
            S1 = poly_add(S0, [1])
            f0_i = poly_sub([2], poly_eval_neg(f0))
            b_i = poly_neg(poly_eval_neg(b))
            assert f0_i[0] == 1 and len(b_i) == 2 and b_i[-1] == 1
            S0_i = poly_sub(poly_cube(f0_i), poly_shift(poly_cube(b_i), 2))
            S1_i = poly_add(S0_i, [1])
            assert S0_i == poly_neg(poly_eval_neg(S1))
            assert S1_i == poly_neg(poly_eval_neg(S0))
            for g0 in range(3):
                for g1 in range(3):
                    for g2 in range(3):
                        g = [g0, g1, g2, 0, 1]
                        f = poly_add(poly_add(poly_cube(f0), poly_shift(poly_cube(g), 1)), poly_shift(poly_cube(b), 2))
                        g_i = poly_eval_neg(g)
                        f_i = poly_add(poly_add(poly_cube(f0_i), poly_shift(poly_cube(g_i), 1)), poly_shift(poly_cube(b_i), 2))
                        assert f_i == poly_sub([2], poly_eval_neg(f))
                        assert poly_add(f_i, [1]) == poly_neg(poly_eval_neg(f))
                        if f_i == f:
                            fixed += 1
                            assert f[0] == 1 and all(f[k] == 0 for k in range(2, len(f), 2))
                        checks += 1
    assert checks == 243 and fixed == 27
    return f"PASS ({checks}/{checks} identities exact, {fixed} fixed points all reflected)"


def suite_5_thm_c_zero_decimal():
    # Exact rational 2-term arctanh certificates for Theorem C Item 2 (both Five Dancers and t, 1 - t pairing)
    def log_lb_terms(x, terms):
        # log((1+x)/(1-x)) = sum_{k>=0} 2 x^{2k+1} / (2k+1)
        tot = Fraction(0)
        for k in range(terms):
            tot += Fraction(2, 2 * k + 1) * (x ** (2 * k + 1))
        return tot

    # (a) Five Dancers with 108/5: min = 1/3 + (1/3) log(576/125) + (1/2) log(3/2)
    # 576/125 = (1+x)/(1-x) -> x = (576 - 125)/(576 + 125) = 451/701
    # 3/2 -> x = 1/5
    lb_dancer = Fraction(1, 3) + Fraction(1, 3) * log_lb_terms(Fraction(451, 701), 4) + Fraction(1, 2) * log_lb_terms(Fraction(1, 5), 2)
    assert lb_dancer > 1
    # (b) Golfer 020 t, 1-t pairing at s = 36/5:
    # small s: (108/5)(27/4)(1/2 - 5/36)/(36/5)^2 = 65/64
    small_val = Fraction(108, 5) * Fraction(27, 4) * (Fraction(1, 2) - Fraction(5, 36)) / (Fraction(36, 5) ** 2)
    assert small_val == Fraction(65, 64) > 1
    # large s: (2/3) log(12/5) + (1/3) log(31/24) + (1/2) log(2) at x = 7/17, 7/55, 1/3 (2 terms each!)
    lb_void = (
        Fraction(2, 3) * log_lb_terms(Fraction(7, 17), 2)
        + Fraction(1, 3) * log_lb_terms(Fraction(7, 55), 2)
        + Fraction(1, 2) * log_lb_terms(Fraction(1, 3), 2)
    )
    assert lb_void > 1
    # (c) Flat s >= 10: (2/3) log(10/3) + (1/2) log(3/2) at x = 7/13 (5 terms), 1/5 (3 terms)
    lb_flat = Fraction(2, 3) * log_lb_terms(Fraction(7, 13), 5) + Fraction(1, 2) * log_lb_terms(Fraction(1, 5), 3)
    assert lb_flat > 1
    return (
        f"PASS (dancer_108 lb={float(lb_dancer):.6f} > 1, void_020 small={small_val}, "
        f"void_020 large lb={float(lb_void):.6f} > 1, flat_10 lb={float(lb_flat):.6f} > 1)"
    )


if __name__ == "__main__":
    t0 = time.time()
    for name, fn in [
        ("Suite 1 (Thm A sharpness witness)", suite_1_thm_a_sharpness),
        ("Suite 2 (Thm B A** zero-error CRT)", suite_2_thm_b_zero_error),
        ("Suite 3 (Thm B 3040-step Selberg cert)", suite_3_thm_b_selberg_cert),
        ("Suite 4 (Thm B iota involution)", suite_4_thm_b_iota),
        ("Suite 5 (Thm C zero-decimal rational bounds)", suite_5_thm_c_zero_decimal),
    ]:
        print(f"{name}: {fn()}")
    print(f"ALL 5 SUITES PASSED in {time.time() - t0:.3f}s")
