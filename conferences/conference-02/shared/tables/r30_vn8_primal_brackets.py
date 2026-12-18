"""Zero-float pure-int/Fraction primal upper-bound certificates for V_31(8) and V_35(8).

Certifies exact rational primal-feasible densities x in [0, 8]^{P_n} with x_{(n)} = 0
satisfying ALL full Type-I equations (A x)_B = 1 for every mark B with sum(B) <= floor(n/2) - 1:
  - n = 31 (N = 6,842 partitions, m = 508 full Type-I rows, TOP = 14)
  - n = 35 (N = 14,883 partitions, m = 915 full Type-I rows, TOP = 16)

Reconstruction uses strictly upper-triangular pivot back-substitution on the m pivot
columns {sort(B + (n - |B|,)) : 1 <= |B| <= TOP} union {(ceil(n/2), floor(n/2))} from
exact dyadic non-pivot coordinates, yielding exact A x = 1 in QQ with zero matrix
inversion and zero floating-point operations during verification.

Usage:
  python3 -I r30_vn8_primal_brackets.py            # zero-float replay & verify JSON
  python3 -I r30_vn8_primal_brackets.py --red-31   # failing control: V_31(8) <= 0.434100
  python3 -I r30_vn8_primal_brackets.py --red-35   # failing control: V_35(8) <= 0.425350
  python3 -I r30_vn8_primal_brackets.py --red-row  # failing control: perturb one entry -> A x != 1
  python3    r30_vn8_primal_brackets.py --gen      # regenerate JSON (uses numpy/scipy HiGHS)
"""
from collections import Counter
from fractions import Fraction as Fr
from math import factorial
from pathlib import Path
import json
import sys
import time

assert __debug__

# 1-line exact Fraction lower bound on log(2) = 2 * sum_{k>=0} 1 / ((2k+1) * 3^(2k+1)):
# All terms are strictly positive, so any partial sum is a strict lower bound on log(2)!
LOG2_LO = sum(Fr(2, (2 * k + 1) * (3 ** (2 * k + 1))) for k in range(12))
assert LOG2_LO > Fr(69314718, 10**8)
LOG2_GATE = Fr(69314718, 10**8)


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


def build_rows_and_pivots(n):
    h = n // 2
    TOP = h - 1
    L = list(parts(n, n))
    Li = {l: i for i, l in enumerate(L)}
    B_list = [b for sm in range(TOP + 1) for b in parts(sm, sm if sm else 1)]
    m = len(B_list)
    row_exact = []
    for bb in B_list:
        d = {}
        for C in parts(n - sum(bb), n):
            j = Li[tuple(sorted(bb + C, reverse=True))]
            d[j] = d.get(j, Fr(0)) + wf(C)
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
    # Decode compact non-pivot map: keys are string col indices (omitted => 0)
    for k_str, val in nonpiv_encoded.items():
        j = int(k_str)
        assert j != Li[(n,)] and j not in piv_set
        if val == "M":
            x[j] = Fr(M)
        else:
            q = Fr(int(val), S)
            assert 0 <= q <= M
            x[j] = q

    # Strictly upper-triangular back-substitution (decreasing |B|, row m-1 down to 0)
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
        # Deliberately break primal feasibility by shifting one entry by 1/1000
        x[pivots[0]] += Fr(1, 1000)

    # Full zero-float primal feasibility audit on ALL m rows and ALL N columns!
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

    M = 8
    scale_bits = 36
    S = 1 << scale_bits
    entries = {}
    for n, eps_slater, dual_lb in [(31, 5e-5, Fr(434103, 10**6)), (35, 6e-5, Fr(425361, 10**6))]:
        t0 = time.time()
        h, TOP, L, Li, B_list, row_exact, pivots = build_rows_and_pivots(n)
        N, m = len(L), len(B_list)
        piv_set = set(pivots)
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
        assert res.success
        lb_c = np.full(N, 0.2); lb_c[Li[(n,)]] = 0.0
        ub_c = np.full(N, 7.8); ub_c[Li[(n,)]] = 0.0
        res_c = linprog(np.zeros(N), A_eq=A, b_eq=np.ones(m), bounds=list(zip(lb_c, ub_c)), method="highs-ipm")
        assert res_c.success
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
        # Round V_ub up to 7 decimal places for clean rational claim
        v_claim = Fr(-((-V_ub.numerator * 10**7) // V_ub.denominator), 10**7)
        assert dual_lb < V_ub <= v_claim
        print(f"Generated n={n} ({time.time()-t0:.2f}s): N={N}, m={m}, stored_nonpiv={len(nonpiv)}, "
              f"min={float(mn):.2e}, max={float(mx):.6f}, V_{n}(8) in [{float(dual_lb):.6f}, {float(v_claim):.7f}]",
              flush=True)
        entries[str(n)] = dict(
            n=n, M=M, N_cols=N, m_rows=m, TOP=TOP, scale_bits=scale_bits,
            dual_V_lb=dict(num=dual_lb.numerator, den=dual_lb.denominator),
            obj_exact=dict(num=obj.numerator, den=obj.denominator),
            V_ub_claim=dict(num=v_claim.numerator, den=v_claim.denominator),
            nonpiv=nonpiv,
        )

    doc = dict(
        schema="r30_vn8_primal_brackets_v1",
        log2_lo_gate=dict(num=LOG2_GATE.numerator, den=LOG2_GATE.denominator),
        cases=entries,
    )
    dst_path.write_text(json.dumps(doc, separators=(",", ":")) + "\n")
    print(f"Wrote {dst_path} ({dst_path.stat().st_size} bytes)")


def fmt_dec(q, digits=7):
    s = 10**digits
    v = (q.numerator * s) // q.denominator
    return f"{v // s}.{v % s:0{digits}d}"


def verify_json(src_path):
    t0 = time.time()
    doc = json.loads(src_path.read_text())
    assert Fr(doc["log2_lo_gate"]["num"], doc["log2_lo_gate"]["den"]) == LOG2_GATE
    red_31 = "--red-31" in sys.argv
    red_35 = "--red-35" in sys.argv
    red_row = "--red-row" in sys.argv

    for n_str, rec in doc["cases"].items():
        n = rec["n"]
        if red_31 and n != 31:
            continue
        if red_35 and n != 35:
            continue
        if red_row and n != 31:
            continue
        obj, V_ub, mn, mx = reconstruct_exact(n, rec["M"], rec["scale_bits"], rec["nonpiv"], perturb_red=(red_row and n == 31))
        assert obj == Fr(rec["obj_exact"]["num"], rec["obj_exact"]["den"])
        claim = Fr(rec["V_ub_claim"]["num"], rec["V_ub_claim"]["den"])
        dual_lb = Fr(rec["dual_V_lb"]["num"], rec["dual_V_lb"]["den"])
        assert dual_lb < V_ub <= claim
        if red_31 and n == 31:
            assert V_ub <= Fr(434100, 10**6), "RED-31: V_31(8) primal witness exceeds 0.434100"
        if red_35 and n == 35:
            assert V_ub <= Fr(425350, 10**6), "RED-35: V_35(8) primal witness exceeds 0.425350"
        print(f"PASS n={n}: N={rec['N_cols']}, m={rec['m_rows']} exact rows, "
              f"0<={fmt_dec(mn)}..{fmt_dec(mx)}<=8, "
              f"V_{n}(8) in [{fmt_dec(dual_lb, 6)}, {fmt_dec(claim, 7)}] (width={fmt_dec(claim - dual_lb, 7)})",
              flush=True)
    if red_row:
        raise RuntimeError("red-row did not fire")
    print(f"ALL VERIFIED in {int(time.time() - t0)}s")


if __name__ == "__main__":
    p = Path(__file__).resolve().with_suffix(".json")
    if "--gen" in sys.argv:
        generate_json(p)
    else:
        verify_json(p)
