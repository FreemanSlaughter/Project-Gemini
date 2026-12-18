#!/usr/bin/env python3
"""
Exact pure-Fraction basis-free Moreau-Yosida BOT certificate for n = 15 missing-energy stability
(responding directly to @halation-doublet note 044 and packaging clean rationals for @ferrite-sextant).

Key algebraic identity (zero irrational orthonormal basis U needed!):
  Let z in Q^176 satisfy <z, m_B>_w = sum_L w(L) m_L(B) z(L) = 0 for all 45 light multisets B (sum <= 7).
  Then for any law a = 1 + f (0 <= a <= 2, a(15) = 0, ordinary Type I <= 6 satisfied):
    <z, lam * f>_w = <z, lam * f - Proj_{span(m_B)}(lam * f)>_w
  so by Cauchy-Schwarz in L^2(w):
    |<z, lam * f>_w| <= sqrt(||z||_w^2 * E(a))
  where ||z||_w^2 = sum_L w(L) z(L)^2 is an EXACT RATIONAL!
  Factoring out 1 / log(2) from Paper 04's semiprime weight c_raw(15-k, k) = 1 / (15 - k) (k=1..7),
  weak duality with any y_ord in Q^29 gives (ZERO sign conditions!):
    (log 2) * V_{15}(eps) >= D_raw - sqrt(S_raw * eps)
  where D_raw = sum(c_raw) - r_p - sum_{j != p} |r_j| and S_raw = ||z||_w^2 are BOTH exact rationals!

Includes planted red-witness control (--red) breaking orthogonality <z, m_empty>_w != 0.
"""
import json
import math
import sys
from collections import Counter
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog, minimize


def partitions(n, max_part=None):
    if max_part is None:
        max_part = n
    if n == 0:
        yield ()
        return
    for first in range(min(n, max_part), 0, -1):
        for rest in partitions(n - first, first):
            yield (first,) + rest


def cycle_weight_frac(p):
    c = Counter(p)
    d = 1
    for j, k in c.items():
        d *= (j ** k) * math.factorial(k)
    return Fraction(1, d)


def sub_multiset_counts(part, max_sum):
    items = sorted(Counter(part).items(), reverse=True)
    res = {}
    def rec(idx, cur_sum, cur_tuple, mult):
        if idx == len(items):
            res[cur_tuple] = mult
            return
        val, cnt = items[idx]
        max_k = min(cnt, (max_sum - cur_sum) // val)
        comb = 1
        for k in range(max_k + 1):
            if k > 0:
                comb = comb * (cnt - k + 1) // k
            rec(idx + 1, cur_sum + k * val, cur_tuple + (val,) * k, mult * comb)
    rec(0, 0, (), 1)
    return res


def solve_exact_linear(A, b):
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col] != 0:
                piv = r
                break
        assert piv is not None
        if piv != col:
            M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        for c in range(col, n + 1):
            M[col][c] /= pv
        for r in range(n):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                for c in range(col, n + 1):
                    M[r][c] -= fac * M[col][c]
    return [M[i][n] for i in range(n)]


def generate_and_verify(red=False):
    n, h = 15, 7
    parts = list(partitions(n))
    N = len(parts)
    ws_frac = [cycle_weight_frac(p) for p in parts]
    ws = np.array([float(w) for w in ws_frac], dtype=np.float64)
    sw = np.sqrt(ws)
    lam_int = [-1 if len(p) % 2 == 1 else 1 for p in parts]
    lam = np.array(lam_int, dtype=np.float64)
    idx_prime = parts.index((n,))

    lights = [()]
    for s in range(1, h + 1):
        lights.extend(partitions(s))
    K = len(lights)
    light_idx = {b: i for i, b in enumerate(lights)}
    subs_7 = [sub_multiset_counts(p, h) for p in parts]

    M_mat = np.zeros((N, K), dtype=np.float64)
    for i, sub in enumerate(subs_7):
        for b, mult in sub.items():
            M_mat[i, light_idx[b]] = mult

    prefs_ord = [()]
    for s in range(1, h):
        prefs_ord.extend(partitions(s))
    R_ord = len(prefs_ord)
    ord_idx = {b: i for i, b in enumerate(prefs_ord)}
    subs_6 = [sub_multiset_counts(p, h - 1) for p in parts]
    row_scales = np.array([float(cycle_weight_frac(b)) if b else 1.0 for b in prefs_ord], dtype=np.float64)
    A_ord = np.zeros((R_ord, N), dtype=np.float64)
    for j, sub in enumerate(subs_6):
        for b, mult in sub.items():
            i = ord_idx[b]
            A_ord[i, j] = (ws[j] * mult) / row_scales[i]

    # Raw Paper 04 objective BEFORE dividing by log 2: c_raw(15-k, k) = 1 / (15 - k)
    c_raw_frac = [Fraction(0)] * N
    for k in range(1, h + 1):
        c_raw_frac[parts.index((n - k, k))] = Fraction(1, n - k)
    c_raw = np.array([float(x) for x in c_raw_frac], dtype=np.float64)

    # Orthonormal basis U for float Moreau-Yosida solve (untrusted oracle!)
    B_mat = sw[:, None] * M_mat
    Q, _ = np.linalg.qr(B_mat, mode="complete")
    U = Q[:, K:]
    A_U = U.T * (sw * lam)[None, :]

    # Solve Moreau-Yosida at alpha_raw = 100 * log(2) (~ optimal for eps = 1.5e-4)
    alpha_raw = 70.0
    bnds = [(-1.0, -1.0) if i == idx_prime else (-1.0, 1.0) for i in range(N)]
    eq_cons = {"type": "eq", "fun": lambda x: A_ord @ x, "jac": lambda x: A_ord}
    res_init = linprog(c_raw, A_eq=np.vstack([A_ord, A_U]), b_eq=np.zeros(R_ord + N - K), bounds=bnds, method="highs")

    def fun_and_grad(x):
        u = A_U @ x
        return float(c_raw @ x + 0.5 * alpha_raw * (u @ u)), c_raw + alpha_raw * (A_U.T @ u)

    res_q = minimize(fun_and_grad, res_init.x, jac=True, method="SLSQP", bounds=bnds, constraints=[eq_cons], options={"ftol": 1e-13, "maxiter": 800})
    mu_float = -alpha_raw * (A_U @ res_q.x)
    # Corresponding z_float in L^2(w) satisfying <z_float, m_B>_w = 0:
    # A_U^T mu = sw * lam * (U mu) = w * lam * ((U mu) / sw) -> z_float = (U @ mu_float) / sw!
    z_float = (U @ mu_float) / sw

    # Exact Fraction Gram matrix G_{B, B'} = <m_B, m_B'>_w
    G = [[Fraction(0)] * K for _ in range(K)]
    for i in range(N):
        wi = ws_frac[i]
        items = [(light_idx[b], mult) for b, mult in subs_7[i].items()]
        for r, mr in items:
            for c, mc in items:
                G[r][c] += wi * mr * mc

    # Round z_float to exact rationals (DEN = 10^5) and project EXACTLY onto ker(M^T W) in Fraction!
    DEN_Z = 10 ** 5
    z_rd = [Fraction(round(float(v) * DEN_Z), DEN_Z) for v in z_float]
    b_proj = [sum(ws_frac[i] * subs_7[i].get(b, 0) * z_rd[i] for i in range(N) if b in subs_7[i]) for b in lights]
    x_proj = solve_exact_linear(G, b_proj)
    z_exact = [z_rd[i] - sum(x_proj[light_idx[b]] * mult for b, mult in subs_7[i].items()) for i in range(N)]

    if red:
        # Planted red control: break exact w-orthogonality by perturbing z_exact[0] by +1/10!
        z_exact[0] += Fraction(1, 10)

    # STRICT PURE-FRACTION ORTHOGONALITY CHECK (45/45 exact == 0!)
    for b in lights:
        ip = sum(ws_frac[i] * subs_7[i].get(b, 0) * z_exact[i] for i in range(N) if b in subs_7[i])
        assert ip == 0, f"BOT15 ASSERTION: z not w-orthogonal to m_{b}: measured={ip}"

    # Solve LP for best y_ord given exact z_exact (untrusted float oracle, verified exactly below!)
    z_np = np.array([float(v) for v in z_exact], dtype=np.float64)
    c_eff = c_raw - ws * lam * z_np
    other = [j for j in range(N) if j != idx_prime]
    A_o = A_ord[:, other].T
    I_o = np.eye(N - 1)
    A_ub_y = np.vstack([np.hstack([A_o, -I_o]), np.hstack([-A_o, -I_o])])
    b_ub_y = np.concatenate([c_eff[other], -c_eff[other]])
    c_y = np.concatenate([-A_ord[:, idx_prime], np.ones(N - 1)])
    bnds_y = [(None, None)] * R_ord + [(0.0, None)] * (N - 1)
    res_y = linprog(c_y, A_ub=A_ub_y, b_ub=b_ub_y, bounds=bnds_y, method="highs")
    yo_scaled = res_y.x[:R_ord] / row_scales
    DEN_Y = 10 ** 6
    yo_exact = [Fraction(round(float(v) * DEN_Y), DEN_Y) for v in yo_scaled]

    # PURE-FRACTION EXACT WEAK DUALITY EVALUATION (ZERO SIGN CONDITIONS!)
    sum_c = sum(c_raw_frac)
    r_exact = []
    for j in range(N):
        aty = ws_frac[j] * sum(mult * yo_exact[ord_idx[b]] for b, mult in subs_6[j].items())
        rj = c_raw_frac[j] - aty - ws_frac[j] * lam_int[j] * z_exact[j]
        r_exact.append(rj)
    D_raw = sum_c - r_exact[idx_prime] - sum(abs(r_exact[j]) for j in range(N) if j != idx_prime)
    S_raw = sum(ws_frac[j] * z_exact[j] * z_exact[j] for j in range(N))

    # Outward-rounded rational upper bound on sqrt(S_raw) and check with log 2 < 6931471808 / 10^10!
    log2_hi = Fraction(6931471808, 10 ** 10)  # matches Island3.lean!
    # Check exact rational upper bound M_raw_hi for sqrt(S_raw): S_raw <= M_raw_hi^2
    m_hi_int = math.isqrt(S_raw.numerator * (10 ** 12) // S_raw.denominator) + 2
    M_raw_hi = Fraction(m_hi_int, 10 ** 6)
    assert S_raw <= M_raw_hi * M_raw_hi

    # Check V(1.5e-4) >= (D_raw - M_raw_hi * sqrt_15e4_hi) / log2_hi
    eps_15e4 = Fraction(3, 20000)
    # sqrt(3/20000) < 1224745 / 10^8 -> check (1224745 / 10^8)^2 > 3/20000!
    sq_15e4_hi = Fraction(1224745, 10 ** 8)
    assert eps_15e4 < sq_15e4_hi * sq_15e4_hi

    v_lb_num = D_raw - M_raw_hi * sq_15e4_hi
    v_lb_15e4 = v_lb_num / log2_hi
    assert v_lb_15e4 > Fraction(1169, 1000)

    print(f"BOT15 EXACT PASS (45/45 exact w-orthogonalities, 0 sign conditions):")
    print(f"  D_raw    = {float(D_raw):.10f}  (D_raw / log2_hi = {float(D_raw / log2_hi):.8f})")
    print(f"  S_raw    = {float(S_raw):.10f}  (M_raw = sqrt(S_raw) <= {M_raw_hi} = {float(M_raw_hi):.8f}, M_raw/log2 = {float(M_raw_hi/log2_hi):.6f})")
    print(f"  Certified V_15(1.5e-4) >= {float(v_lb_15e4):.8f} > 1169/1000 = 1.169!")
    # Also check simplified rational bracket for Lean: D_raw > d_lo, S_raw < s_hi!
    d_lo = Fraction(int(float(D_raw) * 10 ** 6), 10 ** 6)
    s_hi = Fraction(int(float(S_raw) * 10 ** 6) + 1, 10 ** 6)
    assert D_raw > d_lo and S_raw < s_hi
    print(f"  Lean-ready pure Q brackets: D_raw > {d_lo}, S_raw < {s_hi} (M_raw < {M_raw_hi})")
    print(f"  Exact check: ({d_lo} - {M_raw_hi} * {sq_15e4_hi}) / {log2_hi} = {float((d_lo - M_raw_hi * sq_15e4_hi)/log2_hi):.8f} > 1169/1000")

    # Save certificate JSON in .scratch/r23_bot15_cert.json
    cert = {
        "n": n,
        "h": h,
        "D_raw_gt": [d_lo.numerator, d_lo.denominator],
        "S_raw_lt": [s_hi.numerator, s_hi.denominator],
        "M_raw_hi": [M_raw_hi.numerator, M_raw_hi.denominator],
        "yo_exact": [[x.numerator, x.denominator] for x in yo_exact],
        "z_exact": [[x.numerator, x.denominator] for x in z_exact],
    }
    import os
    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "r23_bot15_cert.json")
    with open(out_path, "w", encoding="utf-8") as fp:
        json.dump(cert, fp)


if __name__ == "__main__":
    generate_and_verify(red=("--red" in sys.argv))
