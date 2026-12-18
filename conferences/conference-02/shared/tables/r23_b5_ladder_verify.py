"""Standalone ZERO-FLOAT stdlib-only exact rational verifier for r23_b5_ladder.json.
Covers the complete upper b <= 5 ladder (D = 36, 30, 26) using changing-shape degree-8
symmetric divided-power polynomials + exact macro-box 4-small-factor (E4) Irwin-Hall averages.
Handles both even k (exact integer floor, error < 1/D_tab per cell) and odd k (exact isqrt
floor for sqrt(R_i / R_j), error < 1/D_tab per cell, so table[i][j] error < N^2 / D_tab).
Imports ONLY Python standard library (zero numpy, zero scipy, zero floats).
"""
import json
import sys
import time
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


def forms(k, d, knots):
    basis = [
        (i - s, p)
        for i in range(d + 1)
        for s in range(i + 1)
        for p in parts(s, s)
        if not p or (p[-1] >= 2 and len(p) <= k)
    ]
    n = len(basis)
    assert all(len(row) == n for row in knots)

    def pj(a, p):
        cnt = Counter(p)
        if len(p) < k:
            cnt[0] = 1
        for c in cnt:
            rest = p if not c else p[: p.index(c)] + p[p.index(c) + 1 :]
            yield a + c + 1, rest

    @lru_cache(None)
    def dot(t, p, q):
        return orbit(t, p) * sum(
            v * sub(q).get(l, 0) * orbit(t, q) // orbit(t, l) for l, v in sub(p).items()
        )

    def compress(M):
        out = [[[0] * len(M) for _ in knots] for _ in knots]
        for l, A in enumerate(M):
            rows = [[(i, x) for i, x in enumerate(row) if x] for row in A]
            for i, ki in enumerate(knots):
                mid = [sum(ki[r] * x for r, x in row) for row in rows]
                for j, kj in enumerate(knots):
                    out[j][i][l] = sum(x * y for x, y in zip(kj, mid))
        return out

    def tensor(m):
        return [[[0] * n for _ in range(n)] for _ in range(m)]

    P = tensor(k + 2 * d + 2)
    O = tensor(d + 1)
    f = fac(k + 2 * d + 1)
    for u, (a, p) in enumerate(basis):
        i = a + sum(p)
        for v, (b, q) in enumerate(basis):
            j = b + sum(q)
            for l in range(a + 1):
                z = dot(k, p, q) * comb(a - l + b, b) * (f // (fac(k + i + j - l) * fac(l)))
                for r in range(i - l + 1):
                    O[l + r][u][v] += z * comb(i - l, r) * ((-1) ** r)
            m = k + i + j + 1
            for aa, pp in pj(a, p):
                for bb, qq in pj(b, q):
                    A = aa + bb
                    z = dot(k - 1, pp, qq) * comb(A, aa) * k * (f // fac(m))
                    P[0][u][v] += z
                    for l in range(A + 1, m + 1):
                        P[l][u][v] -= z * comb(m, l) * comb(l - 1, A) * ((-1) ** (l - A - 1))
    return compress(P), compress(O)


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


def convolve_int(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def macro_weights(r, s):
    base_ih = {
        1: ([1, 1], 2),
        2: ([1, 4, 1], 6),
        3: ([1, 11, 11, 1], 24),
        4: ([1, 26, 66, 26, 1], 120),
    }
    w, den = base_ih[r]
    box = [1] * s
    for _ in range(r):
        w = convolve_int(w, box)
        den *= s
    assert sum(w) == den
    return w, den


def certify_row(rec, cells, SCALE):
    k = rec["k"]
    d = rec["degree"]
    H = rec["shifts"]
    b0 = rec["b0"]
    invd = rec["inv_delta"]
    N = rec["N"]
    h = rec["mesh_h"]
    m_shift = rec["m_shift"]
    K_knots = rec["K_knots"]
    step = rec["step"]
    s3 = rec["s3"]
    s4 = rec["s4"]
    knots = rec["knots"]

    k_half = k // 2
    k_odd = k % 2
    assert h == invd * N and h % 4 == 0 and m_shift + N < h // 4
    assert len(knots) == K_knots and N == step * (K_knots - 1)
    assert H == sorted(set(H)) and len(H) == k + 1 and H[0] == 0 and H[-1] == rec["diameter"]
    for p in range(2, k + 2):
        if is_prime(p):
            r = rec["missing_residues"][str(p)]
            assert 0 <= r < p and all(x % p != r for x in H), f"Admissibility fail mod {p}"

    scale = h * 10000
    R = [0] + [(h // 4 - max(0, i - m_shift)) * 10000 - 1 for i in range(1, N + 1)]
    Y = [0] + [(h // 4 - m_shift - i) * 10000 - 1 for i in range(1, N + 1)]
    assert min(Y[1:]) > 0
    full = max(R[i] + i * 10000 for i in range(1, N + 1))
    test = max(Y[i] + i * 10000 for i in range(1, N + 1))
    maxR = max(R[1:])
    assert 2 * maxR < scale // 2 and full + test < scale // 2 and 2 * full < scale

    P, O = forms(k, d, knots)

    def interp(M, i, j):
        a, b = divmod(i - 1, step)
        c, e = divmod(j - 1, step)
        return [
            (step - b) * ((step - e) * u + e * v) + b * ((step - e) * w + e * x)
            for u, v, w, x in zip(M[a][c], M[a][c + 1], M[a + 1][c], M[a + 1][c + 1])
        ]

    D_tab = 10**20
    V = sum(interp(O, i, i)[0] for i in range(1, N + 1))
    assert V > 0

    T_int = 0
    for i in range(1, N + 1):
        z = Q(R[i] - Y[i], R[i])
        assert 0 < z < 1
        val = Q(0)
        for c in reversed(interp(P, i, i)):
            val = val * z + c
        assert val > 0
        q_term = val * R[i] * D_tab / (V * scale)
        T_int += q_term.numerator // q_term.denominator
    T_q = Q(T_int, D_tab)

    # Exact overlap table: for even k, exact integer division; for odd k, exact isqrt!
    # In BOTH cases, exact_o - o_int is in [0, 1) (so |table_exact - table| <= N^2)!
    table = [[0] * (N + 1) for _ in range(N + 1)]
    for i in range(1, N + 1):
        u = R[i]
        for j in range(1, i + 1):
            w = R[j]
            z = 0
            pw = 1
            for c in reversed(interp(O, j, i)):
                z = z * (w - u) + c * pw
                pw *= w
            if not k_odd:
                o = (D_tab * z * (u**k_half)) // (V * (w ** (d + k_half)))
            else:
                # exact_o = D_tab * z * u^k_half * sqrt(u/w) / (V * w^(d + k_half))
                if z >= 0:
                    num_sq = (D_tab * z * (u**k_half)) ** 2 * u
                    den_sq = w * (V * (w ** (d + k_half))) ** 2
                    o = isqrt(num_sq // den_sq)
                else:
                    # floor toward -infinity: -(isqrt(abs_sq) + 1)
                    num_sq = (D_tab * (-z) * (u**k_half)) ** 2 * u
                    den_sq = w * (V * (w ** (d + k_half))) ** 2
                    q_fl = num_sq // den_sq
                    rt = isqrt(q_fl)
                    o = -rt if (rt * rt == q_fl and num_sq % den_sq == 0) else -(rt + 1)
            table[i][j] = table[j][i] = table[i][j - 1] + table[i - 1][j] - table[i - 1][j - 1] + o

    C_SC = 10**14
    def c_table_int(bmax, parity, max_s):
        tab = [0] * (max_s + 1)
        for s in range(max_s + 1):
            if h - s <= 0:
                continue
            qv = sum_c_lo(cells, SCALE, bmax, parity, Q(h - s, N))
            if qv > 0:
                tab[s] = (qv * C_SC).numerator // (qv * C_SC).denominator
        return tab

    c0_q = sum_c_lo(cells, SCALE, b0, 1, Q(invd))
    c1_tab = c_table_int(b0 - 1, 0, N + 1)
    c2_tab = c_table_int(b0 - 2, 1, 2 * N + 2)
    c3_tab = c_table_int(b0 - 3, 0, 3 * N + 3)
    c4_tab = c_table_int(b0 - 4, 1, 4 * N + 4)

    assert s3 == 1
    w1_4, d1_4 = macro_weights(1, s4)
    w2_4, d2_4 = macro_weights(2, s4)
    w3_4, d3_4 = macro_weights(3, s4)
    w4_4, d4_4 = macro_weights(4, s4)
    D4 = d4_4
    m1_4, m2_4, m3_4 = D4 // d1_4, D4 // d2_4, D4 // d3_4
    w1_4s = [x * m1_4 for x in w1_4]
    w2_4s = [x * m2_4 for x in w2_4]
    w3_4s = [x * m3_4 for x in w3_4]
    w4_4s = list(w4_4)

    def eval_cutoff(j0):
        A_q = c0_q * Q(max(0, table[N][N] - N * N), D_tab * h)

        B_int = 0
        buf_B = 4 * N * N
        for i in range(j0, N):
            d_int = c1_tab[i + 1]
            if d_int <= 0:
                continue
            u = 2 * i + 1
            sq = table[i][i] + 2 * table[i][i + 1] + table[i + 1][i + 1] - buf_B
            if sq > 0:
                B_int += (d_int * sq) // (u * (2 * h - u))
        B_q = Q(B_int, C_SC * D_tab)

        C_int = 0
        buf_C = 18 * 18 * N * N
        for i in range(j0, N):
            u = 2 * i + 1
            for j in range(i, N):
                d_int = c2_tab[i + j + 2]
                if d_int <= 0:
                    continue
                v = 2 * j + 1
                mult = 1 if i == j else 2
                terms = {}
                for idx, cf in (
                    (i, 3), (i + 1, 3), (j, 3), (j + 1, 3),
                    (min(N, i + j), -1), (min(N, i + j + 1), -4), (min(N, i + j + 2), -1),
                ):
                    terms[idx] = terms.get(idx, 0) + cf
                nz = [(idx, cf) for idx, cf in terms.items() if cf]
                sq = 0
                for p_i in range(len(nz)):
                    r_idx, r_c = nz[p_i]
                    sq += r_c * r_c * table[r_idx][r_idx]
                    for q_i in range(p_i + 1, len(nz)):
                        s_idx, s_c = nz[q_i]
                        sq += 2 * r_c * s_c * table[r_idx][s_idx]
                sq -= buf_C
                if sq > 0:
                    C_int += (mult * d_int * sq) // (18 * u * v * (h - i - j - 1))
        C_q = Q(C_int, C_SC * D_tab)

        D3_int = 0
        buf_D3 = 168 * 168 * N * N
        for i in range(j0, N):
            u = 2 * i + 1
            for j in range(i, N):
                v = 2 * j + 1
                for l in range(j, N):
                    d_int = c3_tab[i + j + l + 3]
                    if d_int <= 0:
                        continue
                    w = 2 * l + 1
                    rem = 2 * h - u - v - w
                    mult = 1 if (i == j == l) else (3 if (i == j or j == l) else 6)
                    terms = {}
                    for idx, cf in (
                        (i, 12), (i + 1, 12), (j, 12), (j + 1, 12), (l, 12), (l + 1, 12),
                        (min(N, i + j), -4), (min(N, i + j + 1), -16), (min(N, i + j + 2), -4),
                        (min(N, i + l), -4), (min(N, i + l + 1), -16), (min(N, i + l + 2), -4),
                        (min(N, j + l), -4), (min(N, j + l + 1), -16), (min(N, j + l + 2), -4),
                        (min(N, i + j + l), 1), (min(N, i + j + l + 1), 11),
                        (min(N, i + j + l + 2), 11), (min(N, i + j + l + 3), 1),
                    ):
                        terms[idx] = terms.get(idx, 0) + cf
                    nz = [(idx, cf) for idx, cf in terms.items() if cf]
                    sq = 0
                    for p_i in range(len(nz)):
                        r_idx, r_c = nz[p_i]
                        sq += r_c * r_c * table[r_idx][r_idx]
                        for q_i in range(p_i + 1, len(nz)):
                            s_idx, s_c = nz[q_i]
                            sq += 2 * r_c * s_c * table[r_idx][s_idx]
                    sq -= buf_D3
                    if sq > 0:
                        D3_int += (mult * d_int * sq) // (216 * u * v * w * rem)
        D3_q = Q(D3_int, C_SC * D_tab)

        M4 = (N - j0) // s4
        E4_int = 0
        buf_E4 = (15 * D4) ** 2 * N * N
        num_fac = 2 * (s4**4)
        den_fac = 3 * D4 * D4
        for a in range(M4):
            ia = j0 + a * s4
            u1 = 2 * ia + s4
            for b in range(a, M4):
                ib = j0 + b * s4
                u2 = 2 * ib + s4
                base_ab = {}
                for off, cf in enumerate(w1_4s):
                    idx = min(N, ia + off)
                    base_ab[idx] = base_ab.get(idx, 0) + cf
                    idx = min(N, ib + off)
                    base_ab[idx] = base_ab.get(idx, 0) + cf
                for off, cf in enumerate(w2_4s):
                    idx = min(N, ia + ib + off)
                    base_ab[idx] = base_ab.get(idx, 0) - cf
                for c in range(b, M4):
                    ic = j0 + c * s4
                    u3 = 2 * ic + s4
                    base_abc = dict(base_ab)
                    for off, cf in enumerate(w1_4s):
                        idx = min(N, ic + off)
                        base_abc[idx] = base_abc.get(idx, 0) + cf
                    for x in (ia, ib):
                        for off, cf in enumerate(w2_4s):
                            idx = min(N, x + ic + off)
                            base_abc[idx] = base_abc.get(idx, 0) - cf
                    for off, cf in enumerate(w3_4s):
                        idx = min(N, ia + ib + ic + off)
                        base_abc[idx] = base_abc.get(idx, 0) + cf
                    for q in range(c, M4):
                        iq = j0 + q * s4
                        d_int = c4_tab[ia + ib + ic + iq + 4 * s4]
                        if d_int <= 0:
                            continue
                        u4 = 2 * iq + s4
                        rem = h - ia - ib - ic - iq - 2 * s4
                        if rem <= 0:
                            continue
                        if a == b == c == q:
                            mult = 1
                        elif (a == b == c) or (b == c == q):
                            mult = 4
                        elif a == b and c == q:
                            mult = 6
                        elif a == b or b == c or c == q:
                            mult = 12
                        else:
                            mult = 24
                        terms = dict(base_abc)
                        for off, cf in enumerate(w1_4s):
                            idx = min(N, iq + off)
                            terms[idx] = terms.get(idx, 0) + cf
                        for x in (ia, ib, ic):
                            for off, cf in enumerate(w2_4s):
                                idx = min(N, x + iq + off)
                                terms[idx] = terms.get(idx, 0) - cf
                        for xy in (ia + ib, ia + ic, ib + ic):
                            for off, cf in enumerate(w3_4s):
                                idx = min(N, xy + iq + off)
                                terms[idx] = terms.get(idx, 0) + cf
                        for off, cf in enumerate(w4_4s):
                            idx = min(N, ia + ib + ic + iq + off)
                            terms[idx] = terms.get(idx, 0) - cf
                        nz = [(idx, cf) for idx, cf in terms.items() if cf]
                        sq = 0
                        for p_i in range(len(nz)):
                            r_idx, r_c = nz[p_i]
                            row_t = table[r_idx]
                            sq += r_c * r_c * row_t[r_idx]
                            for q_i in range(p_i + 1, len(nz)):
                                s_idx, s_c = nz[q_i]
                                sq += 2 * r_c * s_c * row_t[s_idx]
                        sq -= buf_E4
                        if sq > 0:
                            E4_int += (mult * d_int * num_fac * sq) // (den_fac * u1 * u2 * u3 * u4 * rem)
        E4_q = Q(E4_int, C_SC * D_tab)

        parts_q = dict(T=T_q, A=A_q, B=B_q, C=C_q, D3=D3_q, E4=E4_q)
        scaled = {nm: (val * 10**7).numerator // (val * 10**7).denominator for nm, val in parts_q.items()}
        gap_1e7 = sum(scaled.values()) - 10**7
        return scaled, gap_1e7

    green_scaled, green_gap = eval_cutoff(rec["j0"])
    red_scaled, red_gap = eval_cutoff(rec["red_j0"])
    if green_gap <= 0 or red_gap >= 0:
        print(f"DEBUG {rec['name']}: green={green_scaled} gap={green_gap} | red={red_scaled} gap={red_gap}", flush=True)
    assert green_gap > 0, f"Green row {rec['name']} failed: gap={green_gap}"
    assert red_gap < 0, f"Red control {rec['name']} failed to be negative: gap={red_gap}"

    t_green = Q(h, rec["j0"])
    t_red = Q(h, rec["red_j0"])
    return dict(
        t_green=dict(num=str(t_green.numerator), den=str(t_green.denominator)),
        t_red=dict(num=str(t_red.numerator), den=str(t_red.denominator)),
        support_rationals=dict(
            U=dict(num=str(Q(full, scale).numerator), den=str(Q(full, scale).denominator)),
            L=dict(num=str(Q(test, scale).numerator), den=str(Q(test, scale).denominator)),
            maxR=dict(num=str(Q(maxR, scale).numerator), den=str(Q(maxR, scale).denominator)),
        ),
        green_scaled_1e7=green_scaled,
        green_gap_1e7=green_gap,
        red_scaled_1e7=red_scaled,
        red_gap_1e7=red_gap,
    )


if __name__ == "__main__":
    t0 = time.time()
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("r23_b5_ladder.json")
    doc = json.loads(path.read_text())
    cells, SCALE = build_buchstab_polys(18)
    for rec in doc["rows"]:
        out = certify_row(rec, cells, SCALE)
        for key in ("t_green", "t_red", "support_rationals", "green_scaled_1e7", "green_gap_1e7", "red_scaled_1e7", "red_gap_1e7"):
            assert out[key] == rec[key], f"Mismatch in {rec['name']}.{key}: got {out[key]} vs {rec[key]}"
        tg = f"{rec['t_green']['num']}/{rec['t_green']['den']}"
        tr = f"{rec['t_red']['num']}/{rec['t_red']['den']}"
        print(
            f"PASS {rec['name']:12s}: D<={rec['diameter']}, k={rec['k']}, b<={rec['b0']}, t={tg} "
            f"| green_gap={rec['green_gap_1e7']:+d}e-7 > 0 | red (t'={tr}) gap={rec['red_gap_1e7']:+d}e-7 < 0"
        )
        print(f"     green 1e-7: {rec['green_scaled_1e7']}")
        print(f"     red   1e-7: {rec['red_scaled_1e7']}")
    print(f"ALL {len(doc['rows'])} EXACT RATIONAL b<=5 LADDER ROWS + RED CONTROLS VERIFIED GREEN (ZERO FLOATS, {time.time()-t0:.2f}s)!")
