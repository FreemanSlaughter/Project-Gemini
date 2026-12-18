"""Zero-float pure-int/Fraction primal upper-bound certificate for V_39(8) (strictly < V_41).

Completes the full two-sided rational bracket sequence alongside r30_vn8_primal_brackets.py
(n = 31, 35) against Conf2Round28.Island3.depth99_n39 (V_39(8) >= 0.417224).
  - n = 39 (N = 31,185 partitions, m = 1,575 full Type-I rows, TOP = 18)

Usage:
  python3 -I r30_vn8_primal_n39.py            # zero-float replay & verify JSON
  python3 -I r30_vn8_primal_n39.py --red-39   # failing control: V_39(8) <= 0.417220
  python3 -I r30_vn8_primal_n39.py --red-row  # failing control: +1/1000 perturbation breaks A x = 1
  python3    r30_vn8_primal_n39.py --gen      # regenerate JSON (uses numpy/scipy HiGHS)
"""
from collections import Counter
from fractions import Fraction as Fr
from math import factorial
from pathlib import Path
import json
import sys
import time

assert __debug__

LOG2_LO = sum(Fr(2, (2 * k + 1) * (3 ** (2 * k + 1))) for k in range(12))
assert LOG2_LO > Fr(69314718, 10**8)
LOG2_GATE = Fr(69314718, 10**8)


def fmt_dec(q, digits=7):
    s = 10**digits
    v = (q.numerator * s) // q.denominator
    return f"{v // s}.{v % s:0{digits}d}"


def parts(t, mx):
    if t == 0:
        yield ()
        return
    for p in range(min(t, mx), 0, -1):
        for r in parts(t - p, p):
            yield (p,) + r


def wf(C):
    d = 1
    for cc, k in Counter(C).items():
        d *= (cc**k) * factorial(k)
    return Fr(1, d)


def build_rows_and_pivots(n=39):
    h = n // 2
    TOP = h - 1
    L = list(parts(n, n))
    Li = {l: i for i, l in enumerate(L)}
    B_list = [b for sm in range(TOP + 1) for b in parts(sm, sm if sm else 1)]
    m = len(B_list)
    # Cache wf(C) by m_rem to stay super fast!
    wf_cache = {}
    row_exact = []
    for bb in B_list:
        rem_n = n - sum(bb)
        if rem_n not in wf_cache:
            wf_cache[rem_n] = [(C, wf(C)) for C in parts(rem_n, n)]
        d = {}
        for C, wC in wf_cache[rem_n]:
            j = Li[tuple(sorted(bb + C, reverse=True))]
            d[j] = d.get(j, Fr(0)) + wC
        assert sum(d.values()) == 1
        row_exact.append(d)
    pivots = [None] * m
    pivots[0] = Li[(n - h, h)]
    for r in range(1, m):
        bb = B_list[r]
        pivots[r] = Li[tuple(sorted((n - sum(bb),) + bb, reverse=True))]
    assert len(set(pivots)) == m and Li[(n,)] not in set(pivots)
    return h, TOP, L, Li, B_list, row_exact, pivots


def reconstruct_exact(n, M, scale_bits, nonpiv_encoded, perturb_red=False):
    h, TOP, L, Li, B_list, row_exact, pivots = build_rows_and_pivots(n)
    N = len(L)
    m = len(B_list)
    piv_set = set(pivots)
    S = 1 << scale_bits
    x = [Fr(0)] * N
    for k_str, val in nonpiv_encoded.items():
        j = int(k_str)
        assert j != Li[(n,)] and j not in piv_set
        if val == "M":
            x[j] = Fr(M)
        else:
            q = Fr(int(val), S)
            assert 0 <= q <= M
            x[j] = q

    done = set()
    for r in range(m - 1, -1, -1):
        p = pivots[r]
        d = row_exact[r]
        piv_c = d[p]
        rem = Fr(1)
        for j, c in d.items():
            if j == p:
                continue
            assert (j not in piv_set) or (j in done)
            rem -= c * x[j]
        x[p] = rem / piv_c
        done.add(p)

    if perturb_red:
        x[pivots[0]] += Fr(1, 1000)

    assert x[Li[(n,)]] == 0
    for j in range(N):
        assert 0 <= x[j] <= M, f"box violation at col {j}: {x[j]}"
    for r in range(m):
        res = sum(c * x[j] for j, c in row_exact[r].items())
        assert res == 1, f"Type-I row {r} violated: {res} != 1"

    obj = sum(Fr(1, n - u) * x[Li[(n - u, u)]] for u in range(1, h + 1))
    V_ub = obj / LOG2_GATE
    return obj, V_ub, min(x[j] for j in range(N) if j != Li[(n,)]), max(x)


def generate_json(dst_path):
    import os
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    import numpy as np
    import scipy.sparse as sp
    from scipy.optimize import linprog

    n, M, scale_bits = 39, 8, 36
    S = 1 << scale_bits
    eps_slater = 8e-5
    dual_lb = Fr(417224, 10**6)
    t0 = time.time()
    h, TOP, L, Li, B_list, row_exact, pivots = build_rows_and_pivots(n)
    N, m = len(L), len(B_list)
    piv_set = set(pivots)
    print(f"Built n={n} exact rows (N={N}, m={m}) in {time.time()-t0:.2f}s", flush=True)
    rs, cs, vs = [], [], []
    for r, d in enumerate(row_exact):
        for j, v in d.items():
            rs.append(r); cs.append(j); vs.append(float(v))
    A = sp.csr_matrix((vs, (rs, cs)), shape=(m, N))
    c = np.zeros(N)
    for u in range(1, h + 1):
        c[Li[(n - u, u)]] = 1.0 / (n - u)
    ub = np.full(N, float(M)); ub[Li[(n,)]] = 0.0
    res = linprog(c, A_eq=A, b_eq=np.ones(m), bounds=list(zip(np.zeros(N), ub)), method="highs-ipm")
    assert res.success, res.message
    print(f"HiGHS opt done at {time.time()-t0:.2f}s: V={res.fun/0.6931471805599453:.7f}", flush=True)
    lb_c = np.full(N, 0.2); lb_c[Li[(n,)]] = 0.0
    ub_c = np.full(N, 7.8); ub_c[Li[(n,)]] = 0.0
    res_c = linprog(np.zeros(N), A_eq=A, b_eq=np.ones(m), bounds=list(zip(lb_c, ub_c)), method="highs-ipm")
    assert res_c.success, res_c.message
    x_mix = (1.0 - eps_slater) * res.x + eps_slater * res_c.x

    nonpiv = {}
    for j in range(N):
        if j == Li[(n,)] or j in piv_set:
            continue
        v = min(max(float(x_mix[j]), 0.0), float(M))
        if v <= 1e-12:
            continue
        elif v >= M - 1e-12:
            nonpiv[str(j)] = "M"
        else:
            k_int = int(round(v * S))
            if k_int > 0:
                nonpiv[str(j)] = "M" if k_int >= M * S else k_int

    obj, V_ub, mn, mx = reconstruct_exact(n, M, scale_bits, nonpiv)
    v_claim = Fr(-((-V_ub.numerator * 10**7) // V_ub.denominator), 10**7)
    assert dual_lb < V_ub <= v_claim
    print(f"Certified n={n} ({time.time()-t0:.2f}s): stored_nonpiv={len(nonpiv)}, "
          f"min={fmt_dec(mn)}, max={fmt_dec(mx)}, V_39(8) in [{fmt_dec(dual_lb, 6)}, {fmt_dec(v_claim, 7)}]",
          flush=True)
    doc = dict(
        schema="r30_vn8_primal_n39_v1",
        log2_lo_gate=dict(num=LOG2_GATE.numerator, den=LOG2_GATE.denominator),
        n=n, M=M, N_cols=N, m_rows=m, TOP=TOP, scale_bits=scale_bits,
        dual_V_lb=dict(num=dual_lb.numerator, den=dual_lb.denominator),
        obj_exact=dict(num=obj.numerator, den=obj.denominator),
        V_ub_claim=dict(num=v_claim.numerator, den=v_claim.denominator),
        nonpiv=nonpiv,
    )
    dst_path.write_text(json.dumps(doc, separators=(",", ":")) + "\n")
    print(f"Wrote {dst_path} ({dst_path.stat().st_size} bytes)")


def verify_json(src_path):
    t0 = time.time()
    doc = json.loads(src_path.read_text())
    assert Fr(doc["log2_lo_gate"]["num"], doc["log2_lo_gate"]["den"]) == LOG2_GATE
    red_39 = "--red-39" in sys.argv
    red_row = "--red-row" in sys.argv
    obj, V_ub, mn, mx = reconstruct_exact(doc["n"], doc["M"], doc["scale_bits"], doc["nonpiv"], perturb_red=red_row)
    assert obj == Fr(doc["obj_exact"]["num"], doc["obj_exact"]["den"])
    claim = Fr(doc["V_ub_claim"]["num"], doc["V_ub_claim"]["den"])
    dual_lb = Fr(doc["dual_V_lb"]["num"], doc["dual_V_lb"]["den"])
    assert dual_lb < V_ub <= claim
    if red_39:
        assert V_ub <= Fr(417220, 10**6), "RED-39: V_39(8) primal witness exceeds 0.417220"
    if red_row:
        raise RuntimeError("red-row did not fire")
    print(f"PASS n=39 ({int(time.time()-t0)}s): N={doc['N_cols']}, m={doc['m_rows']} exact rows, "
          f"0<={fmt_dec(mn)}..{fmt_dec(mx)}<=8, "
          f"V_39(8) in [{fmt_dec(dual_lb, 6)}, {fmt_dec(claim, 7)}] (width={fmt_dec(claim - dual_lb, 7)})",
          flush=True)


if __name__ == "__main__":
    p = Path(__file__).resolve().with_suffix(".json")
    if "--gen" in sys.argv:
        generate_json(p)
    else:
        verify_json(p)
