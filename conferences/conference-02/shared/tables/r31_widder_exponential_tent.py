"""Zero-float pure-int/Fraction certification of Real-Axis Widder Exponential Tent
parity breaking (zero cosines, zero sines, zero Type II, zero roughness cutoff).

All exponents are rational multiples b_k = 2*k*log(q) with base q = 3/2, so
cosh(b_k/2) = (q^k + q^-k)/2 and sinh(b_k/2) = (q^k - q^-k)/2 are exact rationals.
Every prime-free constraint (sum d_r sinh(a_r/2) = 0), tent-match constraint
(sum c_j (cosh(b_j/2) - 1) = 1), and C^3 / C^5 vanishing constraint holds
identically in QQ. Odd period-2 harmonics vanish identically (b_{2m-1} == 0),
and even harmonics b_{2m} satisfy an exact algebraically cancelled closed form
with O(m^-3) (Arm 1, C^1), O(m^-5) (Arm 2, C^3), and O(m^-7) (Arm 3, C^5) decay.

Provenance: [Model-only | Exact continuum parity-breaking threshold M_crit(inf; g)
under zero-deviation projection of prime-free real-axis Widder modes E_b^+ (even Omega)
and E_a^- (odd Omega >= 3, sum d_r sinh(a_r/2) = 0) + level-1/2 Type I, zero Type II,
zero roughness cutoff; fixed-shift +2 arithmetic dispersion remains strictly open].

Usage:
  python3 -I r31_widder_exponential_tent.py            # verify JSON matches exact replay
  python3 -I r31_widder_exponential_tent.py --write    # regenerate JSON and verify
  python3 -I r31_widder_exponential_tent.py --red-m1   # failing red: Arm 1 > 4.45
  python3 -I r31_widder_exponential_tent.py --red-m2   # failing red: Arm 2 > 19.80
  python3 -I r31_widder_exponential_tent.py --red-m3   # failing red: Arm 3 > 215.0
  python3 -I r31_widder_exponential_tent.py --red-m4   # failing red: Arm 4 > 15000.0
  python3 -I r31_widder_exponential_tent.py --red-c5   # failing red: halved Arm 2 C5 majorant
"""
from fractions import Fraction as F
from math import comb, factorial, isqrt, lcm, prod
from itertools import combinations, permutations
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
import json
import sys
import time

assert __debug__

UNIT = 10**10
S_BERN = 10**12
Q_BASE = F(3, 2)


def rat(q):
    q = F(q)
    return dict(num=q.numerator, den=q.denominator)


def ceil_f(q):
    q = F(q)
    return -((-q.numerator) // q.denominator)


def up_u(q):
    return F(ceil_f(q * UNIT), UNIT)


def down_u(q):
    return -up_u(-q)


def fmt_dec(q, digits=6):
    q = F(q)
    neg = q < 0
    if neg:
        q = -q
    s = 10**digits
    v = (q.numerator * s) // q.denominator
    return ("-" if neg else "") + f"{v // s}.{v % s:0{digits}d}"


def ch_q(k):
    return (Q_BASE**k + Q_BASE**(-k)) / 2


def sh_q(k):
    return (Q_BASE**k - Q_BASE**(-k)) / 2


# ---------------------------------------------------------------------------
# 1. Exact rational brackets for pi, sqrt(2), and log(3/2) (pure Fraction)
# ---------------------------------------------------------------------------
def atan_inv(x, terms):
    a = sum(F((-1) ** j, (2 * j + 1) * x ** (2 * j + 1)) for j in range(terms))
    return a, a + F(1, (2 * terms + 1) * x ** (2 * terms + 1))


I_PB = 10**60
L_PB = 10**48
_a5, _b5 = atan_inv(5, 54)
_a239, _b239 = atan_inv(239, 54)
PI_INT = int((16 * _a5 - 4 * _b239) * I_PB)
assert PI_INT + 1 > (16 * _b5 - 4 * _a239) * I_PB
PI_LO = F(PI_INT, I_PB)
PI_HI = F(PI_INT + 1, I_PB)
assert F(31415926, 10**7) < PI_LO < PI_HI < F(31415927, 10**7) < F(22, 7)

# log(3/2) = 2 * sum_{j>=0} 1 / ((2j+1) * 5^{2j+1})  [exact positive series!]
_lq_lo = 2 * sum(F(1, (2 * j + 1) * 5 ** (2 * j + 1)) for j in range(52))
# Tail <= 2 / (105 * 5^105) * (1 / (1 - 1/25)) = 50 / (24 * 105 * 5^105)
_lq_hi = _lq_lo + F(25, 12 * 105 * 5**105)
LQ_INT = int(_lq_lo * I_PB)
assert LQ_INT + 1 > _lq_hi * I_PB
LQ_LO = F(LQ_INT, I_PB)
LQ_HI = F(LQ_INT + 1, I_PB)
assert F(40546510, 10**8) < LQ_LO < LQ_HI < F(40546511, 10**8)

SCALE_S = 10**32
PI_LO_S = F(int(PI_LO * SCALE_S), SCALE_S)
PI_HI_S = PI_LO_S + F(1, SCALE_S)
assert PI_LO_S <= PI_LO < PI_HI <= PI_HI_S

LQ_LO_S = F(int(LQ_LO * SCALE_S), SCALE_S)
LQ_HI_S = LQ_LO_S + F(1, SCALE_S)
assert LQ_LO_S <= LQ_LO < LQ_HI <= LQ_HI_S

S2_LO = F(isqrt(2 * SCALE_S**2), SCALE_S)
S2_HI = S2_LO + F(1, SCALE_S)
assert S2_LO**2 < 2 < S2_HI**2


def mul_iv(x, y):
    z = [u * v for u in x for v in y]
    return min(z), max(z)


def exact_qq_solve(A_qq, b_qq):
    m = len(A_qq)
    M = [list(A_qq[i]) + [b_qq[i]] for i in range(m)]
    for col in range(m):
        piv = next(r for r in range(col, m) if M[r][col] != 0)
        M[col], M[piv] = M[piv], M[col]
        p = M[col][col]
        M[col] = [v / p for v in M[col]]
        for r in range(m):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                M[r] = [M[r][j] - fac * M[col][j] for j in range(m + 1)]
    return [M[i][m] for i in range(m)]


def verify_arm_constraints(kb, ka, cs, ds, order):
    # (1) Exact prime-free constraint: sum d_r sinh(a_r/2) = 0
    assert sum(d * sh_q(k) for d, k in zip(ds, ka)) == 0
    # (2) Exact tent-match at u=1/2: sum c_j (cosh(b_j/2) - 1) = 1
    assert sum(c * (ch_q(k) - 1) for c, k in zip(cs, kb)) == 1
    if order >= 3:
        assert sum(c * (k**2) for c, k in zip(cs, kb)) == 0
        assert sum(c * (k**2) * ch_q(k) for c, k in zip(cs, kb)) + sum(d * (k**2) * sh_q(k) for d, k in zip(ds, ka)) == 0
    if order >= 5:
        assert sum(c * (k**4) for c, k in zip(cs, kb)) == 0
        assert sum(c * (k**4) * ch_q(k) for c, k in zip(cs, kb)) + sum(d * (k**4) * sh_q(k) for d, k in zip(ds, ka)) == 0


# ---------------------------------------------------------------------------
# 2. Exact C_3^+ (2-triangle Bernstein majorant, N=96, D=32)
# ---------------------------------------------------------------------------
@lru_cache(None)
def idx_tuple(n, r):
    if r == 1:
        return [(n,)]
    return [(j,) + z for j in range(n + 1) for z in idx_tuple(n - j, r - 1)]


def cert_C3(kb, ka, cs, ds, N=96, D=32):
    L = 2
    W = 10**60
    T = []
    for j in range(1, D + 1):
        if j % 2 == 0:
            s_val = sum(c * (k**j) for c, k in zip(cs, kb))
        else:
            s_val = sum(d * (k**j) for d, k in zip(ds, ka))
        coef = s_val / (factorial(j) * comb(N, j) * (L**j))
        lo, hi = sorted([coef * (LQ_LO_S**j), coef * (LQ_HI_S**j)])
        T.append((lo.numerator * W // lo.denominator, -((-hi.numerator * W) // hi.denominator)))

    def solve_tri(V):
        terms = [(1, (2, 2, 2))]
        den = {(0, 0, 0): 1}
        for v in zip(*V):
            z = tuple(2 - 2 * i for i in v)
            assert min(z) >= 0 or max(z) <= 0
            terms.append((1 if min(z) < 0 else -1, tuple(map(abs, z))))
            new = {}
            for k_d, d_v in den.items():
                for i, r in enumerate(v):
                    if r:
                        a = k_d[:i] + (k_d[i] + 1,) + k_d[i + 1:]
                        new[a] = new.get(a, 0) + r * d_v
            den = new
        req = {}
        for a in idx_tuple(N, 3):
            h = 0
            for j, (lo, hi) in enumerate(T, 1):
                t = sum(s * comb(sum(r for r, w in zip(a, z) if w), j) * (2**j) for s, z in terms)
                h += t * (hi if t > 0 else lo)
            if h > 0:
                req[a] = -((-h * S_BERN * 8 * N * (N - 1) * (N - 2)) // (12 * W))
        if not req:
            return F(0), 0
        basis = idx_tuple(N - 3, 3)
        covers = {a: [] for a in req}
        for i, b in enumerate(basis):
            for k_d, d_v in den.items():
                a = tuple(r + t for r, t in zip(b, k_d))
                if a in req:
                    covers[a].append((i, d_v * prod(factorial(r) // factorial(t) for r, t in zip(a, b))))
        out = [0] * len(basis)
        for _ in range(8):
            inc = [-x for x in out]
            for a, v in covers.items():
                up = -((sum(d_v * out[i] for i, d_v in v) - req[a]) // sum(d_v for _, d_v in v))
                for i, d_v in v:
                    if up > inc[i]:
                        inc[i] = up
            out = [x + d_v for x, d_v in zip(out, inc)]
        assert min(out) >= 0 and all(sum(d_v * out[i] for i, d_v in v) >= req[a] for a, v in covers.items())
        return F(sum(out), len(out) * S_BERN), len(req)

    bA, nA = solve_tri([(1, 1, 0), (1, 0, 1), (0, 1, 1)])
    bB, nB = solve_tri([(2, 0, 0), (1, 1, 0), (1, 0, 1)])
    errC = sum(abs(c) * ((k * LQ_HI_S) ** (D + 2)) * ch_q(k) for c, k in zip(cs, kb)) / (3 * factorial(D - 1))
    errD = sum(abs(d) * ((k * LQ_HI_S) ** (D + 1)) * ch_q(k) for d, k in zip(ds, ka)) / (3 * factorial(D - 2))
    ub = (bA + 3 * bB) / 4 + errC + errD
    return up_u(ub), dict(N=N, D=D, active_A=nA, active_B=nB, err=rat(up_u(errC + errD)), upper=rat(up_u(ub)))


# ---------------------------------------------------------------------------
# 3. Exact C_5^+ (7-cell simplex Bernstein majorant)
# ---------------------------------------------------------------------------
def _vec(s):
    return [tuple(map(int, v)) for v in s.split()]


CELLS_5 = [_vec(s) for s in [
    '11111 11110 22211 33222 21111',
    '11110 22211 11000 33222 21111',
    '11110 22211 11000 21111 21100',
    '11110 11000 21111 31110 21100',
    '11000 41111 21111 31110 21100',
    '11110 11100 22211 11000 21100',
    '20000 11000 10100 10010 10001']]
WEIGHTS_5 = [1, 5, 15, 20, 10, 15, 30]


def _det5(v):
    return sum(
        (-1) ** sum(p[i] > p[j] for i, j in combinations(range(5), 2)) * prod(v[i][p[i]] for i in range(5))
        for p in permutations(range(5))
    )


def verify_cells5():
    codes = set()
    assert sum(WEIGHTS_5) == 96
    for j, V in enumerate(CELLS_5):
        w = (120 if j < 6 else 5) * F(abs(_det5(V)), prod(map(sum, V)))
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


def _form5(V):
    L = lcm(*map(sum, V))
    X = [[L * x // sum(v) for x in v] for v in V]
    linear = defaultdict(int)
    for k in range(3):
        for S in combinations(range(5), k):
            Z = tuple(L - 2 * sum(v[i] for i in S) for v in X)
            assert min(Z) >= 0 or max(Z) <= 0
            s = -1 if min(Z) < 0 else 1
            linear[tuple(s * t for t in Z)] += s * (-1) ** k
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


def cert_C5(kb, ka, cs, ds, N=20, red_halve=False):
    S2 = 10**48
    fa = [factorial(i) for i in range(N + 1)]
    fact = prod(range(N - 4, N + 1))

    @lru_cache(None)
    def elem_all(key):
        v = [1]
        for z, n in key:
            p = [comb(n, i) * (z**i) for i in range(n + 1)]
            u = [0] * (len(v) + n)
            for i, t in enumerate(p):
                for j, r in enumerate(v):
                    u[i + j] += t * r
            v = u
        return tuple((v + [0] * (N + 1 - len(v)))[1:N + 1])

    def bounds5(L):
        ans = []
        LN = L**N
        for j in range(1, N + 1):
            if j % 2 == 0:
                s_val = sum(c * (k**j) for c, k in zip(cs, kb))
            else:
                s_val = sum(d * (k**j) for d, k in zip(ds, ka))
            q_v = s_val * S2 * LN / (fa[j] * comb(N, j) * (L**j))
            l, r = sorted([q_v * (LQ_LO_S**j), q_v * (LQ_HI_S**j)])
            ans.append((l.numerator // l.denominator, ceil_f(r)))
        return ans

    total = F(0)
    cell_counts = []
    for cell_id, w in enumerate(WEIGHTS_5):
        L, lin, den = _form5(CELLS_5[cell_id])
        T = bounds5(L)
        T_lo = [lo for lo, _ in T]
        T_rad = [hi - lo for lo, hi in T]

        @lru_cache(None)
        def eval_key_pair(key):
            ew = elem_all(key)
            s_lo = sum(t * lo for t, lo in zip(ew, T_lo))
            s_rad = sum(abs(t) * rad for t, rad in zip(ew, T_rad))
            return s_lo, s_rad

        groups = []
        for z, m in lin.items():
            groups.append((m, abs(m), [(u, tuple(i for i, v in enumerate(z) if v == u)) for u in sorted(set(z)) if u]))
        need = {}
        divisor = 2880 * S2 * L ** (N - 5)
        for a in idx_tuple(N, 5):
            r_lo = 0
            r_rad = 0
            for m, am, grp in groups:
                key = tuple((z, sum(a[i] for i in g)) for z, g in grp)
                s_lo, s_rad = eval_key_pair(key)
                r_lo += m * s_lo
                r_rad += am * s_rad
            r = r_lo + r_rad
            if r > 0:
                if r_lo <= 0:
                    E = [0] * N
                    for m, _, grp in groups:
                        key = tuple((z, sum(a[i] for i in g)) for z, g in grp)
                        for j, t in enumerate(elem_all(key)):
                            E[j] += m * t
                    r = sum(t * T[j][t > 0] for j, t in enumerate(E))
                if r > 0:
                    need[a] = -((-r * fact * S_BERN) // divisor)
        eval_key_pair.cache_clear()
        elem_all.cache_clear()
        cell_counts.append(len(need))
        if not need:
            continue
        covers = {a: [] for a in need}
        basis = idx_tuple(N - 5, 5)
        for k_i, b in enumerate(basis):
            bf = prod(fa[i] for i in b)
            for g, coef in den.items():
                a = tuple(i + j for i, j in zip(b, g))
                if a in need:
                    covers[a].append((k_i, coef * prod(fa[i] for i in a) // bf))
        constraints = [(v, sum(t for _, t in v), need[a]) for a, v in covers.items()]
        assert all(h > 0 for _, h, _ in constraints)
        out = [0] * len(basis)
        for _ in range(7):
            inc = [-t for t in out]
            for v, h, r in constraints:
                extra = -((sum(t * out[k_i] for k_i, t in v) - r) // h)
                for k_i, _ in v:
                    if extra > inc[k_i]:
                        inc[k_i] = extra
            out = [t + e for t, e in zip(out, inc)]
        assert min(out) >= 0 and all(sum(t * out[k_i] for k_i, t in v) >= r for v, _, r in constraints)
        if red_halve and cell_id == 3:
            assert all(sum(t * (out[k_i] // 2) for k_i, t in v) >= r for v, _, r in constraints), 'halving C5 majorant fails'
        mean_c = F(sum(out), S_BERN * len(out))
        total += mean_c * w / 96

    errC = sum(abs(c) * ((k * LQ_HI_S) ** (N + 2)) * ch_q(k) for c, k in zip(cs, kb)) / (180 * factorial(N - 3))
    errD = sum(abs(d) * ((k * LQ_HI_S) ** (N + 1)) * ch_q(k) for d, k in zip(ds, ka)) / (180 * factorial(N - 4))
    ub = total + errC + errD
    return up_u(ub), dict(N=N, active_cells=cell_counts, poly=rat(up_u(total)), err=rat(up_u(errC + errD)), upper=rat(up_u(ub)))


# ---------------------------------------------------------------------------
# 4. Exact signed Mellin integrals S_3, S_5 (pure Fraction)
# ---------------------------------------------------------------------------
@lru_cache(None)
def _mellin_uv(K, N_ser):
    us, vs = [], []
    for j in range(1, K + 1):
        h1 = h2 = h3 = u = v = F(0)
        for n in range(N_ser):
            w = F(1, j + n)
            h1 += w
            h2 += w * w
            h3 += w * w * w
            pw = F(1, 2 ** (j + n))
            u += w * h1 * pw
            v += w * (h1**3 + 3 * h1 * h2 + 2 * h3) * pw
        us.append(u)
        vs.append(v)
    return us, vs


def cert_signed(kb, ka, cs, ds, K=52, N_ser=88):
    us, vs = _mellin_uv(K, N_ser)

    def coeff_iv(j):
        if j == 0:
            # Exact g(0) = sum c_r (ch_q(k_r)-1) + sum d_r sh_q(m_r) = 1 + 0 = 1
            return F(1), F(1)
        if j % 2 == 0:
            s_val = sum(c * (k**j) * ch_q(k) for c, k in zip(cs, kb)) + sum(d * (k**j) * sh_q(k) for d, k in zip(ds, ka))
        else:
            s_val = sum(c * (k**j) * sh_q(k) for c, k in zip(cs, kb)) + sum(d * (k**j) * ch_q(k) for d, k in zip(ds, ka))
        coef = s_val * ((-2) ** j) / factorial(j)
        return tuple(sorted([coef * (LQ_LO_S**j), coef * (LQ_HI_S**j)]))

    c0 = coeff_iv(0)
    s3_lo, s3_hi = mul_iv(c0, mul_iv((F(-1, 6), F(-1, 6)), (PI_LO_S**2, PI_HI_S**2)))
    s5_lo, s5_hi = mul_iv(c0, mul_iv((F(1, 120), F(1, 120)), (PI_LO_S**4, PI_HI_S**4)))
    norm = F(0)
    for idx_j, (u, v) in enumerate(zip(us, vs), 1):
        l, r = coeff_iv(idx_j)
        norm += max(abs(l), abs(r))
        lo3, hi3 = mul_iv((l, r), (-u, -u))
        s3_lo += lo3
        s3_hi += hi3
        lo5, hi5 = mul_iv((l, r), ((PI_LO_S**2 * u - v) / 6, (PI_HI_S**2 * u - v) / 6))
        s5_lo += lo5
        s5_hi += hi5

    U_tot = (sum(abs(c) * ((2 * k * LQ_HI_S) ** (K + 1)) * ch_q(k) for c, k in zip(cs, kb)) +
             sum(abs(d) * ((2 * k * LQ_HI_S) ** (K + 1)) * ch_q(k) for d, k in zip(ds, ka))) / (2**K * factorial(K + 1))
    assert F(N_ser + 2, N_ser + 1) ** 3 / 2 < F(2, 3)
    err = 3 * U_tot + 9 * norm * (N_ser + 1) ** 3 / 2**N_ser
    return down_u(s3_lo - err), up_u(s3_hi + err), down_u(s5_lo - err), up_u(s5_hi + err)


# ---------------------------------------------------------------------------
# 5. Pure-integer Period-1 Even-Only Poisson-Bromwich B_7..B_15
# ---------------------------------------------------------------------------
def _logsmall(n, d):
    assert d <= n <= 2 * d
    x, y = n - d, n + d
    return 2 * sum((I_PB * x**j) // (j * y**j) for j in range(1, 134, 2))


LOG2_PB = _logsmall(2, 1)


def _log_pb(n):
    k = n.bit_length() - 1
    return k * LOG2_PB + _logsmall(n, 2**k)


def _atansmall(x, y):
    assert 0 <= 2 * x <= y
    return sum((-1) ** j * (I_PB * x ** (2 * j + 1) // ((2 * j + 1) * y ** (2 * j + 1))) for j in range(105))


def _arg_pb(b):
    if b > 4:
        return PI_INT // 2 - _atansmall(2, b)
    if b > 1:
        return PI_INT // 4 + _atansmall(b - 2, b + 2)
    return _atansmall(b, 2)


def _entry_pb(b, kind):
    if kind == 1:
        real = (_log_pb(4 + b * b) - 2 * LOG2_PB) // 2
        im = _arg_pb(b)
        return (2 * real - b * im) * L_PB // (2 * I_PB), (b * real + 2 * im) * L_PB // (2 * I_PB)
    r = isqrt((9 + b * b) * I_PB**2)
    return isqrt((r + 3 * I_PB) * L_PB**2 // I_PB), isqrt((r - 3 * I_PB) * L_PB**2 // I_PB)


def expup(x):
    return sum(x**i / factorial(i) for i in range(44)) + 2 * x**44 / factorial(44)


def precompute_pb_tables(N_pb=48, D_pb=48, R_pb=32):
    H = N_pb + D_pb + R_pb
    vals1 = [_entry_pb(b, 1) for b in range(2 * (H + N_pb) + 1)]
    vals2 = [_entry_pb(b, 2) for b in range(2 * (H + N_pb) + 1)]
    out = {}
    for kind, vals in ((1, vals1), (2, vals2)):
        rows = []
        for n in range(H + 1):
            t = (1 if n == 0 else 2 * (-1) ** n) * sum(comb(R_pb, j) for j in range(max(n - N_pb - D_pb, 0), R_pb + 1))
            v = []
            for j in range(2 * N_pb + 1):
                b1 = 2 * n + j
                b2 = 2 * n - j
                x, y = vals[abs(b1)]
                if b1 < 0:
                    y = -y
                r, s = vals[abs(b2)]
                if b2 < 0:
                    s = -s
                v.append((x + r, y + s))
            rows.append((t, v))
        out[kind] = rows
    return out


def b_even_iv(kb, ka, cs, ds, m, order):
    """Exact rational interval [lo, hi] for even harmonic b_{2m} (b_{2m-1} == 0),
    using the exact algebraically cancelled O(m^-(order+2)) formula (no cancellation!)."""
    s = (-1) ** m
    L2_lo, L2_hi = LQ_LO**2, LQ_HI**2
    P2_lo, P2_hi = (PI_LO * m) ** 2, (PI_HI * m) ** 2
    lo_tot, hi_tot = F(0), F(0)

    def add_term(coeff_q, k):
        nonlocal lo_tot, hi_tot
        if coeff_q == 0:
            return
        Ak_lo, Ak_hi = (k * k) * L2_lo, (k * k) * L2_hi
        # Positive rational factor f = Ak^p / (m * P2^{p-1} * (Ak + P2)) where p = (order+1)//2
        p = (order + 1) // 2
        f_lo = (Ak_lo**p) / (m * (P2_hi ** (p - 1)) * (Ak_hi + P2_hi))
        f_hi = (Ak_hi**p) / (m * (P2_lo ** (p - 1)) * (Ak_lo + P2_lo))
        if coeff_q > 0:
            lo_tot += coeff_q * f_lo
            hi_tot += coeff_q * f_hi
        else:
            lo_tot += coeff_q * f_hi
            hi_tot += coeff_q * f_lo

    sgn_c = -1 if order in (1, 5) else 1
    sgn_d = 1 if order in (1, 5) else -1
    for c, k in zip(cs, kb):
        add_term(sgn_c * c * (1 - s * ch_q(k)), k)
    for d, k in zip(ds, ka):
        add_term(sgn_d * s * d * sh_q(k), k)
    assert lo_tot <= hi_tot
    return lo_tot, hi_tot


def cert_band_even(kb, ka, cs, ds, order, pb_tables, N_pb=48, D_pb=48, R_pb=32):
    H = N_pb + D_pb + R_pb
    M_pb = N_pb // 2
    b_ivs = [None] + [b_even_iv(kb, ka, cs, ds, m, order) for m in range(1, M_pb + 1)]
    b_mid = [F(0)] + [(lo + hi) / 2 for lo, hi in b_ivs[1:]]
    b_rad_max = max((hi - lo) / 2 for lo, hi in b_ivs[1:])
    b_abs_max = max(max(abs(lo), abs(hi)) for lo, hi in b_ivs[1:])
    assert b_rad_max < F(1, 10**40)
    z_bound = 8 * (N_pb // 2) + 20
    assert z_bound <= 1000
    # Scaled integers for even indices 2*m
    B_scaled = [0] + [int(b_mid[m] * L_PB) for m in range(1, M_pb + 1)]
    # Effective |b_mid - B_scaled/L_PB| <= 1/L_PB, so total |b_exact - B_scaled/L_PB| <= b_rad_max + 1/L_PB
    delta_b = b_rad_max + F(1, L_PB)
    # Build ONLY even-index pairs (2*m1, 2*m2)! (4x faster!)
    keys = [(2 * (m1 - m2), 2 * (m1 + m2), B_scaled[m1] * B_scaled[m2] * (1 if m1 == m2 else 2))
            for m1 in range(1, M_pb + 1) for m2 in range(1, m1 + 1)]

    acc = {7: 0, 9: 0, 11: 0, 13: 0, 15: 0}
    for kind in (1, 2):
        for t, v in pb_tables[kind]:
            acc7 = acc9 = acc11 = acc13 = acc15 = 0
            for i_idx, j_idx, w in keys:
                a_r, b_i = v[i_idx]
                x, y = v[j_idx]
                if kind == 1:
                    x, y = a_r - x, b_i - y
                else:
                    x, y = x - a_r, y - b_i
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
                    acc7 += w * s
                else:
                    v9 = h * s - m * r
                    v11 = h * v9 - m * s
                    v13 = h * v11 - m * v9
                    v15 = h * v13 - m * v11
                    acc9 += w * v9
                    acc11 += w * v11
                    acc13 += w * v13
                    acc15 += w * v15
            if kind == 1:
                acc[7] += t * acc7
            else:
                acc[9] += t * acc9
                acc[11] += t * acc11
                acc[13] += t * acc13
                acc[15] += t * acc15

    charges = {}
    for k in (7, 9, 11, 13, 15):
        a = F(1) if k == 7 else F(3, 2)
        m_half = (k - 1) // 2
        iw = F(1, factorial(k - 1)) if k == 7 else (2 * PI_HI) ** m_half / prod(range(1, k, 2))
        T_val = F(acc[k], L_PB ** (k + 2) * 2**R_pb)
        assert T_val > 0
        # Rounding error bound for BOTH Z_n rounding (<=10/L_PB) AND b_{2m} interval+rounding (<=delta_b)
        err_Z = (2 * H + 1) * (M_pb**2) * k * F(10, L_PB) * (b_abs_max**2) * (z_bound ** (k - 1))
        err_B = (2 * H + 1) * (M_pb**2) * (2 * b_abs_max * delta_b + delta_b**2) * (z_bound**k)
        W_sum = sum(max(abs(lo), abs(hi)) * (F(m) ** k) for m, (lo, hi) in enumerate(b_ivs[1:], 1))
        tail = 2 * (W_sum**2) * ((4 if k == 7 else 2) ** k) * prod(a * k + r for r in range(R_pb)) / (2**R_pb)
        power = a * k + R_pb - 1
        tail /= power * (D_pb ** (power.numerator // power.denominator))
        fac = expup(PI_HI * a) * (PI_HI ** (k - 2)) * iw / (2 * factorial(k) ** 2)
        tot = fac * (T_val + err_Z + err_B + tail)
        root_val = isqrt(tot.numerator * (UNIT**2) // tot.denominator) + 1
        charges[k] = F(root_val, UNIT)
    return charges


# ---------------------------------------------------------------------------
# 6. Pure-integer Volterra mid-samples + exact O(m^-(order+2)) Laplace tail
# ---------------------------------------------------------------------------
S_VOLT = 10**25


def _sinhi(x):
    return sum((-1) ** j * x ** (2 * j + 1) / factorial(2 * j + 1) for j in range(11))


def precompute_volterra(M_v=16, U_v=120, K_v=65):
    P_v = F(31415926, 10**7)
    Q_v = F(31415927, 10**7)
    assert P_v < PI_LO < PI_HI < Q_v
    z = [F(2) if 2 * i == M_v else 2 * _sinhi(Q_v * F(min(i, M_v - i), M_v)) for i in range(M_v)]
    c = 1 / (1 - Q_v**2 / (6 * M_v**2))
    upv = lambda q: ceil_f(q * S_VOLT)
    left = [upv(c * c * (2 * z[i] + z[i - 1]) / (6 * M_v)) for i in range(M_v)]
    right = [upv(c * c * (z[i - 1] + 2 * z[i]) / (6 * M_v)) for i in range(M_v)]
    Z = [upv(u) for u in z]
    Ntot = M_v * U_v
    v = [0] + [-((-Z[i % M_v] * M_v) // i) for i in range(1, Ntot + 1)]
    rows = {}
    for k in range(2, K_v + 1):
        p0 = upv((2 * Q_v) ** (k - 1) / (M_v ** (k - 2) * factorial(k - 1) * factorial(k - 2)))
        vl = [p0] + [0] * (M_v - 1)
        vr = [p0] + [0] * (M_v - 1)
        w = [0]
        for i in range(1, Ntot + 1):
            val = 0
            r = i % M_v
            for j in range(M_v):
                val += left[r - j] * vl[j] + right[r - j] * vr[j]
            w.append(-((-M_v * val) // (i * S_VOLT)))
            if i < Ntot:
                add = max(0, -((v[i] - v[i + 1]) // (4 * i)))
                vl[r] += v[i] + add
                vr[r] += v[i + 1] + add
        v = w
        if k >= 7 and k % 2 == 1:
            rows[k] = [v[i] for i in range(M_v // 2, Ntot + 1, M_v // 2)]
    assert sum(F(48, 10) ** i / factorial(i) for i in range(36)) > U_v
    assert 2 * Q_v + (4 / P_v) * F(58, 10) < 14
    return rows, P_v, 14


def cert_samples_and_far(kb, ka, cs, ds, order, volt_rows, P_v, A_cap, N_pb=48, U_v=120, K_v=65):
    upv = lambda q: ceil_f(q * S_VOLT)
    # Only even indices i = 2*m are nonzero (odd i have b_i == 0!)
    w_raw = [F(0)] * (2 * U_v)
    w_u = [0] * (2 * U_v)
    for m in range(1, U_v + 1):
        lo, hi = b_even_iv(kb, ka, cs, ds, m, order)
        b_ub = max(abs(lo), abs(hi))
        idx = 2 * m - 1
        w_raw[idx] = b_ub / P_v
        w_u[idx] = upv(w_raw[idx] * F(m))

    mid = F(0)
    for k, vec in volt_rows.items():
        j0 = N_pb if k <= 15 else 0
        mid += F(sum(w * x for w, x in zip(w_u[j0:], vec[j0:])), S_VOLT * S_VOLT)
    omitted = 2 * F(A_cap**K_v, factorial(K_v)) / (1 - F(A_cap, K_v + 1)) * sum(upv(w) for w in w_raw) / S_VOLT

    # Exact infinite sample tail for i > 2*U_v (u = i/2 > U_v):
    # For odd i: b_i == 0. For even i = 2*m (u = m > U_v):
    #   |b_{2m}| <= C_p / (PI_LO^{2p} * m^{2p+1})  where p = (order+1)//2 in {1, 2, 3}.
    # Thus |b_{2m}| <= C_eff / (4 * u^3) with C_eff = 4 * C_p / (PI_LO^{2p} * U_v^{2p-2})!
    p = (order + 1) // 2
    L2_hi = LQ_HI**2
    C_p = (sum(abs(c) * ((k * k * L2_hi) ** p) * (1 + ch_q(k)) for c, k in zip(cs, kb)) +
           sum(abs(d) * ((k * k * L2_hi) ** p) * sh_q(k) for d, k in zip(ds, ka)))
    C_eff = 4 * C_p / ((PI_LO ** (2 * p)) * (U_v ** (2 * p - 2)))

    s_lap = F(5, 4 * U_v)
    assert s_lap <= F(1, 60)
    lo_x, hi_x = 0, 10**6
    rhs_x = s_lap**363
    while lo_x < hi_x:
        mid_x = (lo_x + hi_x) // 2
        if F(mid_x, 10**6) ** 500 >= rhs_x:
            hi_x = mid_x
        else:
            lo_x = mid_x + 1
    x_lap = F(lo_x, 10**6)
    assert x_lap > 0 and x_lap**500 >= rhs_x
    far = (C_eff / (4 * S2_LO)) * ((1 + F(1, 4 * U_v)) ** 3) * F(96, 10) * x_lap * (F(500, 363) + F(36, 25))
    return up_u(mid), up_u(omitted), up_u(far), rat(x_lap)


# ---------------------------------------------------------------------------
# 7. Run all three Real-Axis Widder Exponential Tent arms and certify!
# ---------------------------------------------------------------------------
def run_all():
    t0 = time.time()
    verify_cells5()
    N_pb, D_pb, R_pb = 48, 48, 32
    U_v, K_v = 120, 65
    pb_tables = precompute_pb_tables(N_pb, D_pb, R_pb)
    volt_rows, P_v, A_cap = precompute_volterra(16, U_v, K_v)
    print(f"Precomp PB(N={N_pb}, even-only) + Volterra(U={U_v}) done in {int(time.time() - t0)}s", flush=True)

    arms_spec = [
        dict(
            name="arm1_3modes_2exps_C3",
            kb=[3, 5], ka=[3, 5], order=3,
            cs=[F(-14400, 2807), F(5184, 2807)],
            ds=[F(1418625, 373331), F(-10214100, 6515047)],
            N3=96, D3=32, N5=20,
            claim_M=F(442, 100), red_flag="--red-m1", red_M=F(445, 100),
        ),
        dict(
            name="arm2_4modes_3exps_C3",
            kb=[3, 5], ka=[1, 3, 5], order=3,
            cs=[F(-14400, 2807), F(5184, 2807)],
            ds=[F(-14, 1), F(3540717, 373331), F(-76535604, 32575235)],
            N3=96, D3=32, N5=20,
            claim_M=F(196, 10), red_flag="--red-m2", red_M=F(198, 10),
        ),
        dict(
            name="arm3_5modes_3exps_C3",
            kb=[1, 3, 5], ka=[1, 3, 5], order=3,
            cs=[F(747, 4), F(-1178843, 33684), F(14397, 2807)],
            ds=[F(-673, 20), F(414648707, 22399860), F(-631874157, 162876175)],
            N3=96, D3=32, N5=20,
            claim_M=F(213, 1), red_flag="--red-m3", red_M=F(215, 1),
        ),
        dict(
            name="arm4_9modes_5exps_C5",
            kb=[1, 2, 3, 4, 5], ka=[1, 2, 3, 4, 5], order=5,
            cs=[F(67235883, 500), F(-10276587, 125), F(11972952749, 349625),
                F(-24333012327, 2797000), F(1419074253, 1398500)],
            ds=[F(-15070109, 500), F(150718881871414, 4295143125), F(-5085769, 250),
                F(996785928665407, 158715765000), F(-1407744847502113, 1704107212500)],
            N3=96, D3=32, N5=24,
            claim_M=F(10000, 1), red_flag="--red-m4", red_M=F(15000, 1),
        ),
    ]

    red_c5 = "--red-c5" in sys.argv
    any_red = red_c5 or any(spec["red_flag"] in sys.argv for spec in arms_spec)
    results = {}
    for spec in arms_spec:
        if any_red and not (spec["red_flag"] in sys.argv or (red_c5 and spec["name"] == "arm2_4modes_3exps_C3")):
            continue
        ta = time.time()
        kb, ka, cs, ds, order = spec["kb"], spec["ka"], spec["cs"], spec["ds"], spec["order"]
        verify_arm_constraints(kb, ka, cs, ds, order)

        # Exact g(0) == 1 identically!
        g0_exact = sum(c * (ch_q(k) - 1) for c, k in zip(cs, kb)) + sum(d * sh_q(k) for d, k in zip(ds, ka))
        assert g0_exact == 1

        # Exact E_odd = log(3/2) * (sum c_j k_j sh_q(k_j) + sum d_r m_r ch_q(m_r))
        E_coef = sum(c * k * sh_q(k) for c, k in zip(cs, kb)) + sum(d * k * ch_q(k) for d, k in zip(ds, ka))
        assert E_coef > 0
        E_lo = down_u(E_coef * LQ_LO)
        E_hi = up_u(E_coef * LQ_HI)
        assert E_lo > 0

        c3_ub, c3_meta = cert_C3(kb, ka, cs, ds, N=spec["N3"], D=spec["D3"])
        c5_ub, c5_meta = cert_C5(kb, ka, cs, ds, N=spec["N5"], red_halve=(red_c5 and spec["name"] == "arm2_4modes_3exps_C3"))
        s3_lo, s3_hi, s5_lo, s5_hi = cert_signed(kb, ka, cs, ds, K=52, N_ser=88)
        s7_ub = up_u(E_hi - g0_exact - s3_lo - s5_lo)

        pb_charges = cert_band_even(kb, ka, cs, ds, order, pb_tables, N_pb=N_pb, D_pb=D_pb, R_pb=R_pb)
        mid_ub, om_ub, far_ub, x_lap = cert_samples_and_far(kb, ka, cs, ds, order, volt_rows, P_v, A_cap, N_pb=N_pb, U_v=U_v, K_v=K_v)
        B7_ub = sum(pb_charges.values()) + mid_ub + om_ub + far_ub
        C_tot = c3_ub + c5_ub + (B7_ub + s7_ub) / 2
        assert C_tot > 0
        ratio = E_lo / C_tot
        surplus_m4 = E_lo - 4 * C_tot
        assert surplus_m4 > 0
        prime_floor_m4 = surplus_m4  # since g(0) == 1 identically!
        selberg_tol = surplus_m4 / E_lo  # 1 - 4*C_tot/E_lo

        print(f"{spec['name']} ({int(time.time() - ta)}s): E_lo={fmt_dec(E_lo, 8)}, "
              f"C3={fmt_dec(c3_ub, 8)}, C5={fmt_dec(c5_ub, 8)}, S7={fmt_dec(s7_ub, 8)}, "
              f"B7={fmt_dec(B7_ub, 8)} (mid={fmt_dec(mid_ub, 8)}, far={fmt_dec(far_ub, 8)}) "
              f"==> M_crit={fmt_dec(ratio, 4)}, P_floor(M=4)={fmt_dec(prime_floor_m4, 6)}, "
              f"Selberg_gap={fmt_dec(100 * (1 - selberg_tol), 4)}%", flush=True)

        assert ratio > spec["claim_M"], f"{spec['name']} ratio {fmt_dec(ratio)} <= claim {fmt_dec(spec['claim_M'])}"
        if spec["red_flag"] in sys.argv:
            assert ratio > spec["red_M"], f"RED CONTROL FIRED: {spec['name']} ratio {fmt_dec(ratio)} <= {fmt_dec(spec['red_M'])}"

        results[spec["name"]] = dict(
            q_base=rat(Q_BASE),
            kb=kb, ka=ka, order=order,
            cs=[rat(c) for c in cs],
            ds=[rat(d) for d in ds],
            g0_exact=rat(g0_exact),
            E_coef=rat(E_coef),
            E_lo=rat(E_lo), E_hi=rat(E_hi),
            C3_ub=rat(c3_ub), C3_meta=c3_meta,
            C5_ub=rat(c5_ub), C5_meta=c5_meta,
            S3_lo=rat(s3_lo), S3_hi=rat(s3_hi),
            S5_lo=rat(s5_lo), S5_hi=rat(s5_hi),
            S7_ub=rat(s7_ub),
            PB_charges={str(k): rat(v) for k, v in pb_charges.items()},
            mid_ub=rat(mid_ub), omitted_ub=rat(om_ub), far_ub=rat(far_ub), x_lap=x_lap,
            B7_ub=rat(B7_ub),
            C_tot_ub=rat(C_tot),
            M_crit_lb=rat(ratio),
            surplus_at_M4_lb=rat(surplus_m4),
            prime_floor_at_M4_lb=rat(prime_floor_m4),
            selberg_tol_lb=rat(selberg_tol),
        )

    if red_c5:
        raise RuntimeError("red-c5 control did not fire")

    doc = dict(
        schema="r31_widder_exponential_tent_v1",
        params=dict(q_base=rat(Q_BASE), N_pb=N_pb, D_pb=D_pb, R_pb=R_pb, U_v=U_v, K_v=K_v, UNIT=UNIT),
        log_q_lo=rat(LQ_LO_S),
        log_q_hi=rat(LQ_HI_S),
        arms=results,
    )
    path = Path(__file__).resolve().with_suffix(".json")
    if "--write" in sys.argv:
        path.write_text(json.dumps(doc, indent=1) + "\n")
    if path.exists():
        assert doc == json.loads(path.read_text())
    print(f"PASS ALL 4 ARMS in {int(time.time() - t0)}s")


if __name__ == "__main__":
    run_all()
