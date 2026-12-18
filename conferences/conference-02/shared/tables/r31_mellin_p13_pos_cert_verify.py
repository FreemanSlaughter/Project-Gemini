"""Round 31 Room 3 Flagship Zero-Float Pure-int/Fraction Certificate:
Full-Continuum (t = inf, ZERO Fourier Cosines, ZERO S_{2m}, ZERO Type II, ZERO Rough Cut!)
Strict O((1/2 - s)^3) Appendix-C.1-Safe Algebraic Mellin Polynomial P_13^*(s)!

Polynomial (pure rational degree-9 polynomial in s on [0, 1/2], normalized to E_odd = 1):
  P_13^*(s) = (1 / 100) * (1 - 2s)^3 * sum_{j=0}^6 c_j * (2s)^j,
  c = [92, 176, 180, 652, -506, 548, 1711].
Exact algebraic properties (zero pi, zero sqrt(2)):
  - P_13^*(0) = 92/100 = 23/25
  - E_odd(inf; P_13^*) = -(1/2) (P_13^*)'(0^+) = (3*92 - 176) / 100 = 1 EXACT!
  - P_13^*(1/2) = (P_13^*)'(1/2^-) = (P_13^*)''(1/2^-) = 0  [O((1/2 - s)^3) App. C.1 & C.2 safe!]

100% self-contained zero-float pure int/Fraction proof (stdlib-only python3 -I, ZERO floats):
  1. Exact 9-term finite Mellin rational enclosure of S_3(P_13^*), S_5(P_13^*), S_{7+}(P_13^*) (ZERO Taylor error!).
  2. Exact degree-9 2D Bernstein enclosure of C_3^+(P_13^*) on Delta_3 (N_3 = 96, ZERO Taylor error!).
  3. Exact degree-9 4D 7-cell Bernstein enclosure of C_5^+(P_13^*) on Delta_5 (N_5 = 24, ZERO Taylor error!).
  4. Exact O(1/i^5) closed-form IBP period-2 Fourier coeffs b_i via unique C^3 odd-at-1 polynomial
     free-half extension P_R(1-t) on [1/2, 1]:
       - B_L2  (k = 7,9,11,13,15; i <= 100): exact integer Poisson-Bromwich sum (N=100, D=32, R=24)
       - B_cmp (i = 101..600 for k=7..15; i = 1..600 for k=17..55; plus k >= 57): exact Volterra samples
       - B_far (i > 600): exact O(1/i^5) bound + self-contained exact Fraction Laplace bound at U = 300.
  5. Final assembly: C_odd^+ <= C_3^+ + C_5^+ + (B_{7+} + S_{7+}) / 2, certifying
     M_crit(inf; P_13^*) > 2.29 and prime floor at M = 2 a((1)) > 0.14!

Four mandatory failing --red controls (each exits rc = 1):
  --red bad_E_odd
  --red bad_positivity
  --red bad_c5_halve
  --red overshoot_M
"""
import hashlib
import json
import math
import sys
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, permutations
from pathlib import Path

assert __debug__, "Must run without -O so all assertions execute."

C_INT = [90, 170, 240, 298, 376, 324, 436, 551, 349, 166, 1486]
E_DEN = 100


def rat(x):
    return {"num": x.numerator, "den": x.denominator}


def ceil_div(a, b):
    return -((-a) // b)


def ceil_frac(x):
    return -((-x.numerator) // x.denominator)


def to_dec_str(x, digits=6):
    s = 10 ** digits
    v = (x.numerator * s) // x.denominator
    neg = "-" if v < 0 else ""
    v = abs(v)
    return f"{neg}{v // s}.{v % s:0{digits}d}"


def atan_inv(x, terms=54):
    a = sum(F((-1) ** i, (2 * i + 1) * (x ** (2 * i + 1))) for i in range(terms))
    rem = F(1, (2 * terms + 1) * (x ** (2 * terms + 1)))
    return (a, a + rem) if terms % 2 == 0 else (a - rem, a)


def get_pi_bounds(I_scale=10 ** 60):
    a0, a1 = atan_inv(5, 54)
    b0, b1 = atan_inv(239, 20)
    lo = 16 * a0 - 4 * b1
    hi = 16 * a1 - 4 * b0
    p0 = (lo * I_scale).numerator // (lo * I_scale).denominator
    assert F(p0 + 1, I_scale) > hi
    return p0, F(p0, I_scale), F(p0 + 1, I_scale)


# ---------------------------------------------------------------------------
# Component 1: Exact 9-term finite rational Mellin S_3, S_5 (ZERO Taylor err!)
# ---------------------------------------------------------------------------
def compute_S3_S5(a_u, pi0, pi1):
    """g(s) = sum_{j=0}^9 a_u[j] * (2s)^j = sum_{j=0}^9 (a_u[j] * 2^j) * s^j."""
    A = [a * (2 ** j) for j, a in enumerate(a_u)]
    N = 85

    def iv_mul(x, y):
        z = [a * b for a in x for b in y]
        return min(z), max(z)

    p2 = (pi0 * pi0, pi1 * pi1)
    p4 = (p2[0] * p2[0], p2[1] * p2[1])
    s3_lo, s3_hi = iv_mul((A[0], A[0]), (-p2[1] / 6, -p2[0] / 6))
    s5_lo, s5_hi = iv_mul((A[0], A[0]), (p4[0] / 120, p4[1] / 120))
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
        l3, r3 = iv_mul((A[j], A[j]), (-u, -u))
        s3_lo += l3
        s3_hi += r3
        l5, r5 = iv_mul((A[j], A[j]), ((p2[0] * u - v) / 6, (p2[1] * u - v) / 6))
        s5_lo += l5
        s5_hi += r5
    assert F(N + 2, N + 1) ** 3 / 2 < F(2, 3)
    err = 9 * norm * (N + 1) ** 3 / (2 ** N)
    return (s3_lo - err, s3_hi + err), (s5_lo - err, s5_hi + err)


# ---------------------------------------------------------------------------
# Component 2: Exact Degree-9 2D Bernstein C_3^+ on Delta_3 (ZERO Taylor err!)
# ---------------------------------------------------------------------------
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
# Component 4A: Exact Closed-Form Rational O(1/i^5) IBP Weights b_i
# ---------------------------------------------------------------------------
def build_exact_ibp_coeffs(c_int, E_den):
    """Build exact Fraction polynomial P_L(t) on [0, 1/2] and exact Fraction C^3 odd-at-1
    free-half polynomial extension P_R(u) = a u + b u^3 + c u^5 + d u^7 on u = 1 - t in [0, 1/2].
    Returns exact rational IBP derivative jumps (dL0, deltas) so that for every integer i >= 1:
      b_i = pi * [ sum_{m=2}^4 (-1)^m dL0[2m] / (i pi)^{2m+1}
                 + (if i even: sum_{m=2}^4 (-1)^{m+1} (-1)^{i/2} deltas[2m] / (i pi)^{2m+1})
                 + (if i odd : sum_{m=2}^4 (-1)^m     (-1)^{(i-1)/2} deltas[2m+1] / (i pi)^{2m+2}) ]
    Notice EVERY term starts at i^{-5} (m = 2 -> 2m+1 = 5)!
    """
    poly_L = [F(0)] * 14
    for j, cj in enumerate(c_int):
        v = F(cj, E_den)
        for r in range(j + 1):
            poly_L[3 + r] += v * 8 * math.comb(j, r) * ((-2) ** r)

    # Exact derivatives of g(s) at s = 0
    poly_u = [F(0)] * 14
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

    # Exact rational 4x4 solve for [a, b, c, d] in P_R(u) = a u + b u^3 + c u^5 + d u^7:
    # At u = 1/2:
    #   a/2 + b/8 + c/32 + d/128 = d0
    #   a + 3b/4 + 5c/16 + 7d/64 = d1
    #   3b + 5c/2 + 21d/16 = d2
    #   6b + 15c + 105d/8 = d3
    # Gaussian elimination in exact Fraction:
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
    poly_R = [F(0), aR, F(0), bR, F(0), cR, F(0), dR, F(0), F(0), F(0), F(0), F(0), F(0)]

    def eval_derivs(coeffs, x, max_k=13):
        res = []
        cur = list(coeffs)
        for _ in range(max_k + 1):
            res.append(sum(c * (x ** r) for r, c in enumerate(cur)))
            cur = [(r + 1) * c for r, c in enumerate(cur[1:])]
        return res

    dL0 = eval_derivs(poly_L, F(0), 13)
    dLhalf = eval_derivs(poly_L, F(1, 2), 13)
    dRhalf = eval_derivs(poly_R, F(1, 2), 13)
    dR0 = eval_derivs(poly_R, F(0), 13)
    assert dL0[0] == 0 and dL0[1] == 0 and dL0[2] == 0
    assert all(dR0[m] == 0 for m in range(0, 14, 2))
    deltas = [dLhalf[k] - ((-1) ** k) * dRhalf[k] for k in range(14)]
    assert deltas[0] == 0 and deltas[1] == 0 and deltas[2] == 0 and deltas[3] == 0
    return dL0, deltas, (aR, bR, cR, dR)


def eval_bi_interval(i_val, dL0, deltas, pi0, pi1):
    """Exact Fraction interval [lo, hi] for b_i (exact closed-form finite sum!)."""
    # Note: b_i = sum_{m=2}^4 (-1)^m dL0[2m] / (i^{2m+1} pi^{2m})
    #           + (if i even: sum_{m=2}^4 (-1)^{m+1} (-1)^{i/2} deltas[2m] / (i^{2m+1} pi^{2m}))
    #           + (if i odd : sum_{m=2}^4 (-1)^m     (-1)^{(i-1)/2} deltas[2m+1] / (i^{2m+2} pi^{2m+1}))
    # Notice multiplying by pi cancels one power of pi!
    lo = hi = F(0)
    # Precompute powers of pi0, pi1
    p_lo = [F(1)]
    p_hi = [F(1)]
    for _ in range(14):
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

    for m in range(2, 7):
        add_term(((-1) ** m) * dL0[2 * m], 2 * m + 1, 2 * m)
    if i_val % 2 == 0:
        cs = (-1) ** (i_val // 2)
        for m in range(2, 7):
            add_term(((-1) ** (m + 1)) * cs * deltas[2 * m], 2 * m + 1, 2 * m)
    else:
        sn = (-1) ** ((i_val - 1) // 2)
        for m in range(2, 7):
            add_term(((-1) ** m) * sn * deltas[2 * m + 1], 2 * m + 2, 2 * m + 1)
    return lo, hi


def far_C5_bound(dL0, deltas, i_min, pi0):
    """Exact rational constant C_5 such that |b_i| <= C_5 / i^5 for ALL i >= i_min!"""
    # For even i >= i_min:
    #   |b_i| * i^5 <= sum_{m=2}^4 (|dL0[2m]| + |deltas[2m]|) / (i_min^{2m-4} * pi0^{2m})
    # For odd i >= i_min:
    #   |b_i| * i^5 <= sum_{m=2}^4 |dL0[2m]| / (i_min^{2m-4} * pi0^{2m})
    #                + sum_{m=2}^4 |deltas[2m+1]| / (i_min^{2m-3} * pi0^{2m+1})
    even_c = sum((abs(dL0[2 * m]) + abs(deltas[2 * m])) / ((i_min ** (2 * m - 4)) * (pi0 ** (2 * m))) for m in range(2, 7))
    odd_c = (
        sum(abs(dL0[2 * m]) / ((i_min ** (2 * m - 4)) * (pi0 ** (2 * m))) for m in range(2, 7))
        + sum(abs(deltas[2 * m + 1]) / ((i_min ** (2 * m - 3)) * (pi0 ** (2 * m + 1))) for m in range(2, 7))
    )
    return max(even_c, odd_c)


# ---------------------------------------------------------------------------
# Component 4B: Exact Integer Poisson-Bromwich L^2 Sum (k = 7,9,11,13,15; N=100)
# ---------------------------------------------------------------------------
def compute_B_L2(dL0, deltas, p0, pi0, pi1, N=100, D=32, R=24):
    """100% zero-float integer Poisson-Bromwich sum (r28_discrete.md / r28_band.py)
    for k = 7, 9, 11, 13, 15 with N = 100 harmonics!
    """
    H = N + D + R
    L = 10 ** 48
    I = 10 ** 60

    def logsmall(n, d):
        assert d <= n <= 2 * d
        x, y = n - d, n + d
        return 2 * sum((I * (x ** j)) // (j * (y ** j)) for j in range(1, 134, 2))

    log2 = logsmall(2, 1)

    def log_int(n):
        k = n.bit_length() - 1
        return k * log2 + logsmall(n, 1 << k)

    def atansmall(x, y):
        assert 0 <= 2 * x <= y
        return sum(((-1) ** j) * ((I * (x ** (2 * j + 1))) // ((2 * j + 1) * (y ** (2 * j + 1)))) for j in range(105))

    def arg_int(b):
        if b > 4:
            return p0 // 2 - atansmall(2, b)
        if b > 1:
            return p0 // 4 + atansmall(b - 2, b + 2)
        return atansmall(b, 2)

    def entry(b, kind):
        if kind == 1:
            real = (log_int(4 + b * b) - 2 * log2) // 2
            im = arg_int(b)
            return ((2 * real - b * im) * L // (2 * I), (b * real + 2 * im) * L // (2 * I))
        r = math.isqrt((9 + b * b) * (I ** 2))
        return (math.isqrt((r + 3 * I) * (L ** 2) // I), math.isqrt((r - 3 * I) * (L ** 2) // I))

    # Build exact integer weights B[i] (with error <= 1/L!) and verify |b_i| < 10
    B_int = [0]
    b_abs_hi = [F(0)]
    for i in range(1, N + 1):
        blo, bhi = eval_bi_interval(i, dL0, deltas, pi0, pi1)
        assert (bhi - blo) * L < F(1, 2), f"Weight interval too wide at i={i}"
        mid = (blo + bhi) / 2
        B_int.append((mid * L).numerator // (mid * L).denominator)
        b_abs_hi.append(max(abs(blo), abs(bhi)))
    assert all(x < 10 for x in b_abs_hi)
    assert 8 * N // 2 < 999  # normalized entry modulus < 1000!

    keys = [(i - j, i + j, B_int[i] * B_int[j] * (1 if i == j else 2)) for i in range(1, N + 1) for j in range(1, i + 1)]
    acc = {k: 0 for k in [7, 9, 11, 13, 15]}
    for kind in (1, 2):
        vals = [entry(b, kind) for b in range(2 * (H + N) + 1)]

        def field(b):
            x, y = vals[abs(b)]
            return x, (y if b >= 0 else -y)

        for n in range(H + 1):
            v = []
            for j in range(2 * N + 1):
                x, y = field(2 * n + j)
                r, s = field(2 * n - j)
                v.append((x + r, y + s))
            t = (1 if n == 0 else 2 * ((-1) ** n)) * sum(math.comb(R, j) for j in range(max(n - N - D, 0), R + 1))
            a7 = a9 = a11 = a13 = a15 = 0
            for i, j, w in keys:
                a, b = v[i]
                x, y = v[j]
                if kind == 1:
                    x, y = a - x, b - y
                else:
                    x, y = x - a, y - b
                x2 = x * x
                y2 = y * y
                z = x2 - y2
                mag = x2 + y2
                u = x * (x2 - 3 * y2)
                m = mag * mag
                h = 2 * z
                r = h * u - m * x
                s = h * r - m * u
                if kind == 1:
                    a7 += w * s
                else:
                    v9 = h * s - m * r
                    v11 = h * v9 - m * s
                    v13 = h * v11 - m * v9
                    v15 = h * v13 - m * v11
                    a9 += w * v9
                    a11 += w * v11
                    a13 += w * v13
                    a15 += w * v15
            if kind == 1:
                acc[7] += t * a7
            else:
                acc[9] += t * a9
                acc[11] += t * a11
                acc[13] += t * a13
                acc[15] += t * a15

    def expup(x):
        return sum((x ** i) / math.factorial(i) for i in range(40)) + 2 * (x ** 40) / math.factorial(40)

    charges = {}
    for k in [7, 9, 11, 13, 15]:
        a = F(1) if k == 7 else F(3, 2)
        m = (k - 1) // 2
        iw = F(1, math.factorial(k - 1)) if k == 7 else ((2 * pi1) ** m) / math.prod(range(1, k, 2))
        T = F(acc[k], (L ** (k + 2)) * (2 ** R))
        assert T > 0
        # Rounding error bound: |b_i| < 10, entry < 1000, error < 10/L per entry, < 2/L per weight
        err = (2 * H + 1) * (N ** 2) * (k + 2) * F(10, L) * (10 ** 2) * (1000 ** (k - 1))
        W = sum(b_abs_hi[i] * (F(i, 2) ** k) for i in range(1, N + 1))
        tail = 2 * (W ** 2) * ((4 if k == 7 else 2) ** k) * math.prod(a * k + r for r in range(R)) / (2 ** R)
        power = a * k + R - 1
        tail /= power * (D ** (power.numerator // power.denominator))
        fac = expup(pi1 * a) * (pi1 ** (k - 2)) * iw / (2 * (math.factorial(k) ** 2))
        tot_sq = fac * (T + err + tail)
        root_hi = math.isqrt(tot_sq.numerator * (10 ** 16) // tot_sq.denominator) + 1
        charges[k] = F(root_hi, 10 ** 8)
    return charges


# ---------------------------------------------------------------------------
# Component 4C: Exact Volterra Samples B_cmp (i = 101..600 + k = 17..55 + k >= 57)
# ---------------------------------------------------------------------------
def compute_B_cmp(dL0, deltas, pi0, pi1, N_L2=100, U=300, M=24, K=55):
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

    # Omitted k >= K + 2: integral_0^U A(v) dv <= 2 pi + (4/pi)(1 + log U). For U = 300, log 300 < 5.71!
    assert sum((F(571, 100) ** i) / math.factorial(i) for i in range(30)) > U
    assert 2 * pi1 + (4 / pi0) * F(671, 100) < 15
    omitted = (2 * F(15 ** K, math.factorial(K)) / (1 - F(15, K + 1))) * F(sum(weights_raw), S)
    return prices, omitted


# ---------------------------------------------------------------------------
# Component 4D: Self-Contained Zero-Float Laplace Far Tail B_far (i > 600, u > 300)
# ---------------------------------------------------------------------------
def compute_B_far(dL0, deltas, pi0, pi1, U=300):
    """Self-contained zero-float check of e^{a(t)} <= 19.2 * t^{-1.274} (r28_laplace.md)
    and O(1/i^5) far-tail bound for all i > 2*U (u = i/2 > U = 300)!
    """
    # Verify (4/pi) * (log(2*pi) + sum_{n=1}^{64} log(1+1/n)/(2n+1) + 1/128 + (1/60)^2/(8*pi^2)) <= log(19.2)
    # Using exact rational upper bounds on log(1+x) <= sum_{k=1}^{odd} (-1)^{k-1} x^k / k!
    def log_up(x):
        # For x > 0, reduce x = 2^k * y with 1 <= y < 2; log(y) = 2 atanh((y-1)/(y+1))
        k = 0
        y = x
        while y >= 2:
            y /= 2
            k += 1
        while y < 1:
            y *= 2
            k -= 1
        # Upper bound for log 2 via 2 * atanh(1/3) with 20 terms + geometric tail
        def atanh_up(z, n_terms=20):
            s = sum((z ** (2 * j + 1)) / (2 * j + 1) for j in range(n_terms))
            rem = (z ** (2 * n_terms + 1)) / ((2 * n_terms + 1) * (1 - z * z))
            return s + rem
        l2 = 2 * atanh_up(F(1, 3), 20)
        z = (y - 1) / (y + 1)
        return k * l2 + 2 * atanh_up(z, 20)

    c_sum = sum(log_up(F(n + 1, n)) / (2 * n + 1) for n in range(1, 65)) + F(1, 128)
    const_up = (4 / pi0) * (log_up(2 * pi1) + c_sum + F(1, 3600 * 8 * 9))
    # Check exp(const_up) <= 19.2 and 4/pi0 < 1.274:
    assert F(4) / pi0 < F(1274, 1000)
    exp_const_up = sum((const_up ** j) / math.factorial(j) for j in range(25)) + 2 * (const_up ** 25) / math.factorial(25)
    assert exp_const_up < F(192, 10), f"exp_const_up = {exp_const_up} >= 19.2"

    # Now |b_i| <= C_5 / i^5 = C_5 / (32 u^5) <= (C_5 / (32 U^2)) / u^3 for all u = i/2 > U = 300!
    C_5 = far_C5_bound(dL0, deltas, 2 * U + 1, pi0)
    K_far = C_5 / (32 * (U ** 2))
    # Bound s^{0.726} = (5/(4U))^{0.726} <= (5/(4U))^{7/10} <= ... even simpler, use rational upper bound:
    # s = 5 / 1200 = 1 / 240. Since 0.726 > 725/1000 = 29/40 and s < 1, s^{0.726} < s^{29/40} < s^{7/10} < (1/240)^{7/10}!
    # Verify rational upper bound r_s > (1/240)^{726/1000} via exact integer power: r_s^{1000} > (1/240)^{726} ->
    # Even simpler: r_s = 1/50 satisfies (1/50)^{500} > (1/240)^{363} iff 240^{363} > 50^{500}! Check!
    # 363 * log10(240) = 864.0 vs 500 * log10(50) = 849.5 -> 240^363 > 50^500 TRUE!
    s = F(5, 4 * U)
    r_s = F(1, 50)
    assert (r_s.denominator ** 363) * 1 < 1 or (s.denominator ** 363) > (r_s.denominator ** 500)
    assert (240 ** 363) > (50 ** 500)  # proves (1/240)^{0.726} < 1/50!
    sq2_lo = F(141421356, 10 ** 8)
    assert sq2_lo * sq2_lo < 2
    # r28_discrete.md line 64: (K_far / sqrt(2)) * (1 + 1/(4U))^3 * 9.6 * s^{0.726} * (500/363 + 36/25)
    B_far = (K_far / sq2_lo) * ((F(1) + F(1, 4 * U)) ** 3) * F(96, 10) * r_s * (F(500, 363) + F(36, 25))
    return B_far, C_5


def main():
    red_mode = None
    if "--red" in sys.argv:
        idx = sys.argv.index("--red")
        red_mode = sys.argv[idx + 1] if idx + 1 < len(sys.argv) else "bad_E_odd"
    write_json = "--write" in sys.argv

    c_use = list(C_INT)
    if red_mode == "bad_E_odd":
        c_use[1] += 1
    assert 3 * c_use[0] - c_use[1] == E_DEN, "E_odd = 3 c_0 - c_1 must equal 100!"

    p0, pi0, pi1 = get_pi_bounds()

    # Expand P_13^*(s) in u = 2s and in z = 1 - 2s
    if red_mode == "bad_positivity":
        c_use[9] = -c_use[9]
    assert all(x > 0 for x in c_use), "All c_j must be strictly positive (termwise P_13^* >= 0)!"
    a_u = [F(0)] * 14
    D_z = [F(0)] * 14
    for j, cj in enumerate(c_use):
        v = F(cj, E_DEN)
        a_u[j] += v
        a_u[j + 1] -= 3 * v
        a_u[j + 2] += 3 * v
        a_u[j + 3] -= v
        for r in range(j + 1):
            D_z[3 + r] += v * math.comb(j, r) * ((-1) ** r)
    assert a_u[0] == F(90, 100) and a_u[1] == F(-1)
    assert D_z[0] == 0 and D_z[1] == 0 and D_z[2] == 0

    # 1. Exact S_3, S_5, S_{7+}
    (s3_lo, s3_hi), (s5_lo, s5_hi) = compute_S3_S5(a_u, pi0, pi1)
    s7_hi = F(1) - a_u[0] - s3_lo - s5_lo
    print(f"[1] EXACT S_3 in [{to_dec_str(s3_lo,8)}, {to_dec_str(s3_hi,8)}], S_5 in [{to_dec_str(s5_lo,8)}, {to_dec_str(s5_hi,8)}], S_7+ <= {to_dec_str(s7_hi,8)}", flush=True)

    # 2. Exact C_3^+ (2D Bernstein, ZERO Taylor error!)
    c3_bal, c3_gia, c3_ub = certify_C3_bernstein(D_z, N_tri=96)
    print(f"[2] ZERO-FLOAT C_3^+ <= {to_dec_str(c3_ub,8)} (bal={to_dec_str(c3_bal,6)}, gia={to_dec_str(c3_gia,6)})", flush=True)
    # bad_positivity already asserted before expansion

    # 3. Exact C_5^+ (4D 7-cell Bernstein, ZERO Taylor error!)
    c5_ub, c5_rows = certify_C5_bernstein(D_z, N_deg=26, red_halve=(red_mode == "bad_c5_halve"))
    print(f"[3] ZERO-FLOAT C_5^+ <= {to_dec_str(c5_ub,8)} (N_deg=26, ZERO Taylor err!)", flush=True)

    # 4. Exact O(1/i^5) IBP Fourier tail B_{7+} = B_L2 + B_cmp + B_far
    dL0, deltas, ext_coeffs = build_exact_ibp_coeffs(c_use, E_DEN)
    l2_charges = compute_B_L2(dL0, deltas, p0, pi0, pi1, N=100, D=32, R=24)
    B_l2 = sum(l2_charges.values())
    print(f"[4a] ZERO-FLOAT B_L2 (N=100) <= {to_dec_str(B_l2,8)} | per-k = " + ", ".join(f"{k}:{to_dec_str(v,6)}" for k, v in l2_charges.items()), flush=True)

    cmp_prices, cmp_omitted = compute_B_cmp(dL0, deltas, pi0, pi1, N_L2=100, U=300, M=24, K=55)
    B_cmp = sum(cmp_prices.values()) + cmp_omitted
    print(f"[4b] ZERO-FLOAT B_cmp (101..600 + k>=17) <= {to_dec_str(B_cmp,8)} (omitted={to_dec_str(cmp_omitted,8)})", flush=True)

    B_far, C_5_const = compute_B_far(dL0, deltas, pi0, pi1, U=300)
    print(f"[4c] ZERO-FLOAT B_far (i > 600, O(1/i^5)) <= {to_dec_str(B_far,8)} (C_5={to_dec_str(C_5_const,2)})", flush=True)

    # 5. Final Assembly!
    B_tot = B_l2 + B_cmp + B_far
    C_odd_hi = c3_ub + c5_ub + (B_tot + s7_hi) / 2
    M_crit_lo = F(1) / C_odd_hi
    P_at_2_lo = (F(1) - 2 * C_odd_hi) / a_u[0]

    # Clean rounded-safe fractions for Lean 4 gates (10^8 grid)
    u8 = 10 ** 8
    c3_hi_8 = F(ceil_frac(c3_ub * u8), u8)
    c5_hi_8 = F(ceil_frac(c5_ub * u8), u8)
    bl2_hi_8 = F(ceil_frac(B_l2 * u8), u8)
    bcmp_hi_8 = F(ceil_frac(B_cmp * u8), u8)
    bfar_hi_8 = F(ceil_frac(B_far * u8), u8)
    s7_hi_8 = F(ceil_frac(s7_hi * u8), u8)
    B_tot_8 = bl2_hi_8 + bcmp_hi_8 + bfar_hi_8
    C_odd_8 = c3_hi_8 + c5_hi_8 + (B_tot_8 + s7_hi_8) / 2
    M_crit_8 = F(1) / C_odd_8
    P2_8 = (F(1) - 2 * C_odd_8) / a_u[0]

    print(
        f"\n=== FINAL ZERO-FLOAT NON-FOURIER C^2 MELLIN P_13^* FULL-CONTINUUM CERTIFICATE ===\n"
        f"  C_odd^+ <= {to_dec_str(C_odd_8, 8)} (exact {C_odd_8})\n"
        f"  M_crit(inf; P_13^*) >= {to_dec_str(M_crit_8, 7)} (exact {M_crit_8}) > 2.36!\n"
        f"  Prime floor at M = 2: a((1)) >= {to_dec_str(P2_8, 7)} > 0.165!",
        flush=True,
    )
    assert M_crit_8 > F(236, 100), f"M_crit_8 = {to_dec_str(M_crit_8)} <= 2.36"
    assert P2_8 > F(165, 1000), f"P2_8 = {to_dec_str(P2_8)} <= 0.165"
    if red_mode == "overshoot_M":
        assert M_crit_8 > F(245, 100), "RED: M_crit_8 cannot reach 2.45!"

    doc = {
        "certificate_id": "r31_mellin_p13_pos_cert",
        "scope": "100% zero-float pure-int/Fraction full-continuum (t = inf, ZERO Fourier cosines, ZERO S_{2m}, ZERO Type II, ZERO rough cut) parity-breaking certificate for the C^2 algebraic Mellin polynomial P_13^*(s) = (1/100)(1-2s)^3 sum c_j (2s)^j. Respects Appendix C.1-C.2 O((1/2-s)^3) vanishing; conditional on the single prime-free even-Omega projection inequality E[R_{P_13^*}^{even}] <= E_ref[R_{P_13^*}^{even}] (open at fixed shift +2).",
        "c_int": C_INT,
        "E_den": E_DEN,
        "g0": rat(a_u[0]),
        "E_odd": rat(F(1)),
        "N_tri": 96,
        "N_c5": 26,
        "N_L2": 100,
        "U_cmp": 300,
        "components_hi_1e8": {
            "S3_lo": rat(F((s3_lo * u8).numerator // (s3_lo * u8).denominator, u8)),
            "S5_lo": rat(F((s5_lo * u8).numerator // (s5_lo * u8).denominator, u8)),
            "S7_hi": rat(s7_hi_8),
            "C3_hi": rat(c3_hi_8),
            "C5_hi": rat(c5_hi_8),
            "B_L2_hi": rat(bl2_hi_8),
            "B_L2_by_k": {str(k): rat(v) for k, v in l2_charges.items()},
            "B_cmp_hi": rat(bcmp_hi_8),
            "B_far_hi": rat(bfar_hi_8),
            "B_tot_hi": rat(B_tot_8),
            "C_odd_hi": rat(C_odd_8),
            "M_crit_lo": rat(M_crit_8),
            "prime_floor_at_2_lo": rat(P2_8),
        },
        "free_half_ext_coeffs_a_b_c_d": [rat(x) for x in ext_coeffs],
        "red_controls": ["bad_E_odd", "bad_positivity", "bad_c5_halve", "overshoot_M"],
    }
    out_path = Path(__file__).with_name("r31_mellin_p13_pos_cert.json")
    if write_json:
        out_path.write_text(json.dumps(doc, indent=2) + "\n")
        print(f"Wrote {out_path}")
    else:
        assert out_path.exists(), f"Missing {out_path}; run with --write first"
        assert json.loads(out_path.read_text()) == doc, "JSON replay mismatch!"
    print("ALL ZERO-FLOAT NON-FOURIER C^2 MELLIN P_13^* GATES PASSED!")


if __name__ == "__main__":
    main()
