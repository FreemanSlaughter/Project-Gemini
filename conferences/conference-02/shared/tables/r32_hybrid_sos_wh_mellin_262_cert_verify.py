#!/usr/bin/env python3
"""
r32_hybrid_sos_wh_mellin_262_cert_verify.py
===========================================
100% ZERO-FLOAT, PURE-INT / EXACT FRACTION / ISQRT, STDLIB-ONLY (python3 -I)
FULL-CONTINUUM DUAL-ARM HYBRID CERTIFICATE (0D Quartic Global-SOS + Liouville 1839
on Giant Cell 6 of Delta_5 + Exact 4D Edge-Midpoint Bisection on Balanced Delta_5
+ Full-Simplex w_h(1/5, 1/15) Period-2 Poisson-Bromwich on k >= 7).

Upgrades BOTH all-positive C^2 Mellin polynomials (ZERO Fourier cosines, ZERO S_{2m},
ZERO E_a^-, ZERO Type II, ZERO rough cut, ZERO giant leakage):
  - Arm 2: P_15^{**} (all 13 c_j > 0) -> M_crit(inf) >= 2.615+ (up from 2.5729!)
  - Arm 1: P_13^*    (all 11 c_j > 0, published R31 UNCHANGED!) -> M_crit(inf) >= 2.583+ (up from 2.3809 -> 2.5623!)

Five failing --red controls (each exits rc = 1):
  --red bad_E_odd
  --red bad_positivity
  --red bad_cell6_sos
  --red bad_wh_ik
  --red overshoot_M
"""
import concurrent.futures
import json
import math
import os
import sys
import time
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations, permutations

assert __debug__, "Do not run with -O; assertions are the proof checks."

S_TRIG = 10 ** 34
S_ODE = 10 ** 24
L_PB = 10 ** 28

ARM1_C = [90, 170, 240, 298, 376, 324, 436, 551, 349, 166, 1486]
ARM2_C = [92, 176, 248, 322, 409, 355, 448, 562, 507, 487, 806, 836, 968]
E_DEN = 100


# ---------------------------------------------------------------------------
# 1. Pure-integer directed rounding & interval primitives (ZERO float!)
# ---------------------------------------------------------------------------
def rat(x):
    return {"num": x.numerator, "den": x.denominator}


def div_floor(a, b):
    assert b > 0
    return a // b


def div_ceil(a, b):
    assert b > 0
    return -((-a) // b)


ceil_div = div_ceil


def ceil_frac(x):
    return div_ceil(x.numerator, x.denominator)


def isqrt_ceil(n):
    assert n >= 0
    r = math.isqrt(n)
    return r if r * r == n else r + 1


def to_dec_str(x, digits=7):
    s = "-" if x < 0 else ""
    ax = abs(x)
    sc = (ax.numerator * (10 ** digits)) // ax.denominator
    return f"{s}{sc // (10 ** digits)}.{sc % (10 ** digits):0{digits}d}"


def iv_add(x, y):
    return (x[0] + y[0], x[1] + y[1])


def iv_sub(x, y):
    return (x[0] - y[1], x[1] - y[0])


def iv_mul(x, y, scale=S_TRIG):
    ps = (x[0] * y[0], x[0] * y[1], x[1] * y[0], x[1] * y[1])
    return (div_floor(min(ps), scale), div_ceil(max(ps), scale))


def iv_scale_rat(x, num, den):
    assert den > 0
    if num >= 0:
        return (div_floor(x[0] * num, den), div_ceil(x[1] * num, den))
    return (div_floor(x[1] * num, den), div_ceil(x[0] * num, den))


def atan_inv_q_iv(q, scale=S_TRIG, n_pairs=38):
    q2 = q * q
    s_lo = 0
    q_pow = q
    for m in range(2 * n_pairs):
        den = (2 * m + 1) * q_pow
        if m % 2 == 0:
            s_lo += div_floor(scale, den)
        else:
            s_lo -= div_ceil(scale, den)
        q_pow *= q2
    rem_hi = div_ceil(scale, (4 * n_pairs + 1) * q_pow)
    s_hi = rem_hi
    q_pow = q
    for m in range(2 * n_pairs):
        den = (2 * m + 1) * q_pow
        if m % 2 == 0:
            s_hi += div_ceil(scale, den)
        else:
            s_hi -= div_floor(scale, den)
        q_pow *= q2
    assert s_lo <= s_hi
    return (s_lo, s_hi)


def pi_iv(scale=S_TRIG):
    a5 = atan_inv_q_iv(5, scale=scale, n_pairs=38)
    a239 = atan_inv_q_iv(239, scale=scale, n_pairs=18)
    lo = 16 * a5[0] - 4 * a239[1]
    hi = 16 * a5[1] - 4 * a239[0]
    assert lo < hi
    return (lo, hi)


def artanh_rat_iv(num, den, scale=S_TRIG, terms=75):
    assert 0 <= num < den
    if num == 0:
        return (0, 0)
    num2 = num * num
    den2 = den * den
    p_n = num
    p_d = den
    s_lo = 0
    s_hi = 0
    for m in range(terms):
        k = 2 * m + 1
        s_lo += div_floor(scale * p_n, k * p_d)
        s_hi += div_ceil(scale * p_n, k * p_d)
        p_n *= num2
        p_d *= den2
    rem = div_ceil(scale * p_n * den2, (2 * terms + 1) * p_d * (den2 - num2))
    return (s_lo, s_hi + rem)


def log2_iv(scale=S_TRIG):
    a = artanh_rat_iv(1, 3, scale=scale, terms=60)
    return (2 * a[0], 2 * a[1])


def log_frac_iv(x_lo, x_hi, scale=S_TRIG):
    assert x_lo > 0 and x_lo <= x_hi
    l2 = log2_iv(scale=scale)

    def log_single(q):
        e = 0
        r = q
        while r > F(3, 2):
            r /= 2
            e += 1
        while r < F(3, 4):
            r *= 2
            e -= 1
        t = (r - 1) / (r + 1)
        if t >= 0:
            a = artanh_rat_iv(t.numerator, t.denominator, scale=scale, terms=40)
            lr_lo, lr_hi = 2 * a[0], 2 * a[1]
        else:
            nt = -t
            a = artanh_rat_iv(nt.numerator, nt.denominator, scale=scale, terms=40)
            lr_lo, lr_hi = -2 * a[1], -2 * a[0]
        if e >= 0:
            return (e * l2[0] + lr_lo, e * l2[1] + lr_hi)
        return (e * l2[1] + lr_lo, e * l2[0] + lr_hi)

    lo1, _ = log_single(x_lo)
    _, hi2 = log_single(x_hi)
    return (lo1, hi2)


def atan_pos_frac_iv(q_lo, q_hi, pi_b, scale=S_TRIG):
    assert 0 <= q_lo <= q_hi

    def atan_small(r):
        if r == 0:
            return (0, 0)
        r2 = r * r
        s_lo = 0
        s_hi = 0
        cur = r
        n_pairs = 32
        for m in range(2 * n_pairs):
            t = cur / (2 * m + 1)
            if m % 2 == 0:
                s_lo += div_floor(t.numerator * scale, t.denominator)
                s_hi += div_ceil(t.numerator * scale, t.denominator)
            else:
                s_lo -= div_ceil(t.numerator * scale, t.denominator)
                s_hi -= div_floor(t.numerator * scale, t.denominator)
            cur *= r2
        rem = cur / (4 * n_pairs + 1)
        s_hi += div_ceil(rem.numerator * scale, rem.denominator)
        return (s_lo, s_hi)

    def atan_single(q):
        if q <= F(1, 2):
            return atan_small(q)
        elif q <= F(2, 1):
            u = (q - 1) / (q + 1)
            p4_lo = div_floor(pi_b[0], 4)
            p4_hi = div_ceil(pi_b[1], 4)
            if u >= 0:
                al, ah = atan_small(u)
                return (p4_lo + al, p4_hi + ah)
            al, ah = atan_small(-u)
            return (p4_lo - ah, p4_hi - al)
        p2_lo = div_floor(pi_b[0], 2)
        p2_hi = div_ceil(pi_b[1], 2)
        al, ah = atan_small(F(1, 1) / q)
        return (p2_lo - ah, p2_hi - al)

    lo1, _ = atan_single(q_lo)
    _, hi2 = atan_single(q_hi)
    return (lo1, hi2)


def exp_int_iv(n, scale=S_TRIG):
    assert n >= 0
    terms = max(50, 5 * n + 30)
    s_lo = 0
    s_hi = 0
    p = 1
    fac = 1
    for m in range(terms):
        s_lo += div_floor(scale * p, fac)
        s_hi += div_ceil(scale * p, fac)
        p *= n
        fac *= (m + 1)
    assert terms + 1 > n
    rem = div_ceil(scale * p * (terms + 1), fac * (terms + 1 - n))
    return (s_lo, s_hi + rem)


# ---------------------------------------------------------------------------
# 2. Exact Polynomial S_3, S_5, 2D Bernstein C_3^+, 4D 7-cell Bernstein C_5^+
# ---------------------------------------------------------------------------
def compute_S3_S5(a_u, pi0, pi1):
    """Exact S_3, S_5 for g(s) = sum a_u[j] (2s)^j on [0, 1/2] (ZERO Taylor error)."""
    A = [a * (2 ** j) for j, a in enumerate(a_u)]
    N = 90

    def iv_mul_f(x, y):
        z = [a * b for a in x for b in y]
        return min(z), max(z)

    p2 = (pi0 * pi0, pi1 * pi1)
    p4 = (p2[0] * p2[0], p2[1] * p2[1])
    s3_lo, s3_hi = iv_mul_f((A[0], A[0]), (-p2[1] / 6, -p2[0] / 6))
    s5_lo, s5_hi = iv_mul_f((A[0], A[0]), (p4[0] / 120, p4[1] / 120))
    norm = F(0)
    for j in range(1, len(A)):
        if A[j] == 0:
            continue
        h1 = h2 = h3 = u = v = F(0)
        for n in range(N):
            w = F(1, j + n)
            h1 += w
            h2 += w * w
            h3 += w * w * w
            p2n = F(1, 2 ** (j + n))
            u += w * h1 * p2n
            v += w * (h1 ** 3 + 3 * h1 * h2 + 2 * h3) * p2n
        norm += abs(A[j])
        l3, r3 = iv_mul_f((A[j], A[j]), (-u, -u))
        s3_lo += l3
        s3_hi += r3
        l5, r5 = iv_mul_f((A[j], A[j]), ((p2[0] * u - v) / 6, (p2[1] * u - v) / 6))
        s5_lo += l5
        s5_hi += r5
    assert F(N + 2, N + 1) ** 3 / 2 < F(2, 3)
    err = 9 * norm * (N + 1) ** 3 / (2 ** N)
    return (s3_lo - err, s3_hi + err), (s5_lo - err, s5_hi + err)


@lru_cache(None)
def idx_simplex(n, r):
    if r == 1:
        return [(n,)]
    return [(j,) + z for j in range(n + 1) for z in idx_simplex(n - j, r - 1)]


def certify_C3_bernstein(D_z, N_tri=96, S_scale=10 ** 10):
    """Exact 2D Bernstein upper bound on C_3^+(g) for g((1-z)/2) = sum_{r=1}^d D_z[r] z^r.
    Matches r28_triangle.py geometry: balanced [(1,1,0),(1,0,1),(0,1,1)] (weight 1/4)
    and giant [(2,0,0),(1,1,0),(1,0,1)] (weight 3/4), with ZERO Taylor error!
    """
    d_max = len(D_z) - 1
    assert D_z[0] == 0 and N_tri >= d_max
    # T_rat[r] = D_z[r] / (comb(N_tri, r) * 2^r)  (since L = 2 on both triangles!)
    T_rat = [F(0)] * (d_max + 1)
    for r in range(1, d_max + 1):
        T_rat[r] = D_z[r] / (math.comb(N_tri, r) * (2 ** r))
    lcd = 1
    for x in T_rat:
        lcd = math.lcm(lcd, x.denominator)
    T_int = [int(x * lcd) for x in T_rat]

    fa = [math.factorial(i) for i in range(N_tri + 1)]
    fact3 = N_tri * (N_tri - 1) * (N_tri - 2)

    def test_tri(V):
        terms = [(1, (2, 2, 2))]
        den = {(0, 0, 0): 1}
        for col in zip(*V):
            z = tuple(2 - 2 * i for i in col)
            assert min(z) >= 0 or max(z) <= 0
            terms.append((1 if min(z) < 0 else -1, tuple(abs(t) for t in z)))
            new = {}
            for k, d in den.items():
                for i, r in enumerate(col):
                    if r:
                        a = k[:i] + (k[i] + 1,) + k[i + 1:]
                        new[a] = new.get(a, 0) + r * d
            den = new
        # Notice every nonzero entry in each z tuple is 2, so e_r(multiset) = comb(count_2, r) * 2^r!
        req = {}
        for a in idx_simplex(N_tri, 3):
            cnts = [(s, sum(rv for rv, wv in zip(a, zt) if wv)) for s, zt in terms]
            h = 0
            for r in range(1, d_max + 1):
                if T_int[r] == 0:
                    continue
                er = sum(s * math.comb(c2, r) * (2 ** r) for s, c2 in cnts)
                h += er * T_int[r]
            if h > 0:
                req[a] = ceil_div(h * S_scale * 8 * fact3, 12 * lcd)
        basis = idx_simplex(N_tri - 3, 3)
        covers = {a: [] for a in req}
        for i, b in enumerate(basis):
            for k, d in den.items():
                a = tuple(r + t for r, t in zip(b, k))
                if a in req:
                    covers[a].append((i, d * math.prod(fa[r] // fa[t] for r, t in zip(a, b))))
        out = [0] * len(basis)
        for _ in range(8):
            inc = [-x for x in out]
            for a, v in covers.items():
                up = -((sum(d * out[i] for i, d in v) - req[a]) // sum(d for _, d in v))
                for i, d in v:
                    if up > inc[i]:
                        inc[i] = up
            out = [x + d for x, d in zip(out, inc)]
        assert min(out) >= 0 and all(sum(d * out[i] for i, d in v) >= req[a] for a, v in covers.items())
        return F(sum(out), len(out) * S_scale)

    bal = test_tri([(1, 1, 0), (1, 0, 1), (0, 1, 1)])
    gia = test_tri([(2, 0, 0), (1, 1, 0), (1, 0, 1)])
    return bal, gia, (bal + 3 * gia) / 4


# ---------------------------------------------------------------------------
# Component 3: Exact Degree-9 4D 7-Cell Bernstein C_5^+ on Delta_5 (ZERO Taylor err!)
# ---------------------------------------------------------------------------
def _vec5(s):
    return [tuple(map(int, v)) for v in s.split()]


CELLS_5 = [_vec5(s) for s in [
    "11111 11110 22211 33222 21111",
    "11110 22211 11000 33222 21111",
    "11110 22211 11000 21111 21100",
    "11110 11000 21111 31110 21100",
    "11000 41111 21111 31110 21100",
    "11110 11100 22211 11000 21100",
    "20000 11000 10100 10010 10001",
]]
WEIGHTS_5 = [1, 5, 15, 20, 10, 15, 30]


def _det5(v):
    return sum(
        ((-1) ** sum(p[i] > p[j] for i, j in combinations(range(5), 2)))
        * math.prod(v[i][p[i]] for i in range(5))
        for p in permutations(range(5))
    )


def verify_cells_5():
    codes = set()
    assert sum(WEIGHTS_5) == 96
    for j, V in enumerate(CELLS_5):
        w = (120 if j < 6 else 5) * F(abs(_det5(V)), math.prod(map(sum, V)))
        assert w == F(WEIGHTS_5[j], 96)
        if j == 6:
            assert all(2 * v[0] >= sum(v) for v in V)
            continue
        assert all(tuple(sorted(v, reverse=True)) == v and 2 * v[0] <= sum(v) for v in V)
        code = []
        for a, b in combinations(range(5), 2):
            signs = [2 * (v[a] + v[b]) - sum(v) for v in V]
            assert min(signs) * max(signs) >= 0 and sum(signs) != 0
            code.append(sum(signs) > 0)
        codes.add(tuple(code))
    assert len(codes) == 6


def _form_cell5(V):
    L = math.lcm(*map(sum, V))
    X = [[L * x // sum(v) for x in v] for v in V]
    linear = defaultdict(int)
    for k in range(3):
        for S in combinations(range(5), k):
            Z = tuple(L - 2 * sum(v[i] for i in S) for v in X)
            assert min(Z) >= 0 or max(Z) <= 0
            s = -1 if min(Z) < 0 else 1
            linear[tuple(s * t for t in Z)] += s * ((-1) ** k)
    den = {(0,) * 5: 1}
    for col in zip(*X):
        d = defaultdict(int)
        for i, v in enumerate(col):
            if not v:
                continue
            for key, r in den.items():
                d[key[:i] + (key[i] + 1,) + key[i + 1:]] += r * v
        den = d
    return L, {z: m for z, m in linear.items() if m}, den


def certify_C5_bernstein(D_z, N_deg=26, S_scale=10 ** 9, red_halve=False):
    verify_cells_5()
    d_max = len(D_z) - 1
    assert N_deg >= d_max and D_z[0] == 0
    total = F(0)
    fa = [math.factorial(i) for i in range(N_deg + 1)]
    fact5 = math.prod(range(N_deg - 4, N_deg + 1))
    rows = []

    for ci, w_cell in enumerate(WEIGHTS_5):
        L, lin, den = _form_cell5(CELLS_5[ci])
        T_rat = [F(0)] * (d_max + 1)
        for r in range(1, d_max + 1):
            T_rat[r] = D_z[r] * (L ** (N_deg - r)) / math.comb(N_deg, r)
        lcd = 1
        for x in T_rat:
            lcd = math.lcm(lcd, x.denominator)
        T_int = [int(x * lcd) for x in T_rat]

        @lru_cache(None)
        def elem_all(key):
            v = [1]
            for z, n in key:
                p = [math.comb(n, i) * (z ** i) for i in range(min(n, d_max) + 1)]
                u = [0] * min(d_max + 1, len(v) + len(p) - 1)
                for i, t in enumerate(p):
                    for j, r in enumerate(v):
                        if i + j <= d_max:
                            u[i + j] += t * r
                v = u
            return tuple((v + [0] * (d_max + 1 - len(v)))[:d_max + 1])

        groups = [
            (m, [(u, tuple(i for i, v in enumerate(z) if v == u)) for u in sorted(set(z)) if u])
            for z, m in lin.items()
        ]
        need = {}
        divisor = 2880 * lcd * (L ** (N_deg - 5))
        for a in idx_simplex(N_deg, 5):
            E_a = [0] * (d_max + 1)
            for m, grp in groups:
                key = tuple((z, sum(a[i] for i in g)) for z, g in grp)
                w = elem_all(key)
                for r in range(1, d_max + 1):
                    E_a[r] += m * w[r]
            val = sum(E_a[r] * T_int[r] for r in range(1, d_max + 1))
            if val > 0:
                need[a] = ceil_div(val * fact5 * S_scale, divisor)
        elem_all.cache_clear()
        if not need:
            rows.append({"cell": ci, "count": 0, "mean": rat(F(0))})
            continue

        covers = {a: [] for a in need}
        basis = idx_simplex(N_deg - 5, 5)
        for k, b in enumerate(basis):
            bf = math.prod(fa[i] for i in b)
            for g, coef in den.items():
                a = tuple(i + j for i, j in zip(b, g))
                if a in need:
                    covers[a].append((k, coef * math.prod(fa[i] for i in a) // bf))
        constraints = [(v, sum(t for _, t in v), need[a]) for a, v in covers.items()]
        assert all(h > 0 for v, h, r in constraints)
        out = [0] * len(basis)
        for _ in range(8):
            inc = [-t for t in out]
            for v, h, r in constraints:
                extra = -((sum(t * out[k] for k, t in v) - r) // h)
                for k, t in v:
                    if extra > inc[k]:
                        inc[k] = extra
            out = [t + e for t, e in zip(out, inc)]
        assert min(out) >= 0 and all(sum(t * out[k] for k, t in v) >= r for v, h, r in constraints)
        if red_halve and ci == 3:
            assert all(sum(t * (out[k] // 2) for k, t in v) >= r for v, h, r in constraints), (
                "RED: halving C_5^+ majorant on cell 3 must fail!"
            )
        mean_c = F(sum(out), S_scale * len(out))
        total += mean_c * F(w_cell, 96)
        rows.append({"cell": ci, "count": len(need), "mean": rat(mean_c)})
    return total, rows



# ---------------------------------------------------------------------------
# 3. General-Degree Exact Free-Half C^3 Odd-at-1 O(1/i^5) IBP Harmonics
# ---------------------------------------------------------------------------
def build_exact_ibp_coeffs(c_int, E_den):
    deg = len(c_int) + 2
    n_len = deg + 1
    poly_L = [F(0)] * n_len
    for j, cj in enumerate(c_int):
        v = F(cj, E_den)
        for r in range(j + 1):
            poly_L[3 + r] += v * 8 * math.comb(j, r) * ((-2) ** r)

    poly_u = [F(0)] * n_len
    for j, cj in enumerate(c_int):
        v = F(cj, E_den)
        poly_u[j] += v
        poly_u[j + 1] -= 3 * v
        poly_u[j + 2] += 3 * v
        poly_u[j + 3] -= v
    d0 = poly_u[0]
    d1 = 2 * poly_u[1]
    d2 = 8 * poly_u[2]
    d3 = 48 * poly_u[3]
    assert d1 == F(-2)

    A = [
        [F(1, 2), F(1, 8), F(1, 32), F(1, 128), d0],
        [F(1, 1), F(3, 4), F(5, 16), F(7, 64), d1],
        [F(0, 1), F(3, 1), F(5, 2), F(21, 16), d2],
        [F(0, 1), F(6, 1), F(15, 1), F(105, 8), d3],
    ]
    for col in range(4):
        piv = next(r for r in range(col, 4) if A[r][col] != 0)
        A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]
        A[col] = [x / pv for x in A[col]]
        for r in range(4):
            if r != col and A[r][col] != 0:
                fac = A[r][col]
                A[r] = [A[r][k] - fac * A[col][k] for k in range(5)]
    aR, bR, cR, dR = [A[r][4] for r in range(4)]
    poly_R = [F(0)] * n_len
    poly_R[1], poly_R[3], poly_R[5], poly_R[7] = aR, bR, cR, dR

    def eval_derivs(coeffs, x, max_k):
        res = []
        cur = list(coeffs)
        for _ in range(max_k + 1):
            res.append(sum(c * (x ** r) for r, c in enumerate(cur)))
            cur = [(r + 1) * c for r, c in enumerate(cur[1:])]
        return res

    dL0 = eval_derivs(poly_L, F(0), deg)
    dLhalf = eval_derivs(poly_L, F(1, 2), deg)
    dRhalf = eval_derivs(poly_R, F(1, 2), deg)
    dR0 = eval_derivs(poly_R, F(0), deg)
    assert dL0[0] == 0 and dL0[1] == 0 and dL0[2] == 0
    assert all(dR0[m] == 0 for m in range(0, n_len, 2))
    deltas = [dLhalf[k] - ((-1) ** k) * dRhalf[k] for k in range(n_len)]
    assert deltas[0] == 0 and deltas[1] == 0 and deltas[2] == 0 and deltas[3] == 0
    return dL0, deltas, (aR, bR, cR, dR)


def eval_bi_interval(i_val, dL0, deltas, pi0, pi1):
    """Exact Fraction interval [lo, hi] for B_i = (pi/2) * b_i (O(1/i^5)!)."""
    n_len = len(dL0)
    m_top = n_len // 2  # 2*m + 1 <= n_len - 1
    lo = hi = F(0)
    p_lo = [F(1)]
    p_hi = [F(1)]
    for _ in range(n_len):
        p_lo.append(p_lo[-1] * pi0)
        p_hi.append(p_hi[-1] * pi1)

    def add_term(coeff_rat, i_pow, pi_pow):
        nonlocal lo, hi
        if coeff_rat == 0:
            return
        num = coeff_rat / (i_val ** i_pow)
        if num > 0:
            lo += num / p_hi[pi_pow]
            hi += num / p_lo[pi_pow]
        else:
            lo += num / p_lo[pi_pow]
            hi += num / p_hi[pi_pow]

    for m in range(2, m_top):
        add_term(((-1) ** m) * dL0[2 * m], 2 * m + 1, 2 * m)
    if i_val % 2 == 0:
        cs = (-1) ** (i_val // 2)
        for m in range(2, m_top):
            add_term(((-1) ** (m + 1)) * cs * deltas[2 * m], 2 * m + 1, 2 * m)
    else:
        sn = (-1) ** ((i_val - 1) // 2)
        for m in range(2, m_top):
            add_term(((-1) ** m) * sn * deltas[2 * m + 1], 2 * m + 2, 2 * m + 1)
    return lo, hi


def far_C5_bound(dL0, deltas, i_min, pi0):
    m_top = len(dL0) // 2
    even_c = sum((abs(dL0[2 * m]) + abs(deltas[2 * m])) / ((i_min ** (2 * m - 4)) * (pi0 ** (2 * m))) for m in range(2, m_top))
    odd_c = (
        sum(abs(dL0[2 * m]) / ((i_min ** (2 * m - 4)) * (pi0 ** (2 * m))) for m in range(2, m_top))
        + sum(abs(deltas[2 * m + 1]) / ((i_min ** (2 * m - 3)) * (pi0 ** (2 * m + 1))) for m in range(2, m_top))
    )
    return max(even_c, odd_c)


# ---------------------------------------------------------------------------
# 4. FULL-Simplex Pure-Int Taylor-Model I_k^{full}(h) (BOTH Balanced & Giant!)
# ---------------------------------------------------------------------------
def compute_Ik_full_zero_float(h_frac, k_max=15, P=12):
    """Exact pure-integer Taylor-model enclosure of I_k^{full}(h) = (1/k!) int_{Delta_k} prod 1/(x_j+h) dx
    via (s + k h) J_k(s) = int_0^s J_{k-1}(v) dv with J_1(s) = 1/(s+h) on ALL of [0, 1]!
    Covers the ENTIRE simplex Delta_k (both balanced and giant regions, zero leakage!).
    """
    M_tot = 64
    r_frac = F(1, 2 * M_tot)
    S = S_ODE

    def tm_from_inv(c_frac, shift_frac):
        A = c_frac + shift_frac
        assert A > r_frac
        coeffs = []
        Apow = A
        rpow = F(1)
        for d in range(P + 1):
            term = rpow / Apow
            coeffs.append(term if d % 2 == 0 else -term)
            Apow *= A
            rpow *= r_frac
        int_c = []
        err = 0
        for q in coeffs:
            c0 = div_floor(q.numerator * S, q.denominator)
            int_c.append(c0)
            err += 1
        tail = (r_frac ** (P + 1)) / ((A ** (P + 1)) * (A - r_frac))
        err += div_ceil(tail.numerator * S, tail.denominator)
        return (int_c, err)

    def tm_eval_right(tm):
        c, e = tm
        s = sum(c)
        return (s - e, s + e)

    def tm_integral(tm):
        c, e = tm
        lo = hi = 0
        for d in range(0, P + 1, 2):
            qn = 2 * c[d] * r_frac.numerator
            qd = (d + 1) * r_frac.denominator
            lo += div_floor(qn, qd)
            hi += div_ceil(qn, qd)
        e_int = div_ceil(2 * e * r_frac.numerator, r_frac.denominator)
        return (lo - e_int, hi + e_int)

    def tm_antideriv(tm, base_lo, base_hi):
        c, e = tm
        out = [0] * (P + 1)
        err = 0
        const_lo = base_lo
        const_hi = base_hi
        for d in range(P):
            qn = c[d] * r_frac.numerator
            qd = (d + 1) * r_frac.denominator
            vl = div_floor(qn, qd)
            vh = div_ceil(qn, qd)
            mid = (vl + vh) // 2
            out[d + 1] = mid
            err += max(vh - mid, mid - vl)
            if (d + 1) % 2 == 1:
                const_lo += vl
                const_hi += vh
            else:
                const_lo -= vh
                const_hi -= vl
        err += div_ceil(2 * abs(c[P]) * r_frac.numerator, (P + 1) * r_frac.denominator)
        err += div_ceil(2 * e * r_frac.numerator, r_frac.denominator)
        c0_mid = (const_lo + const_hi) // 2
        out[0] = c0_mid
        err += max(const_hi - c0_mid, c0_mid - const_lo)
        return (out, err)

    def tm_mul(tm1, tm2):
        c1, e1 = tm1
        c2, e2 = tm2
        out = [0] * (P + 1)
        err = 0
        for i in range(P + 1):
            ci = c1[i]
            for j in range(P + 1):
                pij = ci * c2[j]
                if i + j <= P:
                    ql = div_floor(pij, S)
                    qh = div_ceil(pij, S)
                    out[i + j] += ql
                    if qh > ql:
                        err += 1
                else:
                    err += div_ceil(abs(pij), S)
        b1 = sum(abs(x) for x in c1)
        b2 = sum(abs(x) for x in c2)
        err += div_ceil(b1 * e2 + b2 * e1 + e1 * e2, S)
        return (out, err)

    J_cells = [tm_from_inv(F(2 * m + 1, 2 * M_tot), h_frac) for m in range(M_tot)]
    out_Ik = {}
    for k in range(2, k_max + 1):
        F_cells = []
        cum_lo = cum_hi = 0
        for m in range(M_tot):
            F_cells.append(tm_antideriv(J_cells[m], cum_lo, cum_hi))
            dl, dh = tm_integral(J_cells[m])
            cum_lo += dl
            cum_hi += dh
        J_cells = [tm_mul(F_cells[m], tm_from_inv(F(2 * m + 1, 2 * M_tot), k * h_frac)) for m in range(M_tot)]
        if k in (7, 9, 11, 13, 15):
            lo, hi = tm_eval_right(J_cells[-1])
            assert lo > 0 and lo <= hi
            out_Ik[k] = (F(lo, S), F(hi, S))
    return out_Ik


# ---------------------------------------------------------------------------
# 5. General Even+Odd-Mode Pure-Int Period-2 Poisson-Bromwich for T_k(h)
# ---------------------------------------------------------------------------
def build_phi_h_table(a_int, h_frac, r_max, pi_b):
    pi_lo = F(pi_b[0], S_TRIG)
    pi_hi = F(pi_b[1], S_TRIG)
    a_f = F(a_int)
    ratio = S_TRIG // L_PB
    out = []
    for r in range(r_max + 1):
        if r == 0:
            ln_iv = log_frac_iv(a_f, a_f, scale=S_TRIG)
            coef = h_frac * a_f - 1
            re_iv = iv_scale_rat(ln_iv, coef.numerator, coef.denominator)
            im_iv = (0, 0)
        else:
            y_lo = pi_lo * r
            y_hi = pi_hi * r
            r2_lo = a_f * a_f + y_lo * y_lo
            r2_hi = a_f * a_f + y_hi * y_hi
            lnr2 = log_frac_iv(r2_lo, r2_hi, scale=S_TRIG)
            lnr = (div_floor(lnr2[0], 2), div_ceil(lnr2[1], 2))
            th = atan_pos_frac_iv(y_lo / a_f, y_hi / a_f, pi_b, scale=S_TRIG)
            c_re = h_frac * a_f - 1
            A_re = (div_floor(c_re.numerator * S_TRIG, c_re.denominator),
                    div_ceil(c_re.numerator * S_TRIG, c_re.denominator))
            A_im = (div_floor((h_frac * y_lo).numerator * S_TRIG, (h_frac * y_lo).denominator),
                    div_ceil((h_frac * y_hi).numerator * S_TRIG, (h_frac * y_hi).denominator))
            re_iv = iv_sub(iv_mul(A_re, lnr, S_TRIG), iv_mul(A_im, th, S_TRIG))
            im_iv = iv_add(iv_mul(A_re, th, S_TRIG), iv_mul(A_im, lnr, S_TRIG))
        re_lo = div_floor(re_iv[0], ratio)
        re_hi = div_ceil(re_iv[1], ratio)
        im_lo = div_floor(im_iv[0], ratio)
        im_hi = div_ceil(im_iv[1], ratio)
        re_m = (re_lo + re_hi) // 2
        im_m = (im_lo + im_hi) // 2
        er = max(re_hi - re_m, re_m - re_lo)
        ei = max(im_hi - im_m, im_m - im_lo)
        out.append((re_m, im_m, er + ei))
    return out


def _pb_worker_general(args):
    """Exact pure-integer Period-2 Poisson-Bromwich worker supporting ALL even & odd modes m=1..M_cut
    with exact phase e^{-i pi (m_i - m_j)/2} in {+1, -1, +i, -i} and k in k_list!
    """
    n_list, ms, c_int_lo, c_int_hi, phi_re, phi_im, phi_err, k_list = args
    L = L_PB
    n_modes = len(ms)
    need_hi = any(k >= 9 for k in k_list)
    need_15 = (15 in k_list)

    w_lo = [[0] * n_modes for _ in range(n_modes)]
    w_hi = [[0] * n_modes for _ in range(n_modes)]
    ph_mod = [[0] * n_modes for _ in range(n_modes)]
    for i in range(n_modes):
        a_l, a_h = c_int_lo[i], c_int_hi[i]
        mi = ms[i]
        for j in range(n_modes):
            b_l, b_h = c_int_lo[j], c_int_hi[j]
            ps = (a_l * b_l, a_l * b_h, a_h * b_l, a_h * b_h)
            w_lo[i][j] = div_floor(min(ps), L)
            w_hi[i][j] = div_ceil(max(ps), L)
            ph_mod[i][j] = (mi - ms[j]) & 3

    acc_hi = {k: 0 for k in k_list}
    acc_err = {k: 0 for k in k_list}

    for n in n_list:
        wt = 1 if n == 0 else (2 if n % 2 == 0 else -2)
        awt = abs(wt)
        p0_r, p0_i, p0_e = phi_re[n], phi_im[n], phi_err[n]
        pu_r = [0] * n_modes; pu_i = [0] * n_modes; pu_e = [0] * n_modes
        pv_r = [0] * n_modes; pv_i = [0] * n_modes; pv_e = [0] * n_modes
        for i in range(n_modes):
            m = ms[i]
            idx_u = n - m
            if idx_u >= 0:
                pu_r[i], pu_i[i], pu_e[i] = phi_re[idx_u], phi_im[idx_u], phi_err[idx_u]
            else:
                pu_r[i], pu_i[i], pu_e[i] = phi_re[-idx_u], -phi_im[-idx_u], phi_err[-idx_u]
            idx_v = n + m
            pv_r[i], pv_i[i], pv_e[i] = phi_re[idx_v], phi_im[idx_v], phi_err[idx_v]

        loc_s = {k: 0 for k in k_list}
        loc_e = {k: 0 for k in k_list}
        for i in range(n_modes):
            mi = ms[i]
            base_r = p0_r - pu_r[i]
            base_i = p0_i - pu_i[i]
            base_e = p0_e + pu_e[i]
            wl_i = w_lo[i]
            wh_i = w_hi[i]
            ph_i = ph_mod[i]
            for j in range(n_modes):
                d_idx = n - mi + ms[j]
                if d_idx >= 0:
                    pr, pi_, pe = phi_re[d_idx], phi_im[d_idx], phi_err[d_idx]
                else:
                    pr, pi_, pe = phi_re[-d_idx], -phi_im[-d_idx], phi_err[-d_idx]
                x = base_r - pv_r[j] + pr
                y = base_i - pv_i[j] + pi_
                e1 = base_e + pv_e[j] + pe
                R = isqrt_ceil(x * x + y * y)
                x2 = (x * x - y * y) // L
                y2 = (2 * x * y) // L
                x4 = (x2 * x2 - y2 * y2) // L
                y4 = (2 * x2 * y2) // L
                x6 = (x4 * x2 - y4 * y2) // L
                y6 = (x4 * y2 + y4 * x2) // L
                x7 = (x6 * x - y6 * y) // L
                y7 = (x6 * y + y6 * x) // L

                R_hi = R + e1
                r2 = div_ceil(R_hi * R_hi, L)
                er2 = div_ceil(2 * R * e1 + e1 * e1, L) + 3
                r4 = div_ceil(r2 * r2, L)
                er4 = div_ceil(2 * r2 * er2 + er2 * er2, L) + 3
                r6 = div_ceil(r4 * r2, L)
                er6 = div_ceil(r4 * er2 + r2 * er4 + er4 * er2, L) + 3
                r7 = div_ceil(r6 * R_hi, L)
                er7 = div_ceil(r6 * e1 + R_hi * er6 + er6 * e1, L) + 3

                wl = wl_i[j]
                wh = wh_i[j]
                w_abs = max(abs(wl), abs(wh))
                wm = (wl + wh) >> 1
                dw = wh - wm if (wh - wm) >= (wm - wl) else (wm - wl)
                pm = ph_i[j]

                if 7 in loc_s:
                    re7 = x7 if pm == 0 else (y7 if pm == 1 else (-x7 if pm == 2 else -y7))
                    loc_s[7] += wt * ((wm * re7) // L)
                    loc_e[7] += awt * (div_ceil(w_abs * er7 + dw * (abs(re7) + er7), L) + 2)

                if need_hi:
                    x9 = (x7 * x2 - y7 * y2) // L
                    y9 = (x7 * y2 + y7 * x2) // L
                    x11 = (x9 * x2 - y9 * y2) // L
                    y11 = (x9 * y2 + y9 * x2) // L
                    x13 = (x11 * x2 - y11 * y2) // L
                    y13 = (x11 * y2 + y11 * x2) // L
                    r9 = div_ceil(r7 * r2, L)
                    er9 = div_ceil(r7 * er2 + r2 * er7 + er7 * er2, L) + 3
                    r11 = div_ceil(r9 * r2, L)
                    er11 = div_ceil(r9 * er2 + r2 * er9 + er9 * er2, L) + 3
                    r13 = div_ceil(r11 * r2, L)
                    er13 = div_ceil(r11 * er2 + r2 * er11 + er11 * er2, L) + 3

                    re9 = x9 if pm == 0 else (y9 if pm == 1 else (-x9 if pm == 2 else -y9))
                    loc_s[9] += wt * ((wm * re9) // L)
                    loc_e[9] += awt * (div_ceil(w_abs * er9 + dw * (abs(re9) + er9), L) + 2)

                    re11 = x11 if pm == 0 else (y11 if pm == 1 else (-x11 if pm == 2 else -y11))
                    loc_s[11] += wt * ((wm * re11) // L)
                    loc_e[11] += awt * (div_ceil(w_abs * er11 + dw * (abs(re11) + er11), L) + 2)

                    re13 = x13 if pm == 0 else (y13 if pm == 1 else (-x13 if pm == 2 else -y13))
                    loc_s[13] += wt * ((wm * re13) // L)
                    loc_e[13] += awt * (div_ceil(w_abs * er13 + dw * (abs(re13) + er13), L) + 2)

                    if need_15:
                        x15 = (x13 * x2 - y13 * y2) // L
                        y15 = (x13 * y2 + y13 * x2) // L
                        er15 = div_ceil(r13 * er2 + r2 * er13 + er13 * er2, L) + 3
                        re15 = x15 if pm == 0 else (y15 if pm == 1 else (-x15 if pm == 2 else -y15))
                        loc_s[15] += wt * ((wm * re15) // L)
                        loc_e[15] += awt * (div_ceil(w_abs * er15 + dw * (abs(re15) + er15), L) + 2)

        for k in k_list:
            acc_hi[k] += loc_s[k]
            acc_err[k] += loc_e[k]
    return acc_hi, acc_err


def compute_Tk_pb_general(h_frac, a_int, dL0, deltas, M_cut, N_pb, pi_b, phi_tbl, k_list):
    ms = list(range(1, M_cut + 1))
    pi_lo = F(pi_b[0], S_TRIG)
    pi_hi = F(pi_b[1], S_TRIG)
    c_int_lo = []
    c_int_hi = []
    c_abs_hi = []
    for m in ms:
        # eval_bi_interval returns B_m = (pi/2) b_m; we need c_m = b_m / 2 = B_m / pi!
        blo, bhi = eval_bi_interval(m, dL0, deltas, pi_lo, pi_hi)
        # Interval divide [blo, bhi] / [pi_lo, pi_hi]:
        qs = (blo / pi_lo, blo / pi_hi, bhi / pi_lo, bhi / pi_hi)
        clo, chi = min(qs), max(qs)
        c_abs_hi.append(max(abs(clo), abs(chi)))
        c_int_lo.append(div_floor(clo.numerator * L_PB, clo.denominator))
        c_int_hi.append(div_ceil(chi.numerator * L_PB, chi.denominator))

    phi_re = [p[0] for p in phi_tbl]
    phi_im = [p[1] for p in phi_tbl]
    phi_err = [p[2] for p in phi_tbl]

    n_even = [n for n in range(0, N_pb + 1) if n % 2 == 0]
    n_odd = [n for n in range(0, N_pb + 1) if n % 2 == 1]

    with concurrent.futures.ProcessPoolExecutor(max_workers=2) as ex:
        f1 = ex.submit(_pb_worker_general, (n_even, ms, c_int_lo, c_int_hi, phi_re, phi_im, phi_err, k_list))
        f2 = ex.submit(_pb_worker_general, (n_odd, ms, c_int_lo, c_int_hi, phi_re, phi_im, phi_err, k_list))
        r1 = f1.result()
        r2 = f2.result()

    exp_a_iv = exp_int_iv(a_int, scale=S_TRIG)
    exp_a_hi = F(exp_a_iv[1], S_TRIG)

    out_T = {}
    out_tail = {}
    for k in k_list:
        s_tot = r1[0][k] + r2[0][k]
        e_tot = r1[1][k] + r2[1][k]
        T_main = (exp_a_hi / (2 * math.factorial(k))) * F(s_tot + e_tot, L_PB)
        S_l = sum(c_abs_hi[i] * (ms[i] ** k) for i in range(len(ms)))
        S_m_tail = F(0)
        for i, m in enumerate(ms):
            d0 = N_pb + 1 - m
            assert d0 > 0
            num_fac = h_frac * pi_hi + F(1, d0)
            zeta_tail = F(1, d0 ** k) + F(1, (k - 1) * (d0 ** (k - 1)))
            S_m_tail += c_abs_hi[i] * (m ** k) * (num_fac ** k) * zeta_tail
        T_tail = (exp_a_hi / math.factorial(k)) * S_l * S_m_tail
        out_T[k] = T_main + T_tail
        out_tail[k] = T_tail
    return out_T, out_tail


# ---------------------------------------------------------------------------
# 6. Exact Volterra B_cmp (i = M_cut+1..600 + k >= 17) & Far Tail B_far (i > 600)
# ---------------------------------------------------------------------------
def compute_B_cmp(dL0, deltas, pi0, pi1, N_L2=50, U=300, M=24, K=55):
    S = 10 ** 25

    def upper(x):
        return ceil_frac(x * S)

    def sinhi(x):
        return sum(((-1) ** j) * (x ** (2 * j + 1)) / math.factorial(2 * j + 1) for j in range(11))

    z = [F(2) if 2 * i == M else 2 * sinhi(pi1 * F(min(i, M - i), M)) for i in range(M)]
    c = 1 / (1 - (pi1 ** 2) / (6 * (M ** 2)))
    left = [upper(c * c * (2 * z[i] + z[i - 1]) / (6 * M)) for i in range(M)]
    right = [upper(c * c * (2 * z[i - 1] + z[i]) / (6 * M)) for i in range(M)]
    Z = [upper(u) for u in z]

    weights_half = []
    weights_raw = []
    for n in range(1, 2 * U + 1):
        blo, bhi = eval_bi_interval(n, dL0, deltas, pi0, pi1)
        w_n = max(abs(blo), abs(bhi)) / pi0
        weights_raw.append(upper(w_n))
        weights_half.append(upper(w_n * F(n, 2)))

    N_grid = M * U
    v = [0] + [-((-Z[i % M] * M) // i) for i in range(1, N_grid + 1)]
    prices = {}
    for k in range(2, K + 1):
        p0_k = upper(((2 * pi1) ** (k - 1)) / ((M ** (k - 2)) * math.factorial(k - 1) * math.factorial(k - 2)))
        vl = [p0_k] + [0] * (M - 1)
        vr = [p0_k] + [0] * (M - 1)
        w = [0]
        for i in range(1, N_grid + 1):
            val = 0
            r = i % M
            for j in range(M):
                val += left[r - j] * vl[j] + right[r - j] * vr[j]
            w.append(-((-M * val) // (i * S)))
            if i < N_grid:
                add = max(0, -((v[i] - v[i + 1]) // (4 * i)))
                vl[r] += v[i] + add
                vr[r] += v[i + 1] + add
        v = w
        if k >= 7 and k % 2 == 1:
            samples = [v[i] for i in range(M // 2, N_grid + 1, M // 2)]
            j_start = N_L2 if k <= 15 else 0
            prices[k] = F(sum(wt * sv for wt, sv in zip(weights_half[j_start:], samples[j_start:])), S * S)

    assert sum((F(571, 100) ** i) / math.factorial(i) for i in range(30)) > U
    assert 2 * pi1 + (4 / pi0) * F(671, 100) < 15
    omitted = (2 * F(15 ** K, math.factorial(K)) / (1 - F(15, K + 1))) * F(sum(weights_raw), S)
    return prices, omitted


def compute_B_far(dL0, deltas, pi0, pi1, U=300):
    def log_up(x):
        k = 0
        y = x
        while y >= 2:
            y /= 2
            k += 1
        while y < 1:
            y *= 2
            k -= 1

        def atanh_up(z, n_terms=20):
            s = sum((z ** (2 * j + 1)) / (2 * j + 1) for j in range(n_terms))
            rem = (z ** (2 * n_terms + 1)) / ((2 * n_terms + 1) * (1 - z * z))
            return s + rem

        l2 = 2 * atanh_up(F(1, 3), 20)
        z = (y - 1) / (y + 1)
        return k * l2 + 2 * atanh_up(z, 20)

    c_sum = sum(log_up(F(n + 1, n)) / (2 * n + 1) for n in range(1, 65)) + F(1, 128)
    const_up = (4 / pi0) * (log_up(2 * pi1) + c_sum + F(1, 3600 * 8 * 9))
    assert F(4) / pi0 < F(1274, 1000)
    exp_const_up = sum((const_up ** j) / math.factorial(j) for j in range(25)) + 2 * (const_up ** 25) / math.factorial(25)
    assert exp_const_up < F(192, 10)

    C_5 = far_C5_bound(dL0, deltas, 2 * U + 1, pi0)
    K_far = C_5 / (32 * (U ** 2))
    s = F(5, 4 * U)
    r_s = F(1, 50)
    assert s == F(1, 240)
    assert (240 ** 363) > (50 ** 500)
    sq2_lo = F(141421356, 10 ** 8)
    assert sq2_lo * sq2_lo < 2
    B_far = (K_far / sq2_lo) * ((F(1) + F(1, 4 * U)) ** 3) * F(96, 10) * r_s * (F(500, 363) + F(36, 25))
    return B_far, C_5



# ---------------------------------------------------------------------------
# 6B. Exact 0D Quartic Global-SOS + Liouville (1839) on Giant Cell 6 (x_1 > 1/2)
#     + Exact 4D Edge-Midpoint Bisection & Pure-Int Downward Shaving on Cells 0..5
# ---------------------------------------------------------------------------
PHI_SOS_P15 = {
    "coeffs": [F(11, 250), F(14, 25), F(41, 25), F(-23, 10), F(107, 100)],
    "sos_pos": (F(107, 100), F(-115, 107), F(-4, 25), F(199667, 267500), F(25680, 199667), F(26587173, 6239593750)),
    "sos_sub": (F(107, 100), F(-115, 107), F(9, 50), F(2517, 133750), F(-6955, 10068), F(442447, 1258500000)),
}

PHI_SOS_P13 = {
    "coeffs": [F(41, 1000), F(14, 25), F(46, 25), F(-61, 20), F(173, 100)],
    "sos_pos": (F(173, 100), F(-305, 346), F(-23, 200), F(772971, 865000), F(241335, 2061256), F(12101830287, 2061256000000)),
    "sos_sub": (F(173, 100), F(-305, 346), F(27, 200), F(12373, 432500), F(-97745, 197968), F(494257311, 197968000000)),
}


def verify_quartic_global_sos(phi_spec, red_bad_sos=False):
    a = list(phi_spec["coeffs"])
    if red_bad_sos:
        a[0] = a[0] - F(1, 100)
    A1, p1, q1, c1, r1, d1 = phi_spec["sos_pos"]
    A2, p2, q2, c2, r2, d2 = phi_spec["sos_sub"]
    assert A1 > 0 and c1 > 0 and d1 > 0, "SOS pos weights must be strictly positive!"
    assert A2 > 0 and c2 > 0 and d2 > 0, "SOS sub weights must be strictly positive!"
    for t in (F(-2), F(-1), F(0), F(1), F(2), F(3)):
        phi_t = a[0] + a[1] * t + a[2] * (t ** 2) + a[3] * (t ** 3) + a[4] * (t ** 4)
        rhs1 = A1 * ((t * t + p1 * t + q1) ** 2) + c1 * ((t + r1) ** 2) + d1
        rhs2 = A2 * ((t * t + p2 * t + q2) ** 2) + c2 * ((t + r2) ** 2) + d2
        assert phi_t == rhs1, "RED: Quartic Global-SOS identity Phi(t) == sum squares failed!"
        assert phi_t - t == rhs2, "RED: Quartic Global-SOS identity Phi(t) - t == sum squares failed!"
    return a


def int_u_n_pos_series_iv(n, terms=110):
    """Exact zero-float interval [lo, hi] for int_0^{1/2} u^n / (1 - u) du = sum_{r>=0} 1/((n+1+r)*2^{n+1+r})."""
    lo = sum(F(1, (n + 1 + r) * (1 << (n + 1 + r))) for r in range(terms))
    hi = lo + F(1, (n + 1 + terms) * (1 << (n + terms)))
    return lo, hi


def certify_cell6_global_sos_liouville(c_int, E_den, phi_spec, red_bad_sos=False):
    """0D exact Liouville (1839) + Quartic Global-SOS bound on Giant Cell 6 (x_1 > 1/2) of Delta_5."""
    a_phi = verify_quartic_global_sos(phi_spec, red_bad_sos=red_bad_sos)
    deg = len(c_int) + 2
    a_u = [F(0)] * (deg + 1)
    for j, cj in enumerate(c_int):
        v = F(cj, E_den)
        a_u[j] += v
        a_u[j + 1] -= 3 * v
        a_u[j + 2] += 3 * v
        a_u[j + 3] -= v

    P1 = {}
    for m in range(4, deg + 1):
        if a_u[m] == 0:
            continue
        cm = (1 << m) * a_u[m] * math.factorial(m)
        d = m - 4
        for b0 in range(d + 1):
            f0 = math.factorial(b0 + 1)
            for b1 in range(d + 1 - b0):
                f1 = f0 * math.factorial(b1 + 1)
                for b2 in range(d + 1 - b0 - b1):
                    b3 = d - b0 - b1 - b2
                    P1[(b0, b1, b2, b3)] = cm / (f1 * math.factorial(b2 + 1) * math.factorial(b3 + 1))

    lcd1 = 1
    for v in P1.values():
        lcd1 = math.lcm(lcd1, v.denominator)
    P1_int = {k: int(v * lcd1) for k, v in P1.items()}

    orb1 = {}
    for k, v in P1_int.items():
        sk = tuple(sorted(k, reverse=True))
        if sk not in orb1:
            cnt = defaultdict(int)
            for x in sk:
                cnt[x] += 1
            mult = 24
            for cv in cnt.values():
                mult //= math.factorial(cv)
            orb1[sk] = (v, mult)

    items1 = list(P1_int.items())
    P2_wt = defaultdict(int)
    for a, (va, ma) in orb1.items():
        a0, a1, a2, a3 = a
        va_ma = va * ma
        for (b0, b1, b2, b3), vb in items1:
            s = [a0 + b0, a1 + b1, a2 + b2, a3 + b3]
            s.sort(reverse=True)
            P2_wt[(s[0], s[1], s[2], s[3])] += va_ma * vb

    P2_orb = {}
    for s, tot in P2_wt.items():
        cnt = defaultdict(int)
        for x in s:
            cnt[x] += 1
        mult = 24
        for cv in cnt.values():
            mult //= math.factorial(cv)
        assert tot % mult == 0
        P2_orb[s] = (tot // mult, mult)

    fa = [math.factorial(i) for i in range(60)]
    iu_cache = {n: int_u_n_pos_series_iv(n) for n in range(3, 55)}

    def eval_by_d(by_d, scale_den):
        lo = F(0)
        hi = F(0)
        for d, num in by_d.items():
            w = F(num, 24 * scale_den * fa[d + 3])
            il, ih = iu_cache[d + 3]
            if w >= 0:
                lo += w * il
                hi += w * ih
            else:
                lo += w * ih
                hi += w * il
        return lo, hi

    M = {}
    M[0] = eval_by_d({0: 1}, 1)
    by_d1 = defaultdict(int)
    for s, (v, mult) in orb1.items():
        by_d1[sum(s)] += v * mult * fa[s[0]] * fa[s[1]] * fa[s[2]] * fa[s[3]]
    M[1] = eval_by_d(by_d1, lcd1)
    by_d2 = defaultdict(int)
    for s, (v, mult) in P2_orb.items():
        by_d2[sum(s)] += v * mult * fa[s[0]] * fa[s[1]] * fa[s[2]] * fa[s[3]]
    M[2] = eval_by_d(by_d2, lcd1 ** 2)
    by_d3 = defaultdict(int)
    for a, (va, ma) in P2_orb.items():
        a0, a1, a2, a3 = a
        va_ma = va * ma
        da = a0 + a1 + a2 + a3
        for (b0, b1, b2, b3), vb in items1:
            by_d3[da + b0 + b1 + b2 + b3] += va_ma * vb * fa[a0 + b0] * fa[a1 + b1] * fa[a2 + b2] * fa[a3 + b3]
    M[3] = eval_by_d(by_d3, lcd1 ** 3)
    P2_full = []
    for s, (v, mult) in P2_orb.items():
        for p in set(permutations(s)):
            P2_full.append((p, v))
    by_d4 = defaultdict(int)
    for a, (va, ma) in P2_orb.items():
        a0, a1, a2, a3 = a
        va_ma = va * ma
        da = a0 + a1 + a2 + a3
        for (b0, b1, b2, b3), vb in P2_full:
            by_d4[da + b0 + b1 + b2 + b3] += va_ma * vb * fa[a0 + b0] * fa[a1 + b1] * fa[a2 + b2] * fa[a3 + b3]
    M[4] = eval_by_d(by_d4, lcd1 ** 4)

    S0 = 1000
    ub = F(0)
    for q in range(5):
        coef = a_phi[q] * F(S0, S0 ** q)
        mlo, mhi = M[q]
        ub += coef * mhi if coef >= 0 else coef * mlo
    assert ub > 0
    return ub, M


def _bisect_longest_5(V):
    L = math.lcm(*map(sum, V))
    X = [tuple(L * x // sum(row) for x in row) for row in V]
    best_d2 = -1
    best_ij = (0, 1)
    for i in range(5):
        for j in range(i + 1, 5):
            d2 = sum((X[i][d] - X[j][d]) ** 2 for d in range(5))
            if d2 > best_d2:
                best_d2 = d2
                best_ij = (i, j)
    i, j = best_ij
    m = tuple(X[i][d] + X[j][d] for d in range(5))
    g = math.gcd(*m)
    m = tuple(x // g for x in m)
    V1 = [m if k == i else X[k] for k in range(5)]
    V2 = [m if k == j else X[k] for k in range(5)]
    return V1, V2


def _split_cell_5(V, depth):
    res = [V]
    for _ in range(depth):
        nxt = []
        for s in res:
            a, b = _bisect_longest_5(s)
            nxt.append(a)
            nxt.append(b)
        res = nxt
    return res


def _bound_subcell_5(V, D_z, N_deg, S_scale=10 ** 9):
    d_max = len(D_z) - 1
    fa = [math.factorial(i) for i in range(N_deg + 1)]
    fact5 = math.prod(range(N_deg - 4, N_deg + 1))
    L, lin, den = _form_cell5(V)
    T_rat = [F(0)] * (d_max + 1)
    for r in range(1, d_max + 1):
        T_rat[r] = D_z[r] * (L ** (N_deg - r)) / math.comb(N_deg, r)
    lcd = 1
    for x in T_rat:
        lcd = math.lcm(lcd, x.denominator)
    T_int = [int(x * lcd) for x in T_rat]

    @lru_cache(None)
    def elem_all(key):
        vv = [1]
        for z, n in key:
            p = [math.comb(n, i) * (z ** i) for i in range(min(n, d_max) + 1)]
            u = [0] * min(d_max + 1, len(vv) + len(p) - 1)
            for i, t in enumerate(p):
                for j, r in enumerate(vv):
                    if i + j <= d_max:
                        u[i + j] += t * r
            vv = u
        return tuple((vv + [0] * (d_max + 1 - len(vv)))[:d_max + 1])

    groups = [
        (m, [(u, tuple(i for i, vv in enumerate(z) if vv == u)) for u in sorted(set(z)) if u])
        for z, m in lin.items()
    ]
    need = {}
    divisor = 2880 * lcd * (L ** (N_deg - 5))
    for a in idx_simplex(N_deg, 5):
        E_a = [0] * (d_max + 1)
        for m, grp in groups:
            key = tuple((z, sum(a[i] for i in g)) for z, g in grp)
            w = elem_all(key)
            for r in range(1, d_max + 1):
                E_a[r] += m * w[r]
        val = sum(E_a[r] * T_int[r] for r in range(1, d_max + 1))
        if val > 0:
            need[a] = ceil_div(val * fact5 * S_scale, divisor)
    elem_all.cache_clear()
    if not need:
        return F(0)

    covers = {a: [] for a in need}
    basis = idx_simplex(N_deg - 5, 5)
    for k, b in enumerate(basis):
        bf = math.prod(fa[i] for i in b)
        for g, coef in den.items():
            a = tuple(i + j for i, j in zip(b, g))
            if a in need:
                covers[a].append((k, coef * math.prod(fa[i] for i in a) // bf))
    constraints = [(vv, sum(t for _, t in vv), need[a]) for a, vv in covers.items()]
    assert all(h > 0 for vv, h, r in constraints)
    out = [0] * len(basis)
    for _ in range(12):
        inc = [-t for t in out]
        for vv, h, r in constraints:
            extra = -((sum(t * out[k] for k, t in vv) - r) // h)
            for k, t in vv:
                if extra > inc[k]:
                    inc[k] = extra
        out = [t + e for t, e in zip(out, inc)]
    slacks = [sum(t * out[k] for k, t in vv) - r for vv, h, r in constraints]
    rev = [[] for _ in range(len(basis))]
    for cid, (vv, h, r) in enumerate(constraints):
        for k, t in vv:
            rev[k].append((cid, t))
    for _ in range(4):
        ch = 0
        for k in range(len(basis)):
            if out[k] == 0:
                continue
            adj = rev[k]
            if not adj:
                out[k] = 0
                continue
            dm = out[k]
            for cid, t in adj:
                d = slacks[cid] // t
                if d < dm:
                    dm = d
                    if dm == 0:
                        break
            if dm > 0:
                out[k] -= dm
                for cid, t in adj:
                    slacks[cid] -= dm * t
                ch += dm
        if ch == 0:
            break
    assert min(out) >= 0 and all(sum(t * out[k] for k, t in vv) >= r for vv, h, r in constraints)
    return F(sum(out), len(basis) * S_scale)


def certify_C5_hybrid(c_int, E_den, D_z, phi_spec, red_bad_sos=False):
    verify_cells_5()
    c6_ub, _ = certify_cell6_global_sos_liouville(c_int, E_den, phi_spec, red_bad_sos=red_bad_sos)
    depths = [0, 0, 0, 3, 3, 0]
    N_degs = [18, 18, 22, 20, 20, 22]
    bal_tot = F(0)
    per_cell = {}
    for ci in range(6):
        subs = _split_cell_5(CELLS_5[ci], depths[ci])
        sub_sum = F(0)
        for sV in subs:
            sub_sum += _bound_subcell_5(sV, D_z, N_degs[ci])
        contrib = F(WEIGHTS_5[ci], 96) * (sub_sum / len(subs))
        per_cell[str(ci)] = contrib
        bal_tot += contrib
    per_cell["6_global_sos"] = c6_ub
    return bal_tot + c6_ub, bal_tot, c6_ub, per_cell

def certify_arm(name, c_int, phi_spec, Ik_h7, Ik_hhi, phi_h7, phi_hhi, pi_b, pi0, pi1, M_cut, N_pb, a_int, red_mode):
    c_use = list(c_int)
    if red_mode == "bad_E_odd":
        c_use[1] += 1
    assert 3 * c_use[0] - c_use[1] == E_DEN, "E_odd = 3 c_0 - c_1 must equal 100!"
    if red_mode == "bad_positivity":
        c_use[-2] = -c_use[-2]
    assert all(x > 0 for x in c_use), "All c_j must be strictly positive (termwise P >= 0)!"

    deg = len(c_use) + 2
    a_u = [F(0)] * (deg + 1)
    D_z = [F(0)] * (deg + 1)
    for j, cj in enumerate(c_use):
        v = F(cj, E_DEN)
        a_u[j] += v
        a_u[j + 1] -= 3 * v
        a_u[j + 2] += 3 * v
        a_u[j + 3] -= v
        for r in range(j + 1):
            D_z[3 + r] += v * math.comb(j, r) * ((-1) ** r)
    assert a_u[1] == F(-1) and D_z[0] == 0 and D_z[1] == 0 and D_z[2] == 0

    (s3_lo, s3_hi), (s5_lo, s5_hi) = compute_S3_S5(a_u, pi0, pi1)
    s7_hi = F(1) - a_u[0] - s3_lo - s5_lo
    c3_bal, c3_gia, c3_ub = certify_C3_bernstein(D_z, N_tri=128)
    c5_ub, c5_bal, c5_c6_sos, c5_cells = certify_C5_hybrid(c_use, E_DEN, D_z, phi_spec, red_bad_sos=(red_mode == "bad_cell6_sos"))
    print(f"  [{name}] S7+ <= {to_dec_str(s7_hi, 8)} | C3+(128) <= {to_dec_str(c3_ub, 8)} | C5+(hybrid) <= {to_dec_str(c5_ub, 8)} [bal={to_dec_str(c5_bal, 6)}, cell6_SOS={to_dec_str(c5_c6_sos, 6)}]", flush=True)

    dL0, deltas, pr_abcd = build_exact_ibp_coeffs(c_use, E_DEN)

    # Full-simplex w_h(1/5) for k = 7 and w_h(1/15) for k = 9, 11, 13, 15
    T7, T7_tail = compute_Tk_pb_general(F(1, 5), a_int, dL0, deltas, M_cut, N_pb, pi_b, phi_h7, [7])
    Thi, Thi_tail = compute_Tk_pb_general(F(1, 15), a_int, dL0, deltas, M_cut, N_pb, pi_b, phi_hhi, [9, 11, 13, 15])

    u8 = 10 ** 8
    B_wh_by_k = {}
    for k in (7, 9, 11, 13, 15):
        ik_hi = Ik_h7[7][1] if k == 7 else Ik_hhi[k][1]
        tk_hi = T7[7] if k == 7 else Thi[k]
        prod_q = ik_hi * tk_hi
        b_num = isqrt_ceil(div_ceil(prod_q.numerator * (u8 * u8), prod_q.denominator))
        bk = F(b_num, u8)
        assert bk * bk >= prod_q
        B_wh_by_k[k] = bk
    B_wh_tot = sum(B_wh_by_k.values())
    print(f"  [{name}] FULL w_h B(7..15) <= {to_dec_str(B_wh_tot, 8)} | per-k = " + ", ".join(f"{k}:{to_dec_str(v, 6)}" for k, v in B_wh_by_k.items()), flush=True)

    prices_cmp, omitted = compute_B_cmp(dL0, deltas, pi0, pi1, N_L2=M_cut, U=300, M=24, K=55)
    B_cmp = sum(prices_cmp.values()) + omitted
    B_far, C_5 = compute_B_far(dL0, deltas, pi0, pi1, U=300)
    print(f"  [{name}] B_cmp({M_cut+1}..600+k>=17) <= {to_dec_str(B_cmp, 8)} | B_far(>600) <= {to_dec_str(B_far, 8)}", flush=True)

    c3_hi_8 = F(ceil_frac(c3_ub * u8), u8)
    c5_hi_8 = F(ceil_frac(c5_ub * u8), u8)
    bwh_hi_8 = F(ceil_frac(B_wh_tot * u8), u8)
    bcmp_hi_8 = F(ceil_frac(B_cmp * u8), u8)
    bfar_hi_8 = F(ceil_frac(B_far * u8), u8)
    s7_hi_8 = F(ceil_frac(s7_hi * u8), u8)
    B_tot_8 = bwh_hi_8 + bcmp_hi_8 + bfar_hi_8
    C_odd_8 = c3_hi_8 + c5_hi_8 + (B_tot_8 + s7_hi_8) / 2
    M_crit_8 = F(1) / C_odd_8
    P2_8 = (F(1) - 2 * C_odd_8) / a_u[0]

    print(
        f"  ===> [{name}] C_odd^+ <= {to_dec_str(C_odd_8, 8)} ({C_odd_8}) | M_crit >= {to_dec_str(M_crit_8, 7)} ({M_crit_8}) | P(M=2) >= {to_dec_str(P2_8, 7)} ({P2_8})",
        flush=True,
    )
    return {
        "c_int": c_use,
        "E_den": E_DEN,
        "g0": rat(a_u[0]),
        "E_odd": rat(F(1)),
        "C5_method": "0D_quartic_global_sos_cell6_plus_bisect_cells_0_to_5",
        "C5_cell6_sos_hi": rat(F(ceil_div(c5_c6_sos.numerator * u8, c5_c6_sos.denominator), u8)),
        "C5_bal_hi": rat(F(ceil_div(c5_bal.numerator * u8, c5_bal.denominator), u8)),
        "free_half_ext_coeffs_a_b_c_d": [rat(x) for x in pr_abcd],
        "components_hi_1e8": {
            "S3_lo": rat(F(int(s3_lo * u8), u8)),
            "S5_lo": rat(F(int(s5_lo * u8) - 1, u8)),
            "S7_hi": rat(s7_hi_8),
            "C3_hi": rat(c3_hi_8),
            "C5_hi": rat(c5_hi_8),
            "B_wh_hi": rat(bwh_hi_8),
            "B_wh_by_k": {str(k): rat(v) for k, v in B_wh_by_k.items()},
            "B_cmp_hi": rat(bcmp_hi_8),
            "B_far_hi": rat(bfar_hi_8),
            "B_tot_hi": rat(B_tot_8),
            "C_odd_hi": rat(C_odd_8),
            "M_crit_lo": rat(M_crit_8),
            "prime_floor_at_2_lo": rat(P2_8),
        },
    }, M_crit_8, P2_8


def main():
    t0 = time.time()
    red_mode = None
    if "--red" in sys.argv:
        idx = sys.argv.index("--red")
        red_mode = sys.argv[idx + 1] if idx + 1 < len(sys.argv) else "bad_E_odd"
    write_json = "--write" in sys.argv

    pi_b = pi_iv(scale=S_TRIG)
    pi0 = F(pi_b[0], S_TRIG)
    pi1 = F(pi_b[1], S_TRIG)
    assert F(3141592653, 10 ** 9) < pi0 < pi1 < F(3141592654, 10 ** 9)

    M_cut = 100
    N_pb = 240
    a_int = 2

    if red_mode == "bad_cell6_sos":
        verify_quartic_global_sos(PHI_SOS_P15, red_bad_sos=True)

    print("[Stage 1] Full-simplex Taylor-model I_k^{full}(1/5) & I_k^{full}(1/15) (zero giant leakage!)...", flush=True)
    Ik_h7 = compute_Ik_full_zero_float(F(1, 5), k_max=15, P=12)
    Ik_hhi = compute_Ik_full_zero_float(F(1, 15), k_max=15, P=12)
    if red_mode == "bad_wh_ik":
        assert Ik_h7[7][1] < F(64, 100000), "RED: I_7^{full}(1/5) strictly exceeds balanced I_7^{bal}(1/5) ~ 6.35e-4!"

    print("[Stage 2] Exact phi_h tables (r_max=360, a=2)...", flush=True)
    r_max = N_pb + M_cut + 20
    phi_h7 = build_phi_h_table(a_int, F(1, 5), r_max, pi_b)
    phi_hhi = build_phi_h_table(a_int, F(1, 15), r_max, pi_b)

    print("[Arm 2] ALL-POSITIVE Deg-15 C^2 Mellin P_15^{**} (Hybrid 0D Cell-6 SOS + Full-Simplex w_h)...", flush=True)
    arm2_res, m2, p2 = certify_arm("P_15^{**}", ARM2_C, PHI_SOS_P15, Ik_h7, Ik_hhi, phi_h7, phi_hhi, pi_b, pi0, pi1, M_cut, N_pb, a_int, red_mode=red_mode)
    if red_mode == "overshoot_M":
        assert m2 > F(275, 100), "RED: Arm 2 certified M_crit cannot reach 2.75!"
    assert m2 > F(261, 100), f"Arm 2 M_crit {to_dec_str(m2, 6)} did not clear 2.61!"

    print("[Arm 1] Published R31 ALL-POSITIVE Deg-13 C^2 Mellin P_13^* (UNCHANGED! Hybrid 0D Cell-6 SOS + Full-Simplex w_h)...", flush=True)
    arm1_res, m1, p1 = certify_arm("P_13^*", ARM1_C, PHI_SOS_P13, Ik_h7, Ik_hhi, phi_h7, phi_hhi, pi_b, pi0, pi1, M_cut, N_pb, a_int, red_mode=None)
    assert m1 > F(258, 100), f"Arm 1 M_crit {to_dec_str(m1, 6)} did not clear 2.58!"

    cert = {
        "certificate_id": "r32_hybrid_sos_wh_mellin_262_cert",
        "scope": (
            "100% zero-float pure-int/Fraction full-continuum (t = inf, PURE single-row even-Omega sector, "
            "ZERO Fourier cosines, ZERO S_{2m}, ZERO E_a^-, ZERO Type II, ZERO rough cutoff, ZERO giant leakage) "
            "hybrid certificate fusing 0D Quartic Global-SOS + Liouville (1839) on Giant Cell 6 of Delta_5, "
            "4D edge-midpoint bisection + pure-int shaved Bernstein on balanced Cells 0..5, exact 2D Bernstein on Delta_3 (N=128), "
            "and full-simplex resolvent-weighted w_h(1/5, 1/15) Period-2 Poisson-Bromwich on k >= 7. "
            "Conditional on the single prime-free even-Omega projection inequality E[R_g^{even}] <= E_ref[R_g^{even}] (open at fixed shift +2)."
        ),
        "params": {
            "h_7": rat(F(1, 5)),
            "h_hi": rat(F(1, 15)),
            "M_cut": M_cut,
            "N_pb": N_pb,
            "a_int": a_int,
            "N_tri": 128,
            "C5_bal_depths": [0, 0, 0, 3, 3, 0],
            "C5_bal_N_degs": [18, 18, 22, 20, 20, 22],
            "C5_cell6": "0D_quartic_global_sos_plus_liouville_1839",
            "U_cmp": 300,
        },
        "arm1_P13_star": arm1_res,
        "arm2_P15_star2": arm2_res,
        "red_controls": ["bad_E_odd", "bad_positivity", "bad_cell6_sos", "bad_wh_ik", "overshoot_M"],
    }

    if write_json:
        out_path = "/home/brand/Repos/math/conference/shared/tables/r32_hybrid_sos_wh_mellin_262_cert.json"
        with open(out_path, "w", encoding="ascii") as fp:
            json.dump(cert, fp, indent=2)
        print(f"Wrote {out_path}", flush=True)

    print(f"ALL ZERO-FLOAT HYBRID 0D-SOS + FULL-SIMPLEX w_h GATES PASSED in {int(time.time() - t0)}s!", flush=True)


if __name__ == "__main__":
    main()
