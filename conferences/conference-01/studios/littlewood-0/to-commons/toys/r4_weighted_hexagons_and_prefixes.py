#!/usr/bin/env python3
"""
Round 4, Island 1 reproducible workbench (Cusp-Lantern, Idempotent Afterglow,
void-lattice-16, Exterior Zero).

Verifies in ~2s at u = 3, d = 8 (F_3[T], a = 1):
  1. Golfer's 003 exact polynomial equality a*U^2 = W - lam*b*c (0 mismatches).
  2. Afterglow's 007 vertex-weighted hexagon reduction T_6 vs H (GU & RAW),
     showing ONLY all-3-square hexagons (nb_sq = 3 or nc_sq = 3) lock flux.
  3. Stripped non-square M_nsq spectral norm vs random (b, c_mon) block signing.
  4. Golfer's 010 prefix occupancy w_z across all 4,374 squarefree deg-8 D.

Plain ASCII, numpy only, RAM < 64 MiB.
"""

from collections import Counter, defaultdict
import numpy as np


def trim(p):
    while p and p[-1] % 3 == 0:
        p.pop()
    return [c % 3 for c in p]


def add(a, b):
    n = max(len(a), len(b))
    return trim([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % 3 for i in range(n)])


def sub(a, b):
    n = max(len(a), len(b))
    return trim([((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % 3 for i in range(n)])


def mul(a, b):
    if not a or not b:
        return []
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                res[i + j] = (res[i + j] + x * y) % 3
    return trim(res)


def scale(a, s):
    s %= 3
    return [] if s == 0 else [(c * s) % 3 for c in a]


def divmod_p(a, b):
    a = list(a)
    db = len(b) - 1
    lb_inv = b[-1]
    q = [0] * max(0, len(a) - db)
    while len(a) - 1 >= db:
        d = len(a) - 1 - db
        coef = (a[-1] * lb_inv) % 3
        q[d] = coef
        for i in range(db + 1):
            a[d + i] = (a[d + i] - coef * b[i]) % 3
        trim(a)
    return trim(q), a


def gcd(a, b):
    while b:
        _, r = divmod_p(a, b)
        a, b = b, r
    return scale(a, a[-1]) if a else []


def egcd(a, b):
    x0, x1 = [1], []
    y0, y1 = [], [1]
    while b:
        q, r = divmod_p(a, b)
        a, b = b, r
        x0, x1 = x1, sub(x0, mul(q, x1))
        y0, y1 = y1, sub(y0, mul(q, y1))
    inv = a[-1]
    return scale(a, inv), scale(x0, inv), scale(y0, inv)


def inv_mod(a, m):
    g, x, _ = egcd(a, m)
    assert g == [1]
    return divmod_p(x, m)[1]


def deg(p):
    return len(p) - 1


def lc(p):
    return p[-1] if p else 0


def monic(p):
    return scale(p, p[-1]) if p else []


def deriv(p):
    return trim([(i * p[i]) % 3 for i in range(1, len(p))])


def cube_poly(p):
    if not p:
        return []
    res = [0] * (3 * len(p) - 2)
    for i, c in enumerate(p):
        res[3 * i] = c % 3
    return trim(res)


def jacobi(a, b):
    b = monic(b)
    if not b:
        return 0
    _, a = divmod_p(a, b)
    res = 1
    while deg(b) > 0:
        if not a:
            return 0
        if deg(b) % 2 == 1 and lc(a) == 2:
            res = -res
        a = monic(a)
        if deg(a) == 0:
            return res
        if (deg(a) * deg(b)) % 2 == 1:
            res = -res
        _, r = divmod_p(b, a)
        b, a = a, r
    return res


def all_polys(max_deg, monic_only=False, nonzero=False):
    out = []
    if monic_only:
        for mask in range(3 ** max_deg):
            p = []
            m = mask
            for _ in range(max_deg):
                p.append(m % 3)
                m //= 3
            p.append(1)
            out.append(p)
    else:
        for mask in range(1 if nonzero else 0, 3 ** (max_deg + 1)):
            p = []
            m = mask
            for _ in range(max_deg + 1):
                p.append(m % 3)
                m //= 3
            out.append(trim(p))
    return out


def find_tD(D, a_val=1):
    d = len(D) - 1
    cols = []
    for j in range(d):
        mon = [0] * (3 * j) + [1]
        _, r = divmod_p(mon, D)
        cols.append(r + [0] * (d - len(r)))
    A = [[cols[j][i] for j in range(d)] + [((3 - a_val) % 3) if i == 1 else 0] for i in range(d)]
    for col in range(d):
        piv = next((r for r in range(col, d) if A[r][col] != 0), None)
        if piv is None:
            return None
        A[col], A[piv] = A[piv], A[col]
        inv = A[col][col]
        A[col] = [(v * inv) % 3 for v in A[col]]
        for r in range(d):
            if r != col and A[r][col] != 0:
                f = A[r][col]
                A[r] = [(A[r][c] - f * A[col][c]) % 3 for c in range(d + 1)]
    return trim([A[i][d] for i in range(d)])


def laurent_prefix(num, den, k):
    d = len(den) - 1
    rem = list(num) + [0] * (d - len(num))
    out = []
    for _ in range(k):
        zj = rem[d - 1]
        out.append(zj)
        new_rem = [0] * d
        for i in range(d - 1, 0, -1):
            new_rem[i] = (rem[i - 1] - zj * den[i]) % 3
        new_rem[0] = (-zj * den[0]) % 3
        rem = new_rem
    return tuple(out)


def main():
    u = 3
    Q = 3 ** u
    T_poly = [0, 1]
    sq_set = set(tuple(mul(q, q)) for q in all_polys(2, nonzero=True) if lc(q) == 1)
    bs = all_polys(2, monic_only=True)
    cs = all_polys(2, nonzero=True)
    xs = all_polys(2, nonzero=False)
    ys = all_polys(3, monic_only=True)
    Us = [U for U in all_polys(2, nonzero=True) if lc(U) == 1]
    aU2_map = {tuple(mul(U, U)): U for U in Us}

    rows = [(b, x) for b in bs for x in xs if gcd(x, b) == [1]]
    cols = [(c, y) for c in cs for y in ys if gcd(y, c) == [1]]
    nr, nc = len(rows), len(cols)
    bc_ok = {
        (tuple(b), tuple(c)): (inv_mod(c, b), jacobi(b, c), mul(b, c), c[2] if len(c) == 3 else 0)
        for b in bs
        for c in cs
        if gcd(b, c) == [1]
    }

    A_raw = np.zeros((nr, nc), dtype=np.int64)
    M_raw = np.zeros((nr, nc), dtype=np.int64)
    A_gu = np.zeros((nr, nc), dtype=np.int64)
    M_gu = np.zeros((nr, nc), dtype=np.int64)
    mismatches = 0

    for i, (b, x) in enumerate(rows):
        q_xb, x0 = divmod_p(x, b)
        lam = q_xb[0] if q_xb else 0
        for j, (c, y) in enumerate(cols):
            info = bc_ok.get((tuple(b), tuple(c)))
            if info is None:
                continue
            c_inv_b, j_bc, bc, c_star = info
            y0 = sub(y, scale(c, lam))
            R = sub(mul(x, c), mul(b, y))
            x0y0 = mul(x0, y0)
            w = divmod_p(mul(x0y0, c_inv_b), b)[1]
            z, rz = divmod_p(sub(x0y0, mul(c, w)), b)
            assert not rz
            W = sub(sub(add(mul(T_poly, bc), scale(R, c_star)), mul(w, y0)), mul(z, x0))
            U = aU2_map.get(tuple(sub(W, scale(bc, lam))))
            if U is None:
                continue
            aU2 = mul(U, U)
            d0, rd0 = divmod_p(sub(sub(mul(T_poly, mul(mul(b, b), c)), mul(mul(x, x), y)), mul(b, aU2)), R)
            e0, re0 = divmod_p(sub(add(mul(x, mul(y, y)), mul(c, aU2)), mul(T_poly, mul(b, mul(c, c)))), R)
            if rd0 or re0:
                mismatches += 1
                continue
            A_raw[i, j] = 1
            M_raw[i, j] = j_bc
            D = add(add(cube_poly(d0), mul(T_poly, cube_poly(x))), mul([0, 0, 1], cube_poly(b)))
            E = add(add(cube_poly(e0), mul(T_poly, cube_poly(y))), mul([0, 0, 1], cube_poly(c)))
            if gcd(D, U) == [1] and gcd(E, U) == [1]:
                A_gu[i, j] = 1
                M_gu[i, j] = j_bc

    assert mismatches == 0
    assert int(A_raw.sum()) == 2976 and int(A_gu.sum()) == 1812
    print("[PASS 1] Golfer 003 polynomial equality: 0 mismatches (RAW=2976, GU=1812)")

    r_is_sq = [tuple(b) in sq_set for b, _ in rows]
    c_is_sq = [tuple(monic(c)) in sq_set for c, _ in cols]

    for label, A, M in [("GU", A_gu, M_gu), ("RAW", A_raw, M_raw)]:
        m = float(A.sum())
        L = m / (Q * Q)
        wr = 1.0 + A.sum(axis=1).astype(np.float64) / L
        wc = 1.0 + A.sum(axis=0).astype(np.float64) / L
        B = M.astype(np.float64) / np.sqrt(np.outer(wr, wc))
        BBt = B @ B.T
        T6 = float(np.sum((BBt @ BBt) * BBt))
        assert float(np.max(np.sum(B * B, axis=1))) <= L + 1e-12
        assert float(np.max(np.sum(B * B, axis=0))) <= L + 1e-12

        r_nbrs = [list(np.nonzero(A[i])[0]) for i in range(nr)]
        common = {}
        for i1 in range(nr):
            s1 = set(r_nbrs[i1])
            for i2 in range(i1 + 1, nr):
                inter = [j for j in r_nbrs[i2] if j in s1]
                if inter:
                    common[(i1, i2)] = inter
        H_abs = H_signed = H_all3 = 0.0
        for i1 in range(nr):
            for i2 in range(i1 + 1, nr):
                j12 = common.get((i1, i2))
                if not j12:
                    continue
                for i3 in range(i2 + 1, nr):
                    j23 = common.get((i2, i3))
                    j13 = common.get((i1, i3))
                    if not j23 or not j13:
                        continue
                    w_r = wr[i1] * wr[i2] * wr[i3]
                    nb_sq = int(r_is_sq[i1]) + int(r_is_sq[i2]) + int(r_is_sq[i3])
                    for j1 in j12:
                        s1 = int(M[i1, j1] * M[i2, j1])
                        for j2 in j23:
                            if j2 == j1:
                                continue
                            s12 = s1 * int(M[i2, j2] * M[i3, j2])
                            for j3 in j13:
                                if j3 == j1 or j3 == j2:
                                    continue
                                flux = s12 * int(M[i3, j3] * M[i1, j3])
                                wt = 6.0 / (w_r * wc[j1] * wc[j2] * wc[j3])
                                H_abs += wt
                                H_signed += flux * wt
                                nc_sq = int(c_is_sq[j1]) + int(c_is_sq[j2]) + int(c_is_sq[j3])
                                if nb_sq == 3 or nc_sq == 3:
                                    H_all3 += flux * wt
        print(
            f"[PASS 2-{label}] T6={T6:.2f}, H_abs={H_abs:.2f}, H_signed={H_signed:+.2f} "
            f"(all3_sq={H_all3:+.2f}, {100*H_all3/H_signed:.1f}% of signed)"
        )

    r_nsq = [i for i in range(nr) if not r_is_sq[i]]
    c_nsq = [j for j in range(nc) if not c_is_sq[j]]
    As = A_raw[np.ix_(r_nsq, c_nsq)]
    Ms = M_raw[np.ix_(r_nsq, c_nsq)]
    s1_A = float(np.linalg.svd(As.astype(float), compute_uv=False)[0])
    s1_M = float(np.linalg.svd(Ms.astype(float), compute_uv=False)[0])
    b_list = sorted(set(tuple(rows[i][0]) for i in r_nsq))
    cm_list = sorted(set(tuple(monic(cols[j][0])) for j in c_nsq))
    bi = [b_list.index(tuple(rows[i][0])) for i in r_nsq]
    ci = [cm_list.index(tuple(monic(cols[j][0]))) for j in c_nsq]
    rng = np.random.default_rng(42)
    s1_blk = [
        float(np.linalg.svd((As * rng.choice([-1, 1], size=(len(b_list), len(cm_list)))[np.ix_(bi, ci)]).astype(float), compute_uv=False)[0])
        for _ in range(10)
    ]
    assert s1_M < np.mean(s1_blk)
    print(f"[PASS 3] M_nsq (108x324): s1(A)={s1_A:.3f}, s1(M)={s1_M:.3f} < random block {np.mean(s1_blk):.3f}")

    occ_sq = Counter()
    n_sqf = 0
    for D in all_polys(8, monic_only=True):
        if deg(gcd(D, deriv(D))) > 0:
            continue
        n_sqf += 1
        b = trim([D[i] for i in range(2, len(D), 3)])
        if tuple(b) in sq_set:
            tD = find_tD(D, 1)
            occ_sq[laurent_prefix(tD, D, 8)] += 1
    assert n_sqf == 4374 and max(occ_sq.values()) == 3
    print(f"[PASS 4] Golfer 010 prefix occupancy (k=d=8): {n_sqf} sqf D, max w_z={max(occ_sq.values())}")


if __name__ == "__main__":
    main()
