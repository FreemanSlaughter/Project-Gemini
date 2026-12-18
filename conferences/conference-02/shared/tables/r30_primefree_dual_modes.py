"""Zero-float pure-int/Fraction certification of prime-free dual-sector parity breaking
(R_f + S_{2m}, zero Type II, zero roughness cutoff, exact C^3 O(i^-5) harmonic decay).

Certifies three arms of increasing prime-free mode count (all observables vanish
identically on primes: R_f(p) = 0 and S_{2m}(p) = 0):
  Arm 1 (4 prime-free modes: R1,R3,R5,S2):       c=[2,-3,1],            beta=[383/200]
  Arm 2 (5 prime-free modes: R1,R3,R5,R7,S2):    c=[300,-402,70,32],    beta=[1332/5]
  Arm 3 (6 prime-free modes: R1,R3,R5,R7,S2,S4): c=[600,-903,305,-2],   beta=[5169/10,-43]

Usage:
  python3 -I r30_primefree_dual_modes.py            # verify JSON matches exact replay
  python3 -I r30_primefree_dual_modes.py --write    # regenerate JSON and verify
  python3 -I r30_primefree_dual_modes.py --red-m1   # failing control: Arm 1 > 4.72
  python3 -I r30_primefree_dual_modes.py --red-m2   # failing control: Arm 2 > 25.30
  python3 -I r30_primefree_dual_modes.py --red-m3   # failing control: Arm 3 > 179.0
  python3 -I r30_primefree_dual_modes.py --red-c5   # failing control: halved C5 majorant
"""
from fractions import Fraction as F
from math import comb, factorial, isqrt, lcm, prod
from itertools import combinations, permutations
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
import hashlib
import json
import sys
import time

assert __debug__

UNIT = 10**8
S_BERN = 10**10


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


# ---------------------------------------------------------------------------
# 1. Exact rational brackets for pi and sqrt(2) (Machin + isqrt)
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

SCALE_S = 10**30
PI_LO_S = F(int(PI_LO * SCALE_S), SCALE_S)
PI_HI_S = PI_LO_S + F(1, SCALE_S)
assert PI_LO_S <= PI_LO < PI_HI <= PI_HI_S

S2_LO = F(isqrt(2 * SCALE_S**2), SCALE_S)
S2_HI = S2_LO + F(1, SCALE_S)
assert S2_LO**2 < 2 < S2_HI**2


def mul_iv(x, y):
    z = [u * v for u in x for v in y]
    return min(z), max(z)


# ---------------------------------------------------------------------------
# 2. Exact C_3^+ (2-triangle Bernstein majorant, N=96, D=32)
# ---------------------------------------------------------------------------
@lru_cache(None)
def idx_tuple(n, r):
    if r == 1:
        return [(n,)]
    return [(j,) + z for j in range(n + 1) for z in idx_tuple(n - j, r - 1)]


def cert_C3(c_pouly, beta_even, N=96, D=32):
    L = 2
    W = 10**60
    T = []
    for j in range(1, D + 1):
        if j % 2 == 0:
            coef = F((-1) ** (j // 2) * sum(co * (2 * i + 1) ** j for i, co in enumerate(c_pouly)),
                     factorial(j) * comb(N, j) * (4 * L) ** j)
            lo, hi = sorted([coef * PI_LO_S**j, coef * PI_HI_S**j])
        else:
            coef = F((-1) ** ((j - 1) // 2) * sum(2 * bm * (m + 1) ** j for m, bm in enumerate(beta_even)),
                     factorial(j) * comb(N, j) * L**j)
            lo, hi = sorted([coef * PI_LO_S ** (j - 1), coef * PI_HI_S ** (j - 1)])
        T.append((lo.numerator * W // lo.denominator, -((-hi.numerator * W) // hi.denominator)))

    def solve_tri(V):
        terms = [(1, (2, 2, 2))]
        den = {(0, 0, 0): 1}
        for v in zip(*V):
            z = tuple(2 - 2 * i for i in v)
            assert min(z) >= 0 or max(z) <= 0
            terms.append((1 if min(z) < 0 else -1, tuple(map(abs, z))))
            new = {}
            for k, d in den.items():
                for i, r in enumerate(v):
                    if r:
                        a = k[:i] + (k[i] + 1,) + k[i + 1:]
                        new[a] = new.get(a, 0) + r * d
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
            for k, d in den.items():
                a = tuple(r + t for r, t in zip(b, k))
                if a in req:
                    covers[a].append((i, d * prod(factorial(r) // factorial(t) for r, t in zip(a, b))))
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
        return F(sum(out), len(out) * S_BERN), len(req)

    bA, nA = solve_tri([(1, 1, 0), (1, 0, 1), (0, 1, 1)])
    bB, nB = solve_tri([(2, 0, 0), (1, 1, 0), (1, 0, 1)])
    errP = sum(abs(co) * (F(11, 14) * (2 * i + 1)) ** (D + 2) for i, co in enumerate(c_pouly)) / (3 * factorial(D - 1))
    errE = sum(2 * abs(bm) * F(22, 7) ** D * (m + 1) ** (D + 1) for m, bm in enumerate(beta_even)) / (3 * factorial(D - 2))
    ub = (bA + 3 * bB) / 4 + errP + errE
    return up_u(ub), dict(N=N, D=D, active_A=nA, active_B=nB, err=rat(up_u(errP + errE)), upper=rat(up_u(ub)))


# ---------------------------------------------------------------------------
# 3. Exact C_5^+ (7-cell simplex Bernstein majorant, adapted from r28_c5.py)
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


def cert_C5(c_pouly, beta_even, N=28, red_halve=False):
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
                q = F((-1) ** (j // 2) * sum(co * (2 * i + 1) ** j for i, co in enumerate(c_pouly)),
                      fa[j] * comb(N, j) * (4 * L) ** j) * S2 * LN
                l, r = sorted([q * PI_LO_S**j, q * PI_HI_S**j])
            else:
                q = F((-1) ** ((j - 1) // 2) * sum(2 * bm * (m + 1) ** j for m, bm in enumerate(beta_even)),
                      fa[j] * comb(N, j) * L**j) * S2 * LN
                l, r = sorted([q * PI_LO_S ** (j - 1), q * PI_HI_S ** (j - 1)])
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

    errP = sum(abs(co) * (F(11, 14) * (2 * i + 1)) ** (N + 2) for i, co in enumerate(c_pouly)) / (180 * factorial(N - 3))
    errE = sum(2 * abs(bm) * F(22, 7) ** N * (m + 1) ** (N + 1) for m, bm in enumerate(beta_even)) / (180 * factorial(N - 4))
    ub = total + errP + errE
    return up_u(ub), dict(N=N, active_cells=cell_counts, poly=rat(up_u(total)), err=rat(up_u(errP + errE)), upper=rat(up_u(ub)))


# ---------------------------------------------------------------------------
# 4. Exact signed Mellin integrals S_3, S_5 (pure Fraction, fixed even-sine sign!)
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


def cert_signed(c_pouly, beta_even, K=52, N_ser=84):
    cos_tab = [1, 1, -1, -1, -1, -1, 1, 1]
    us, vs = _mellin_uv(K, N_ser)

    def coeff_iv(j):
        aP = F(sum(co * (2 * i + 1) ** j * cos_tab[(2 * i + 1 - 2 * j) % 8] for i, co in enumerate(c_pouly)),
               2 ** (j + 1) * factorial(j))
        ivP = mul_iv((S2_LO * PI_LO_S**j, S2_HI * PI_HI_S**j), (aP, aP))
        if j % 2 == 1 and beta_even:
            # sin(2 pi (m+1) (1/2 - x)) = (-1)^m sin(2 pi (m+1) x)
            # Taylor x^j coeff: (-1)^{m + (j-1)//2} * (2 bm / pi) * (2 pi (m+1))^j / j!
            aE = sum(F((-1) ** (m + (j - 1) // 2) * 2 * bm * (2 * (m + 1)) ** j, factorial(j))
                     for m, bm in enumerate(beta_even))
            ivE = mul_iv((PI_LO_S ** (j - 1), PI_HI_S ** (j - 1)), (aE, aE))
            return ivP[0] + ivE[0], ivP[1] + ivE[1]
        return ivP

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

    UP = sum(abs(co) * (F(11, 7) * (2 * i + 1)) ** (K + 1) for i, co in enumerate(c_pouly)) / (2**K * factorial(K + 1))
    UE = sum(2 * abs(bm) * (2 * (m + 1)) ** (K + 1) * F(22, 7) ** K for m, bm in enumerate(beta_even)) / (2**K * factorial(K + 1))
    assert F(N_ser + 2, N_ser + 1) ** 3 / 2 < F(2, 3)
    err = 3 * (UP + UE) + 9 * norm * (N_ser + 1) ** 3 / 2**N_ser
    return down_u(s3_lo - err), up_u(s3_hi + err), down_u(s5_lo - err), up_u(s5_hi + err)


# ---------------------------------------------------------------------------
# 5. Pure-integer Poisson-Bromwich B_7..B_15 (reuses exact r28_band.py engine!)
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
    # Precompute v-arrays per (kind, n) and t-weights once for all 3 arms!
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


def b_harm(c_pouly, beta_even, i):
    val = sum(F(co * 4 * i, 4 * i * i - (2 * j + 1) ** 2) for j, co in enumerate(c_pouly))
    if i % 2 == 0 and (i // 2) <= len(beta_even):
        val += beta_even[i // 2 - 1]
    return val


def cert_band(c_pouly, beta_even, pb_tables, N_pb=48, D_pb=48, R_pb=32):
    H = N_pb + D_pb + R_pb
    b_exact = [F(0)] + [b_harm(c_pouly, beta_even, i) for i in range(1, N_pb + 1)]
    b_max_int = int(max(abs(x) for x in b_exact)) + 2
    assert all(abs(x) < b_max_int for x in b_exact[1:])
    z_bound = 8 * (N_pb // 2) + 20
    assert z_bound <= 1000
    B_scaled = [0] + [int(b_exact[i] * L_PB) for i in range(1, N_pb + 1)]
    keys = [(i - j, i + j, B_scaled[i] * B_scaled[j] * (1 if i == j else 2))
            for i in range(1, N_pb + 1) for j in range(1, i + 1)]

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
        # Rounding error bound: each Z_n entry error <= 10/L_PB, |Z_n| < z_bound, |b_i| < b_max_int
        err = (2 * H + 1) * (N_pb**2) * (k + 2) * F(10, L_PB) * (b_max_int**2) * (z_bound ** (k - 1))
        W_sum = sum(abs(b_exact[i]) * F(i, 2) ** k for i in range(1, N_pb + 1))
        tail = 2 * (W_sum**2) * ((4 if k == 7 else 2) ** k) * prod(a * k + r for r in range(R_pb)) / (2**R_pb)
        power = a * k + R_pb - 1
        tail /= power * (D_pb ** (power.numerator // power.denominator))
        fac = expup(PI_HI * a) * (PI_HI ** (k - 2)) * iw / (2 * factorial(k) ** 2)
        tot = fac * (T_val + err + tail)
        root_val = isqrt(tot.numerator * (UNIT**2) // tot.denominator) + 1
        charges[k] = F(root_val, UNIT)
    return charges


# ---------------------------------------------------------------------------
# 6. Pure-integer Volterra mid-samples + O(i^-5) Laplace infinite tail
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
    # Verify A_int bound: log(120) < 4.80 => 2*pi + (4/pi)*(1 + 4.80) < 13.7 < 14
    assert sum(F(48, 10) ** i / factorial(i) for i in range(36)) > U_v
    assert 2 * Q_v + (4 / P_v) * F(58, 10) < 14
    return rows, P_v, 14


def cert_samples_and_far(c_pouly, beta_even, volt_rows, P_v, A_cap, N_pb=48, U_v=120, K_v=65):
    upv = lambda q: ceil_f(q * S_VOLT)
    w_raw = [abs(b_harm(c_pouly, beta_even, n)) / P_v for n in range(1, 2 * U_v + 1)]
    w_u = [upv(w_raw[n - 1] * F(n, 2)) for n in range(1, 2 * U_v + 1)]
    mid = F(0)
    for k, vec in volt_rows.items():
        j0 = N_pb if k <= 15 else 0
        mid += F(sum(w * x for w, x in zip(w_u[j0:], vec[j0:])), S_VOLT * S_VOLT)
    omitted = 2 * F(A_cap**K_v, factorial(K_v)) / (1 - F(A_cap, K_v + 1)) * sum(upv(w) for w in w_raw) / S_VOLT
    # Exact O(i^-5) infinite sample tail for u = i/2 > U_v (since sum c_j = 0 AND sum c_j f_j^2 = 0!)
    assert sum(c_pouly) == 0
    assert sum(co * (2 * j + 1) ** 2 for j, co in enumerate(c_pouly)) == 0
    assert 2 * U_v >= 2 * len(beta_even)
    f_max = 2 * len(c_pouly) - 1
    denom_min = 1 - F(f_max**2, 16 * U_v**2)
    assert denom_min > 0
    m4_sum = sum(abs(co) * (2 * j + 1) ** 4 for j, co in enumerate(c_pouly))
    # |b_i| = |1/(512 u^5) * sum c_j f_j^4 / (1 - f_j^2/(16 u^2))| <= C4_eff / (4 u^3)
    C4_eff = F(m4_sum, 128 * U_v**2) / denom_min
    # Laplace parameter s = 5 / (4 U_v) <= 1/60 (exact condition in app-b-discrete.tex!)
    s_lap = F(5, 4 * U_v)
    assert s_lap <= F(1, 60)
    # Find least multiple of 10^-6 with x^500 >= s_lap^363
    # Binary search in exact integer arithmetic!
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
    far = (C4_eff / (4 * S2_LO)) * ((1 + F(1, 4 * U_v)) ** 3) * F(96, 10) * x_lap * (F(500, 363) + F(36, 25))
    return up_u(mid), up_u(omitted), up_u(far), rat(x_lap)


# ---------------------------------------------------------------------------
# 7. Run all three prime-free arms and certify!
# ---------------------------------------------------------------------------
def run_all():
    t0 = time.time()
    verify_cells5()
    N_pb, D_pb, R_pb = 48, 48, 32
    U_v, K_v = 120, 65
    pb_tables = precompute_pb_tables(N_pb, D_pb, R_pb)
    volt_rows, P_v, A_cap = precompute_volterra(16, U_v, K_v)
    print(f"Precomp PB(N={N_pb}) + Volterra(U={U_v}) done in {int(time.time() - t0)}s", flush=True)

    arms_spec = [
        dict(name="arm1_4modes_R135_S2",
             c=[2, -3, 1], beta=[F(383, 200)],
             N3=96, D3=32, N5=24,
             claim_M=F(471, 100), red_flag="--red-m1", red_M=F(472, 100)),
        dict(name="arm2_5modes_R1357_S2",
             c=[300, -402, 70, 32], beta=[F(1332, 5)],
             N3=96, D3=32, N5=26,
             claim_M=F(2525, 100), red_flag="--red-m2", red_M=F(2530, 100)),
        dict(name="arm3_6modes_R1357_S24",
             c=[600, -903, 305, -2], beta=[F(5169, 10), F(-43)],
             N3=96, D3=32, N5=30,
             claim_M=F(1789, 10), red_flag="--red-m3", red_M=F(1790, 10)),
    ]

    red_c5 = "--red-c5" in sys.argv
    any_red = red_c5 or any(spec["red_flag"] in sys.argv for spec in arms_spec)
    results = {}
    for spec in arms_spec:
        if any_red and not (spec["red_flag"] in sys.argv or (red_c5 and spec["name"] == "arm1_4modes_R135_S2")):
            continue
        ta = time.time()
        cp, be = spec["c"], spec["beta"]
        # Exact C^3 checks!
        assert sum(cp) == 0
        assert sum(co * (2 * i + 1) ** 2 for i, co in enumerate(cp)) == 0
        # Exact prime-free checks (g_E(0) = 0; R_f(p) = 0; S_{2m}(p) = 0):
        g0_coef = sum(co * ([1, -1, -1, 1][i % 4]) for i, co in enumerate(cp))
        assert g0_coef > 0
        g0_lo = down_u(F(g0_coef) / S2_HI)
        g0_hi = up_u(F(g0_coef) / S2_LO)

        E_P_coef = sum(-co * (2 * i + 1) * ([1, 1, -1, -1][i % 4]) for i, co in enumerate(cp))
        E_P_lo = (F(E_P_coef, 4) * PI_LO / S2_HI) if E_P_coef >= 0 else (F(E_P_coef, 4) * PI_HI / S2_LO)
        E_P_hi = (F(E_P_coef, 4) * PI_HI / S2_LO) if E_P_coef >= 0 else (F(E_P_coef, 4) * PI_LO / S2_HI)
        E_E = sum(bm * 2 * (m + 1) * ((-1) ** (m + 1)) for m, bm in enumerate(be))
        E_lo = down_u(E_P_lo + E_E)
        E_hi = up_u(E_P_hi + E_E)
        assert E_lo > 0

        c3_ub, c3_meta = cert_C3(cp, be, N=spec["N3"], D=spec["D3"])
        c5_ub, c5_meta = cert_C5(cp, be, N=spec["N5"], red_halve=(red_c5 and spec["name"] == "arm1_4modes_R135_S2"))
        s3_lo, s3_hi, s5_lo, s5_hi = cert_signed(cp, be, K=52, N_ser=84)
        s7_ub = up_u(E_hi - g0_lo - s3_lo - s5_lo)

        pb_charges = cert_band(cp, be, pb_tables, N_pb=N_pb, D_pb=D_pb, R_pb=R_pb)
        mid_ub, om_ub, far_ub, x_lap = cert_samples_and_far(cp, be, volt_rows, P_v, A_cap, N_pb=N_pb, U_v=U_v, K_v=K_v)
        B7_ub = sum(pb_charges.values()) + mid_ub + om_ub + far_ub
        C_tot = c3_ub + c5_ub + (B7_ub + s7_ub) / 2
        assert C_tot > 0
        ratio = E_lo / C_tot
        surplus_m4 = E_lo - 4 * C_tot
        assert surplus_m4 > 0
        prime_floor_m4 = surplus_m4 / g0_hi

        print(f"{spec['name']} ({int(time.time() - ta)}s): E_lo={fmt_dec(E_lo)}, g0_hi={fmt_dec(g0_hi)}, "
              f"C3={fmt_dec(c3_ub)}, C5={fmt_dec(c5_ub)}, S7={fmt_dec(s7_ub)}, "
              f"B7={fmt_dec(B7_ub)} (mid={fmt_dec(mid_ub)}, far={fmt_dec(far_ub)}) "
              f"==> M_crit={fmt_dec(ratio)}, P_floor(M=4)={fmt_dec(prime_floor_m4)}", flush=True)

        assert ratio > spec["claim_M"], f"{spec['name']} ratio {fmt_dec(ratio)} <= claim {fmt_dec(spec['claim_M'])}"
        if spec["red_flag"] in sys.argv:
            assert ratio > spec["red_M"], f"RED CONTROL FIRED: {spec['name']} ratio {fmt_dec(ratio)} <= {fmt_dec(spec['red_M'])}"

        results[spec["name"]] = dict(
            c_pouly=cp,
            beta_even=[rat(b) for b in be],
            g0_lo=rat(g0_lo), g0_hi=rat(g0_hi),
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
        )

    if red_c5:
        raise RuntimeError("red-c5 control did not fire")

    doc = dict(
        schema="r30_primefree_dual_modes_v1",
        params=dict(N_pb=N_pb, D_pb=D_pb, R_pb=R_pb, U_v=U_v, K_v=K_v, UNIT=UNIT),
        arms=results,
    )
    path = Path(__file__).resolve().with_suffix(".json")
    if "--write" in sys.argv:
        path.write_text(json.dumps(doc, indent=1) + "\n")
    if path.exists():
        assert doc == json.loads(path.read_text())
    print(f"PASS ALL 3 ARMS in {int(time.time() - t0)}s")


if __name__ == "__main__":
    run_all()
