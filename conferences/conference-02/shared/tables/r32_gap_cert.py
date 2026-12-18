#!/usr/bin/env python3
"""R27 (Halation): exact weak-duality lower bound for the two-smallest-parts restricted dual LP.

LP (min form, as in R24-R26 label runs): variables x_j >= 0 indexed by partitions j of n, x_j <= M,
x_{(n)} = 0; objective c_j = 1/(n-u) on j = (n-u, u), u = 1..floor(n/2), zero elsewhere; constraints:
for each label class r = (sum, length, two smallest parts) of partitions B with |B| <= floor(n/2) - 1,
   sum_{i in r} wf(B_i) * (A x)_i = sum_{i in r} wf(B_i) * bq_i,
where (A x)_i = sum_{C |- n - |B_i|} wf(C) x_{sort(B_i + C)}, bq_i = sum_C wf(C), wf(C) = 1/prod c^k k!.
V = (optimum)/log 2.  For ANY class vector y, weak duality gives
   optimum >= L(y) = sum_i w_i bq_i + sum_{j != (n)} M * min(0, c_j - (A^T w)_j),  w_i = wf(B_i) y_{r(i)}.
Replay (stdlib only, exact Fraction): python3 -I r27_two_smallest_cert.py      -> rc 0 if V >= claimed.
Red control: --red claims the certified value + 1e-4 -> rc 1.  Other n: --json r27_two_smallest_cert_n39.json
Generation (needs numpy/scipy, HiGHS IPM marginals): --gen n M  writes the JSON next to this file.
"""
EXTRA = 0
import sys, json
from fractions import Fraction as Fr
from collections import Counter
from math import factorial
from pathlib import Path
HERE = Path(__file__).resolve().parent
JS = HERE / (sys.argv[sys.argv.index("--json") + 1] if "--json" in sys.argv else "r27_two_smallest_cert.json")
DEPTH = int(sys.argv[sys.argv.index("--depth") + 1]) if "--depth" in sys.argv else 99   # gap files are full-prefix (depth 99) certificates
LOG2_UP = Fr(6931472, 10**7)   # log 2 = 0.69314718... < 0.6931472

def parts(t, mx):
    if t == 0:
        yield (); return
    for p in range(min(t, mx), 0, -1):
        for r in parts(t - p, p):
            yield (p,) + r

def wf(C):
    d = 1
    for cc, k in Counter(C).items():
        d *= cc**k * factorial(k)
    return Fr(1, d)

def label(bb):
    sb = sorted(bb)
    return (sum(bb), len(bb), tuple(sb[:DEPTH]))

def bound(n, M, y):
    h = n // 2; TOP = h - 1 + EXTRA
    L = list(parts(n, n)); Li = {l: i for i, l in enumerate(L)}
    B = [b for sm in range(TOP + 1) for b in parts(sm, sm if sm else 1)]
    ATw = [Fr(0)] * len(L); by = Fr(0)
    for bb in B:
        w = wf(bb) * y.get(repr(label(bb)), Fr(0))
        if w == 0: continue
        tot = Fr(0)
        for C in parts(n - sum(bb), n):
            v = wf(C); ATw[Li[tuple(sorted(bb + C, reverse=True))]] += w * v; tot += v
        by += w * tot
    c = [Fr(0)] * len(L)
    for u in range(1, h + 1): c[Li[(n - u, u)]] = Fr(1, n - u)
    P = Li[(n,)]
    pen = sum((min(Fr(0), c[j] - ATw[j]) * M for j in range(len(L)) if j != P), Fr(0))
    return by + pen

def gen(n, M):
    import numpy as np, scipy.sparse as sp
    from scipy.optimize import linprog
    h = n // 2; TOP = h - 1 + EXTRA
    L = list(parts(n, n)); Li = {l: i for i, l in enumerate(L)}; N = len(L)
    B = [b for sm in range(TOP + 1) for b in parts(sm, sm if sm else 1)]
    keys = {}; R = []; Cc = []; V = []; b = []
    for bb in B: keys.setdefault(label(bb), len(keys))
    b = np.zeros(len(keys))
    for bb in B:
        r = keys[label(bb)]; wb = float(wf(bb)); d = {}
        for C in parts(n - sum(bb), n):
            j = Li[tuple(sorted(bb + C, reverse=True))]; d[j] = d.get(j, 0.0) + float(wf(C))
        for j, v in d.items(): R.append(r); Cc.append(j); V.append(wb * v)
        b[r] += wb * sum(d.values())
    A = sp.csr_matrix((V, (R, Cc)), shape=(len(keys), N))
    c = np.zeros(N)
    for u in range(1, h + 1): c[Li[(n - u, u)]] = 1 / (n - u)
    sr = 1 / abs(A).max(axis=1).toarray().ravel(); A1 = sp.diags(sr) @ A
    scol = 1 / np.maximum(abs(A1).max(axis=0).toarray().ravel(), 1e-300); A2 = (A1 @ sp.diags(scol)).tocsr()
    ub = M / scol; ub[Li[(n,)]] = 0
    s = linprog(c * scol, A_eq=A2, b_eq=sr * b, bounds=list(zip(np.zeros(N), ub)), method='highs-ipm')
    y = s.eqlin.marginals * sr
    inv = {r: k for k, r in keys.items()}
    return {repr(inv[r]): float(y[r]).hex() for r in range(len(keys))}, s.fun

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--gen":
        n, M = int(sys.argv[2]), int(sys.argv[3])
        y, fun = gen(n, M)
        Lb = bound(n, Fr(M), {k: Fr(float.fromhex(v)) for k, v in y.items()})
        cl = Fr(int(Lb / LOG2_UP * 10**6), 10**6)
        json.dump({"n": n, "M": M, "labels": "sum,length,two smallest parts",
                   "claim_V_lower": [cl.numerator, cl.denominator], "y_hex": y}, open(JS, "w"), indent=0)
        print(f"generated n={n} M={M}: float V={fun/0.6931471805599453:.6f}, certified claim {float(cl)}"); sys.exit(0)
    d = json.load(open(JS)); n, M = d["n"], Fr(d["M"]); globals()["EXTRA"] = d.get("extra", 0)
    y = {k: Fr(float.fromhex(v)) for k, v in d["y_hex"].items()}
    claim = Fr(*d["claim_V_lower"])
    if "--red" in sys.argv: claim = claim + Fr(1, 10000)
    Lb = bound(n, M, y)
    ok = Lb > 0 and Lb >= claim * LOG2_UP
    print(f"n={n} M={M}: L(y) = {float(Lb):.9f}; V >= L/0.6931472 = {float(Lb/LOG2_UP):.7f}; claim {float(claim)}: {'GREEN' if ok else 'RED'}")
    sys.exit(0 if ok else 1)
