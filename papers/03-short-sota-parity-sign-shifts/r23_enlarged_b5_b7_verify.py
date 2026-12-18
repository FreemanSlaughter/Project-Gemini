"""Standalone ZERO-FLOAT stdlib-only exact rational verifier for r23_enlarged_b5_b7.json.
Imports ONLY Python standard library (zero numpy, zero scipy, zero floats).
Recomputes from scratch:
  1. Admissibility of every (k+1)-tuple via explicit missing residues mod every prime p <= k+1
  2. Exact Krylov overlap polynomial p and projected tail polynomial S from divided powers
  3. Exact support inequalities 2*max(R) < 1/2, U + L < 1/2, 2*U < 1
  4. Exact degree-36 integer polynomial Buchstab delay recurrence for c_1..c_7
  5. Exact Cauchy-Schwarz lower bounds T, A, B, C, D3 (including Irwin-Hall (1,11,11,1)/24
     cube averages and exact rounding-error buffers for both even and odd k)
  6. Byte-exact agreement with all published green_scaled_1e7, green_gap_1e7 > 0,
     red_scaled_1e7, and red_gap_1e7 < 0!
"""
import json
import sys
from collections import Counter, defaultdict, deque
from fractions import Fraction as Q
from functools import lru_cache
from math import comb, factorial as fac, isqrt, prod
from pathlib import Path


def is_prime(n):
    return n >= 2 and all(n % p for p in range(2, isqrt(n) + 1))


@lru_cache(None)
def parts(n, b):
    if n == 0:
        return [()]
    return [(i,) + q for i in range(1, min(n, b) + 1) for q in parts(n - i, i)]


def orbit(k, p):
    return fac(k) // fac(k - len(p)) // prod(fac(c) for c in Counter(p).values())


@lru_cache(None)
def sub(p):
    if not p:
        return {(): 1}
    out = defaultdict(int)
    for l, v in sub(p[1:]).items():
        for j in range(p[0] + 1):
            key = tuple(sorted(l + (j,), reverse=True)) if j else l
            out[key] += v * comb(p[0], j)
    return out


def transform(k, d, project=False):
    prev = {(): 1}
    rows = []
    for i in range(d + 1):
        cur = {}
        T = [defaultdict(int) for _ in range(i + 1 + int(project))]
        for a in range(i + 1):
            for p in parts(i - a, i - a):
                if len(p) > k:
                    continue
                cnt = Counter(p)
                cnt[0] = k - len(p)
                val = int(i == 0)
                for c, freq in cnt.items():
                    if not freq or a + c == 0:
                        continue
                    rest = p if not c else p[: p.index(c)] + p[p.index(c) + 1 :]
                    val += freq * (
                        prev[rest]
                        + sum(
                            prev[tuple(sorted(rest + (z,), reverse=True))]
                            for z in range(1, a + c)
                        )
                    )
                cur[p] = val
                if project:
                    for c, r in cnt.items():
                        if not r:
                            continue
                        rest = p if not c else p[: p.index(c)] + p[p.index(c) + 1 :]
                        t = val * orbit(k - 1, rest)
                        for l, w in sub(rest).items():
                            T[a + c + 1][l] += w * t
                else:
                    tot = val * orbit(k, p)
                    for l, w in sub(p).items():
                        T[a][l] += w * tot
        prev = cur
        rows.append(T)
    return rows


def krylov_matrix(k, d):
    T = transform(k, d, False)
    D = []
    for i in range(d + 1):
        row = []
        for j in range(d + 1):
            ss = [0] * (i + 1)
            for a, U in enumerate(T[i]):
                for b, V in enumerate(T[j]):
                    dot = (
                        sum(v * (V.get(l, 0) // orbit(k, l)) for l, v in U.items())
                        if len(U) < len(V)
                        else sum(v * (U.get(l, 0) // orbit(k, l)) for l, v in V.items())
                    )
                    for r in range(a + 1):
                        ss[r] += dot * comb(a - r + b, b)
            row.append(ss)
        D.append(row)
    return D


def overlap_poly(k, v, D):
    d = len(v) - 1
    F = fac(k + 2 * d)
    poly = [0] * (d + 1)
    for i, x in enumerate(v):
        for j, y in enumerate(v):
            for r, z in enumerate(D[i][j]):
                w = F // (fac(k + i + j - r) * fac(r)) * x * y * z
                for m in range(r + 1):
                    poly[i - r + m] += w * comb(r, m) * ((-1) ** m)
    return poly


def projected_poly(k, v):
    d = len(v) - 1
    T = transform(k, d, True)
    K = k + 2 * d + 1
    S = [0] * (K + 1)
    for i, x in enumerate(v):
        for j, y in enumerate(v[: i + 1]):
            n = k + i + j + 1
            V = fac(K) // fac(n) * x * y * k * (1 + (i != j))
            for a, U in enumerate(T[i]):
                for b, W in enumerate(T[j]):
                    if not U or not W:
                        continue
                    dot = sum(u * (W.get(l, 0) // orbit(k - 1, l)) for l, u in U.items())
                    z = dot * comb(a + b, b) * V
                    S[0] += z
                    for l in range(a + b + 1, n + 1):
                        S[l] -= z * comb(n, l) * comb(l - 1, a + b) * ((-1) ** (l - a - b - 1))
    return S


def build_buchstab_polys(vmax_int):
    SCALE = 10**22
    DEGREE = 36
    zero = ([0] * (DEGREE + 1), 0)
    init = [([SCALE] + [0] * DEGREE, 0)] + [zero] * 7
    history = deque([init] * 2)
    cells = {2: init, 3: init}
    for i in range(4, 2 * vmax_int + 2):
        row = init[:1]
        for j in range(2, 9):
            if 2 * j > i:
                row.append(zero)
                continue
            rhs, eps = history[0][j - 2]
            prev, err = history[-1][j - 1]
            p = [sum(prev)]
            residual = 0
            for l in range(DEGREE):
                a, b = divmod(rhs[l] - l * p[l], (i - 2) * (l + 1))
                p.append(a)
                residual += b
            residual += abs(DEGREE * p[-1] - rhs[-1])
            err += (eps + residual + i - 3) // (i - 2)
            row.append((p, err))
        history.popleft()
        history.append(row)
        cells[i] = row
    return cells, SCALE


def eval_c_lo(cells, SCALE, j, v_q):
    if v_q < j:
        return Q(0)
    if j == 1:
        return Q(1)
    two_v = 2 * v_q
    ci = two_v.numerator // two_v.denominator
    x = two_v - ci
    p, err = cells[ci][j - 1]
    val = Q(0)
    for coef in reversed(p):
        val = val * x + coef
    res = (val - err) / SCALE
    return res if res > 0 else Q(0)


def sum_c_lo(cells, SCALE, bmax, parity, v_q):
    return sum((eval_c_lo(cells, SCALE, j, v_q) for j in range(1 if parity == 1 else 2, bmax + 1, 2)), Q(0))


def verify_row(rec, cells, SCALE):
    k = rec["k"]
    H = rec["shifts"]
    b0 = rec["b0"]
    invd = rec["inv_delta"]
    m_shift = rec["m_shift"]
    N = rec["N"]
    h = rec["mesh_h"]
    assert h == invd * N and h % 4 == 0 and m_shift + N < h // 4
    assert H == sorted(set(H)) and len(H) == k + 1 and H[0] == 0 and H[-1] == rec["diameter"]
    for p in range(2, k + 2):
        if is_prime(p):
            r = rec["missing_residues"][str(p)]
            assert 0 <= r < p and all(x % p != r for x in H), f"Admissibility fail mod {p}"

    vi = rec["krylov_coeff"]
    deg = len(vi) - 1
    Dmat = krylov_matrix(k, deg + 1)
    m_q = [Q(Dmat[i // 2][(i + 1) // 2][0], fac(k + i)) for i in range(2 * deg + 2)]
    I_q = sum(x * y * m_q[i + j] for i, x in enumerate(vi) for j, y in enumerate(vi))
    J_q = sum(x * y * m_q[i + j + 1] for i, x in enumerate(vi) for j, y in enumerate(vi))
    p_int = overlap_poly(k, vi, Dmat)
    assert I_q > 0 and sum(p_int) == I_q * fac(k + 2 * deg)
    S_int = projected_poly(k, vi)
    scale_proj = sum(p_int) * (k + 2 * deg + 1)
    assert Q(S_int[0], scale_proj) == J_q / I_q

    scaleR = h * 10000
    a = [0] + rec["heights"]
    assert len(a) == N + 1 and min(a) >= 0
    R = [0] + [(h // 4 - max(0, i - m_shift)) * 10000 - 1 for i in range(1, N + 1)]
    Y = [0] + [(h // 4 - m_shift - i) * 10000 - 1 for i in range(1, N + 1)]
    assert min(Y[1:]) > 0
    full = max(R[i] + i * 10000 for i in range(1, N + 1))
    test = max(Y[i] + i * 10000 for i in range(1, N + 1))
    assert str(full) == rec["support_U_num"] and str(scaleR) == rec["support_U_den"]
    assert str(test) == rec["support_L_num"] and str(scaleR) == rec["support_L_den"]
    assert str(max(R[1:])) == rec["support_R_num"] and str(scaleR) == rec["support_R_den"]
    assert 2 * max(R[1:]) < scaleR // 2 and full + test < scaleR // 2 and 2 * full < scaleR

    V = sum(x * x for x in a)
    sum_a = sum(a)
    T_num = 0
    for i in range(1, N + 1):
        z = Q(R[i] - Y[i], R[i])
        assert 0 < z < 1
        val = Q(0)
        for c in reversed(S_int):
            val = val * z + c
        assert 0 < val <= S_int[0]
        T_num += R[i] * a[i] * a[i] * int((val * 10**14) // scale_proj)
    T = Q(T_num, scaleR * V * 10**14)

    D = 10**16
    sum_p = sum(p_int)
    err_mult = 1 if (k % 2 == 0) else 3
    table = [[0] * (N + 1) for _ in range(N + 1)]
    for i in range(1, N + 1):
        for j in range(1, i + 1):
            u, w = R[i], R[j]
            z = sum(c * (u ** l) * (w ** (deg - l)) for l, c in enumerate(p_int))
            den_o = sum_p * (w ** (deg + k // 2))
            num_base = z * (u ** (k // 2))
            if k % 2 == 0:
                o = (D * num_base) // den_o
            else:
                assert 0 <= num_base <= 2 * den_o
                o = (num_base * isqrt((u * D * D) // w)) // den_o
            assert 0 < o <= D
            table[i][j] = table[j][i] = (
                table[i][j - 1] + table[i - 1][j] - table[i - 1][j - 1] + o * a[i] * a[j]
            )

    CD = 10**12
    c_odd_A = int(sum_c_lo(cells, SCALE, b0, 1, Q(invd, 1)) * CD)
    c_even_B = [int(sum_c_lo(cells, SCALE, b0 - 1, 0, Q(invd * N - m, N)) * CD) for m in range(N + 1)]
    c_odd_C = [int(sum_c_lo(cells, SCALE, b0 - 2, 1, Q(invd * N - m, N)) * CD) for m in range(2 * N + 2)]
    c_even_D = [int(sum_c_lo(cells, SCALE, b0 - 3, 0, Q(invd * N - m, N)) * CD) for m in range(3 * N + 4)]
    A = Q(c_odd_A * table[N][N], CD * D * h * V)

    def eval_BCD(j0):
        B_int = 0
        for i in range(j0, N):
            cb = c_even_B[i + 1]
            if cb <= 0:
                continue
            u = 2 * i + 1
            s = table[i][i] + 2 * table[i][i + 1] + table[i + 1][i + 1]
            B_int += (cb * s) // (u * (2 * h - u) * V)
        B = Q(B_int, CD * D)

        C_int = 0
        buf_C = err_mult * (18 ** 2) * (sum_a ** 2)
        for i in range(j0, N):
            u = 2 * i + 1
            for j in range(i, N):
                cc = c_odd_C[i + j + 2]
                if cc <= 0:
                    continue
                rem = h - i - j - 1
                if rem <= 0:
                    continue
                w = 2 * j + 1
                d = {}
                for idx, coef in (
                    (i, 3), (i + 1, 3), (j, 3), (j + 1, 3),
                    (min(N, i + j), -1), (min(N, i + j + 1), -4), (min(N, i + j + 2), -1),
                ):
                    d[idx] = d.get(idx, 0) + coef
                its = [(idx, c) for idx, c in d.items() if c != 0]
                sq = 0
                for a1, (p1, c1) in enumerate(its):
                    sq += c1 * c1 * table[p1][p1]
                    for p2, c2 in its[a1 + 1:]:
                        sq += 2 * c1 * c2 * table[p1][p2]
                sq -= buf_C
                if sq <= 0:
                    continue
                mult = 1 if i == j else 2
                C_int += (mult * cc * sq) // (18 * u * w * rem * V)
        C = Q(C_int, CD * D)

        D3_int = 0
        buf_D = err_mult * (168 ** 2) * (sum_a ** 2)
        for i in range(j0, N):
            u = 2 * i + 1
            for j in range(i, N):
                w = 2 * j + 1
                ij = i + j
                ij0 = min(N, ij); ij1 = min(N, ij + 1); ij2 = min(N, ij + 2)
                for l in range(j, N):
                    cd = c_even_D[ij + l + 3]
                    if cd <= 0:
                        continue
                    rem2 = 2 * h - 2 * ij - 2 * l - 3
                    if rem2 <= 0:
                        continue
                    qv = 2 * l + 1
                    d = {}
                    for idx, coef in (
                        (i, 12), (i + 1, 12), (j, 12), (j + 1, 12), (l, 12), (l + 1, 12),
                        (ij0, -4), (ij1, -16), (ij2, -4),
                        (min(N, i + l), -4), (min(N, i + l + 1), -16), (min(N, i + l + 2), -4),
                        (min(N, j + l), -4), (min(N, j + l + 1), -16), (min(N, j + l + 2), -4),
                        (min(N, ij + l), 1), (min(N, ij + l + 1), 11), (min(N, ij + l + 2), 11), (min(N, ij + l + 3), 1),
                    ):
                        d[idx] = d.get(idx, 0) + coef
                    its = [(idx, c) for idx, c in d.items() if c != 0]
                    sq = 0
                    for a1, (p1, c1) in enumerate(its):
                        sq += c1 * c1 * table[p1][p1]
                        for p2, c2 in its[a1 + 1:]:
                            sq += 2 * c1 * c2 * table[p1][p2]
                    sq -= buf_D
                    if sq <= 0:
                        continue
                    mult = 1 if (i == j == l) else (3 if (i == j or j == l) else 6)
                    D3_int += (mult * cd * sq) // (216 * u * w * qv * rem2 * V)
        D3 = Q(D3_int, CD * D)
        return B, C, D3

    Bg, Cg, Dg = eval_BCD(rec["j0_green"])
    Br, Cr, Dr = eval_BCD(rec["j0_red"])
    g_sc = [int(x * 10**7) for x in (T, A, Bg, Cg, Dg)]
    r_sc = [int(x * 10**7) for x in (T, A, Br, Cr, Dr)]
    g_gap = sum(g_sc) - 10**7
    r_gap = sum(r_sc) - 10**7
    assert g_sc == rec["green_scaled_1e7"] and g_gap == rec["green_gap_1e7"] and g_gap > 0
    assert r_sc == rec["red_scaled_1e7"] and r_gap == rec["red_gap_1e7"] and r_gap < 0
    print(f"PASS {rec['row_id']:12s}: D<={rec['diameter']}, b<={b0}, t={rec['t_green_num']}/{rec['t_green_den']} | green_gap=+{g_gap}e-7 > 0 | red_gap={r_gap}e-7 < 0")


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "r23_enlarged_b5_b7.json"
    data = json.loads(path.read_text())
    vmax = max(r["inv_delta"] for r in data["rows"]) + 2
    cells, SCALE = build_buchstab_polys(vmax)
    for rec in data["rows"]:
        verify_row(rec, cells, SCALE)
    print(f"ALL {len(data['rows'])} EXACT RATIONAL ENLARGED-STAIRCASE ROWS + {len(data['rows'])} RED CONTROLS VERIFIED GREEN (ZERO FLOATS)!")


if __name__ == "__main__":
    main()
