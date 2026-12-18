#!/usr/bin/env python3
"""R30 (Halation): exact primal UPPER bound for the cap-M grid price V_n(M) (full Type I system).
LP: min c.x, A x = b (rows: prefixes B, |B| <= h-1), 0 <= x <= M, x_{(n)} = 0.
Triangular basis: for each prefix B != () the column L_B = sort(B + (n - |B|)); for B = () the column (n-h, h).
Row B' meets L_B iff B' is a sub-multiset of B (the giant part n-|B| > h-1 >= |B'|), and (n-h,h) meets only row ().
Fix all other coordinates at a supplied point (float hex -> exact rationals, clipped to [eps, M-eps]),
solve the basis coordinates exactly by back-substitution, check 0 <= x <= M exactly, and output
V_n(M) <= c.x / log2_lo with log2_lo = 0.6931471 < log 2.
--gen n M : float IPM solve (needs scipy) -> writes JSON with x_hex.  Default: stdlib-only exact replay.
--red : claims an upper bound 1e-4 below the certified one -> rc 1.
"""
import sys, json
from fractions import Fraction as Fr
from collections import Counter
from math import factorial
from pathlib import Path
HERE = Path(__file__).resolve().parent
JS = HERE / (sys.argv[sys.argv.index("--json") + 1] if "--json" in sys.argv else "r30_primal_ub_n31.json")
LOG2_LO = Fr(6931471, 10**7)
THETA = float(sys.argv[sys.argv.index("--theta") + 1]) if "--theta" in sys.argv else 1e-4

def parts(t, mx):
    if t == 0:
        yield (); return
    for p in range(min(t, mx), 0, -1):
        for r in parts(t - p, p):
            yield (p,) + r

def wf(C):
    d = 1
    for cc, k in Counter(C).items(): d *= cc**k * factorial(k)
    return Fr(1, d)

def system(n):
    h = n // 2; TOP = h - 1
    L = list(parts(n, n)); Li = {l: i for i, l in enumerate(L)}
    B = [b for sm in range(TOP + 1) for b in parts(sm, sm if sm else 1)]
    rows = []; rhs = []
    for bb in B:
        d = {}; tot = Fr(0)
        for C in parts(n - sum(bb), n):
            v = wf(C); j = Li[tuple(sorted(bb + C, reverse=True))]; d[j] = d.get(j, Fr(0)) + v; tot += v
        rows.append(d); rhs.append(tot)
    c = {Li[(n - u, u)]: Fr(1, n - u) for u in range(1, h + 1)}
    return h, L, Li, B, rows, rhs, c

def certify(n, M, xf, eps):
    h, L, Li, B, rows, rhs, c = system(n)
    P = Li[(n,)]
    basis = {}
    for i, bb in enumerate(B):
        basis[i] = Li[(n - h, h)] if bb == () else Li[tuple(sorted(bb + (n - sum(bb),), reverse=True))]
    bcols = set(basis.values()); assert len(bcols) == len(B) and P not in bcols
    x = {}
    for j in range(len(L)):
        if j == P: x[j] = Fr(0)
        elif j not in bcols: x[j] = min(max(xf[j], eps), M - eps)
    order = sorted(range(len(B)), key=lambda i: -sum(B[i]))   # supersets before subsets
    for i in order:
        piv = basis[i]; s = rhs[i]
        for j, v in rows[i].items():
            if j != piv: s -= v * x[j]       # supersets' basis values already known
        x[piv] = s / rows[i][piv]
    for i in range(len(B)):                   # exact feasibility re-check
        assert sum(v * x[j] for j, v in rows[i].items()) == rhs[i]
    lo = min(x.values()); hi = max(x.values())
    feas = lo >= 0 and hi <= M and x[P] == 0
    obj = sum(cv * x[j] for j, cv in c.items())
    return feas, obj, lo, hi

def gen(n, M):
    import numpy as np, scipy.sparse as sp
    from scipy.optimize import linprog
    h, L, Li, B, rows, rhs, c = system(n)
    R = []; C = []; V = []
    for i, d in enumerate(rows):
        for j, v in d.items(): R.append(i); C.append(j); V.append(float(v))
    A = sp.csr_matrix((V, (R, C)), shape=(len(B), len(L))); b = np.array([float(v) for v in rhs])
    cc = np.zeros(len(L))
    for j, v in c.items(): cc[j] = float(v)
    dr = np.ones(len(B)); dc = np.ones(len(L)); Ak = A.copy()
    for _ in range(15):
        rm = np.sqrt(abs(Ak).max(axis=1).toarray().ravel()); rm[rm == 0] = 1; Ak = sp.diags(1 / rm) @ Ak; dr /= rm
        cm = np.sqrt(abs(Ak).max(axis=0).toarray().ravel()); cm[cm == 0] = 1; Ak = (Ak @ sp.diags(1 / cm)).tocsr(); dc /= cm
    ub = M / dc; ub[Li[(n,)]] = 0
    s = linprog(cc * dc, A_eq=Ak, b_eq=dr * b, bounds=list(zip(np.zeros(len(L)), ub)), method='highs-ipm')
    # strictly interior feasible point: max t s.t. A x = b, t <= x_j <= M - t (j != P), x_P = 0
    P = Li[(n,)]; N = len(L); idx = [j for j in range(N) if j != P]
    G = sp.lil_matrix((2 * len(idx), N + 1))
    for r, j in enumerate(idx):
        G[2 * r, j] = -1.0; G[2 * r, N] = 1.0          # t - x_j <= 0
        G[2 * r + 1, j] = 1.0; G[2 * r + 1, N] = 1.0    # x_j + t <= M
    hb = np.array([0.0, float(M)] * len(idx))
    Aeq = sp.hstack([A, sp.csr_matrix((len(B), 1))]).tocsr()
    bnd = [(0, M)] * N + [(None, None)]; bnd[P] = (0, 0)
    obj = np.zeros(N + 1); obj[N] = -1.0
    s0 = linprog(obj, A_ub=G.tocsr(), b_ub=hb, A_eq=Aeq, b_eq=b, bounds=bnd, method='highs-ipm')
    x0 = s0.x[:N]; t0 = s0.x[N]
    th = THETA
    xm = (1 - th) * (s.x * dc) + th * x0
    print(f"interior margin t0={t0:.4g}, theta={th}", flush=True)
    return [float(v).hex() for v in xm], s.fun / 0.6931471805599453

if __name__ == "__main__":
    if "--gen" in sys.argv:
        k = sys.argv.index("--gen"); n, M = int(sys.argv[k + 1]), int(sys.argv[k + 2])
        xh, fv = gen(n, M)
        eps = Fr(1, 10**9)
        feas, obj, lo, hi = certify(n, Fr(M), [Fr(float.fromhex(v)) for v in xh], eps)
        ubv = obj / LOG2_LO
        cl = Fr(-((-ubv.numerator * 10**6) // ubv.denominator), 10**6)  # round up
        json.dump({"n": n, "M": M, "eps": [1, 10**9], "claim_V_upper": [cl.numerator, cl.denominator], "x_hex": xh}, open(JS, "w"))
        print(f"gen n={n}: float V={fv:.7f}; exact feasible={feas} min={float(lo):.3e} max={float(hi):.6f}; V <= {float(ubv):.7f} claim {float(cl)}")
        sys.exit(0)
    d = json.load(open(JS)); n, M = d["n"], Fr(d["M"]); eps = Fr(*d["eps"])
    claim = Fr(*d["claim_V_upper"])
    if "--red" in sys.argv: claim -= Fr(1, 10**4)
    feas, obj, lo, hi = certify(n, M, [Fr(float.fromhex(v)) for v in d["x_hex"]], eps)
    ok = feas and obj <= claim * LOG2_LO
    print(f"n={n} M={M}: exact feasible={feas} (min {float(lo):.3e}, max {float(hi):.6f}); c.x={float(obj):.9f}; "
          f"V <= c.x/0.6931471 = {float(obj/LOG2_LO):.7f}; claim {float(claim)}: {'GREEN' if ok else 'RED'}")
    sys.exit(0 if ok else 1)
