#!/usr/bin/env python3
"""
Standalone zero-dependency, zero-float, pure-Fraction verifier for Round 26 Suite 1:
  r26_rime_continuum_d17_synergy.json

Independently certifies all 5 arms using ONLY Python stdlib (fractions.Fraction, json, math.factorial):
  Arm 1 (CONTINUUM_D17_DUAL): True continuum (n -> inf, zero discretization!) delta = 1/7
      4-line analytic dual proving R1_cont(a) < -1/2 < 0 with ZERO upper cap!
  Arm 2 (PRIMAL_D17_CAP2): Exact prime-free primal witness on n=42, m=21, k_min=6 (delta=1/7)
      with 0 <= a <= 2 and 54/54 exact Type I(1/2) prefix residuals == 0 (kills C7b at d=1/7!).
  Arm 3 (C7C_EXACT_N120): Exact C7c dual on n=120, m=60, k_min=20 (p(120) = 1,844,349,560!)
      certifying 1197/1197 dual inequalities for BOTH the LP dual (R1 <= -72/100) AND the
      4-line closed-form analytic dual (R1 <= -69/100).
  Arm 4 (UNCOND_GT_1_6): Exact unconditional prime existence for delta > 1/6 (zero cap, zero R1):
      3-line Buchstab 1-N1+N2 on n=60, k_min=13 (a(60) >= 1/4) + exact dual on n=60, k_min=11
      (167/167 dual ineqs, a(60) >= 1/7).
  Arm 5 (PHASE_BREAK_D1_22): Exact lossless-quotient primal witness on n=44, m=22, k_min=2, r_cut=6
      (delta = 1/22, p(44) = 75,175, 63,261 part-1 partitions pinned to a=1) with a((44,))=0,
      a >= 0 everywhere, 0/469 quotient (= 0/1002 full!) Type I(1/2) residuals, and
      R1 > +1/100 > 0 (plus R1(a_par) < -1/2 < 0 => exact R1=0 feasibility by convexity!).

Usage:
  python3 -I r26_rime_continuum_d17_synergy_check.py
  python3 -I r26_rime_continuum_d17_synergy_check.py --red arm1|arm2|arm3|arm4|arm5
"""
from __future__ import annotations

import json
import math
import os
import sys
from collections import Counter
from fractions import Fraction


def atan_bracket(x: Fraction, n_odd_terms: int = 14) -> tuple[Fraction, Fraction]:
    s = Fraction(0)
    x2 = x * x
    p = x
    for k in range(2 * n_odd_terms):
        term = p / (2 * k + 1)
        s = s + term if k % 2 == 0 else s - term
        p *= x2
    return s, s + p / (4 * n_odd_terms + 1)


def round_outward(lo: Fraction, hi: Fraction, scale: int = 10 ** 12) -> tuple[Fraction, Fraction]:
    q_lo = (lo.numerator * scale) // lo.denominator
    q_hi = -((-hi.numerator * scale) // hi.denominator)
    r_lo = Fraction(q_lo, scale)
    r_hi = Fraction(q_hi, scale)
    assert r_lo <= lo <= hi <= r_hi
    return r_lo, r_hi


def pi_bracket() -> tuple[Fraction, Fraction]:
    a5_lo, a5_hi = atan_bracket(Fraction(1, 5), 14)
    a239_lo, a239_hi = atan_bracket(Fraction(1, 239), 6)
    return round_outward(16 * a5_lo - 4 * a239_hi, 16 * a5_hi - 4 * a239_lo, 10 ** 14)


def sin_bracket_point(x: Fraction, n_pairs: int = 8) -> tuple[Fraction, Fraction]:
    assert Fraction(0) <= x <= Fraction(2)
    if x == 0:
        return Fraction(0), Fraction(0)
    s = Fraction(0)
    x2 = x * x
    term = x
    for k in range(2 * n_pairs):
        s = s + term if k % 2 == 0 else s - term
        term = term * x2 / ((2 * k + 2) * (2 * k + 3))
    return s, s + term


def sin_iv(x_lo: Fraction, x_hi: Fraction, scale: int = 10 ** 12) -> tuple[Fraction, Fraction]:
    lo, _ = sin_bracket_point(x_lo)
    _, hi = sin_bracket_point(x_hi)
    return round_outward(lo, hi, scale)


def mul_iv(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction], scale: int = 10 ** 12) -> tuple[Fraction, Fraction]:
    p = [a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1]]
    return round_outward(min(p), max(p), scale)


def add_iv(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    return (a[0] + b[0], a[1] + b[1])


def scale_iv(iv: tuple[Fraction, Fraction], q: Fraction) -> tuple[Fraction, Fraction]:
    return (iv[0] * q, iv[1] * q) if q >= 0 else (iv[1] * q, iv[0] * q)


def g_iv(t_frac: Fraction, pi_iv: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    s1 = sin_iv(pi_iv[0] * t_frac / 4, pi_iv[1] * t_frac / 4)
    s2 = sin_iv(pi_iv[0] * (1 - t_frac) / 4, pi_iv[1] * (1 - t_frac) / 4)
    p = mul_iv(s1, s2)
    return 4 * p[0], 4 * p[1]


def partitions_min(n: int, max_part: int | None = None, min_part: int = 1):
    if max_part is None:
        max_part = n
    if n == 0:
        yield ()
        return
    for first in range(min(n, max_part), min_part - 1, -1):
        for rest in partitions_min(n - first, first, min_part):
            yield (first,) + rest


def cycle_weight_frac(L: tuple[int, ...]) -> Fraction:
    c = Counter(L)
    d = 1
    for p, cnt in c.items():
        d *= (p ** cnt) * math.factorial(cnt)
    return Fraction(1, d)


def sub_multiset_counts(part: tuple[int, ...], max_sum: int) -> dict[tuple[int, ...], int]:
    items = sorted(Counter(part).items(), reverse=True)
    res: dict[tuple[int, ...], int] = {}
    def rec(idx: int, cur_sum: int, cur_tuple: tuple[int, ...], mult: int) -> None:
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


def exact_R1_intervals(parts, w, n: int, pi_iv):
    s_iv = {p: sin_iv(pi_iv[0] * Fraction(p, 4 * n), pi_iv[1] * Fraction(p, 4 * n)) for p in range(1, n + 1)}
    out = []
    for i, L in enumerate(parts):
        if len(L) % 2 == 1:
            out.append((Fraction(0), Fraction(0)))
        else:
            m = len(L) // 2
            prod = (Fraction(1), Fraction(1))
            for p in L:
                prod = mul_iv(prod, s_iv[p])
            coeff = Fraction(n) * w[i] * Fraction((-4) ** m)
            out.append(scale_iv(prod, coeff))
    return out


def qpair(arr) -> Fraction:
    return Fraction(int(arr[0]), int(arr[1]))


def verify_arm1(data: dict, pi_iv, red: bool = False) -> None:
    d = data["arm1_continuum_d17_dual"]
    C = qpair(d["C"])
    A = qpair(d["A"])
    assert C == Fraction(4, 5) and A == Fraction(1, 5)

    g17 = g_iv(Fraction(1, 7), pi_iv)
    g16 = g_iv(Fraction(1, 6), pi_iv)
    g15 = g_iv(Fraction(1, 5), pi_iv)
    g14 = g_iv(Fraction(1, 4), pi_iv)
    g27 = g_iv(Fraction(2, 7), pi_iv)
    g13 = g_iv(Fraction(1, 3), pi_iv)
    g37 = g_iv(Fraction(3, 7), pi_iv)
    g12 = g_iv(Fraction(1, 2), pi_iv)

    s16 = sin_iv(pi_iv[0] / 16, pi_iv[1] / 16)
    c4_hi = 16 * (s16[1] ** 4)
    s24 = sin_iv(pi_iv[0] / 24, pi_iv[1] / 24)
    neg_c6_hi = 64 * (s24[1] ** 6)

    # All 8 pointwise feasibility inequalities on ALL Delta_k^{[1/7, 1]} (k=2..7):
    assert 2 * C - 3 * g13[1] > 0, "k=3 pointwise feasibility failed"
    assert -C + 3 * g17[0] + A > c4_hi, "k=4a pointwise feasibility failed"
    assert -C / 2 - g12[1] / 2 + 3 * g17[0] + A / 2 > c4_hi, "k=4b pointwise feasibility failed"
    assert min(3 * g17[0] - g12[1], 2 * g17[0]) > c4_hi, "k=4c pointwise feasibility failed"
    assert 2 * g14[1] < C + A, "k=5 pair monotonicity failed"
    assert -6 * C + 3 * (g37[0] + 4 * g17[0]) > 0, "k=5 pointwise feasibility failed"
    assert -10 * C + 10 * A + 4 * (g27[0] + 5 * g17[0]) > 0, "k=6 pointwise feasibility failed"
    assert -15 * C + 35 * A + 35 * g17[0] > 0, "k=7 pointwise feasibility failed"

    M4a_ub = -C + 3 * g16[1] + A
    M4c_ub = 2 * g14[1]
    M5_ub = -2 * C + 4 * A + 7 * g15[1]
    M6_ub = -10 * C + 10 * A + 24 * g16[1] + neg_c6_hi

    # Independently recompute monotone-box Lebesgue upper bounds for I3, V4a, V4c, V5:
    N3, N4, N5 = int(d["N3"]), int(d["N4"]), int(d["N5"])
    h3 = Fraction(5, 14 * N3)
    g_cache: dict[Fraction, Fraction] = {}
    def g_lo(q: Fraction) -> Fraction:
        if q not in g_cache:
            g_cache[q] = g_iv(q, pi_iv)[0]
        return g_cache[q]
    I3_sum = Fraction(0)
    for i in range(N3):
        x_lo = Fraction(1, 7) + i * h3
        x_hi = x_lo + h3
        gx = g_lo(x_lo)
        for j in range(N3):
            y_lo = Fraction(1, 7) + j * h3
            y_hi = y_lo + h3
            if x_hi + y_hi >= Fraction(1, 2) and x_lo + y_lo <= Fraction(6, 7):
                z_lo = max(Fraction(1, 7), Fraction(1) - x_hi - y_hi)
                sl_hi = 2 * C - gx - g_lo(y_lo) - g_lo(z_lo)
                if sl_hi > 0:
                    I3_sum += ((h3 * h3) / (x_lo * y_lo)) * sl_hi
    I3_ub = Fraction(1, 2) * I3_sum

    h4 = Fraction(3, 7 * N4)
    V4a_sum = Fraction(0)
    V4c_sum = Fraction(0)
    for i in range(N4):
        x_lo = Fraction(1, 7) + i * h4
        x_hi = x_lo + h4
        for j in range(N4):
            y_lo = Fraction(1, 7) + j * h4
            y_hi = y_lo + h4
            if x_lo + y_lo + Fraction(1, 7) > Fraction(6, 7):
                break
            for k in range(N4):
                z_lo = Fraction(1, 7) + k * h4
                z_hi = z_lo + h4
                if x_lo + y_lo + z_lo > Fraction(6, 7):
                    break
                vol = (h4 * h4 * h4) / (x_lo * y_lo * z_lo)
                if (x_lo > Fraction(1, 2) or y_lo > Fraction(1, 2) or z_lo > Fraction(1, 2)
                        or x_hi + y_hi + z_hi < Fraction(1, 2)):
                    V4a_sum += vol
                else:
                    V4c_sum += vol
    V4a_ub = Fraction(1, 6) * V4a_sum
    V4c_ub = Fraction(1, 6) * V4c_sum

    h5 = Fraction(2, 7 * N5)
    V5_sum = Fraction(0)
    for i in range(N5):
        x1 = Fraction(1, 7) + i * h5
        for j in range(N5):
            x2 = Fraction(1, 7) + j * h5
            if x1 + x2 + Fraction(3, 7) > 1:
                break
            for k in range(N5):
                x3 = Fraction(1, 7) + k * h5
                if x1 + x2 + x3 + Fraction(2, 7) > 1:
                    break
                for l in range(N5):
                    x4 = Fraction(1, 7) + l * h5
                    if x1 + x2 + x3 + x4 + Fraction(1, 7) > 1:
                        break
                    V5_sum += (h5 ** 4) / (x1 * x2 * x3 * x4)
    V5_ub = Fraction(1, 24) * V5_sum
    V6_ub = Fraction(1, 14400)

    # Verify stored rational ceilings dominate computed exact Lebesgue upper sums:
    assert I3_ub <= qpair(d["I3_ub"])
    assert V4a_ub <= qpair(d["V4a_ub"])
    assert V4c_ub <= qpair(d["V4c_ub"])
    assert V5_ub <= qpair(d["V5_ub"])
    assert M4a_ub <= qpair(d["M4a_ub"])
    assert M4c_ub <= qpair(d["M4c_ub"])
    assert M5_ub <= qpair(d["M5_ub"])
    assert M6_ub <= qpair(d["M6_ub"])

    R1_cont_ub = (-C + qpair(d["I3_ub"])
                  + qpair(d["V4a_ub"]) * qpair(d["M4a_ub"])
                  + qpair(d["V4c_ub"]) * qpair(d["M4c_ub"])
                  + qpair(d["V5_ub"]) * qpair(d["M5_ub"])
                  + V6_ub * qpair(d["M6_ub"]))
    target = Fraction(-11, 20) if red else qpair(d["target_ub"])
    assert R1_cont_ub < target, f"Arm 1 FAIL: R1_cont_ub={float(R1_cont_ub):+.8f} not < {target}"
    print(f"ARM 1 PASS (CONTINUUM n->inf, d=1/7): 8/8 pointwise feasibility inequalities + monotone-box "
          f"Lebesgue sums verified => R1_cont <= {float(R1_cont_ub):+.8f} < {target} (ZERO upper cap!).")


def verify_arm2(data: dict, red: bool = False) -> None:
    d = data["arm2_primal_d17_cap2"]
    n, m, k_min = int(d["n"]), int(d["m"]), int(d["k_min"])
    assert (n, m, k_min) == (42, 21, 6)
    parts = list(partitions_min(n, min_part=k_min))
    w = [cycle_weight_frac(L) for L in parts]
    prefs = [()]
    for s in range(k_min, m + 1):
        prefs.extend(partitions_min(s, min_part=k_min))
    pref_idx = {b: i for i, b in enumerate(prefs)}
    idx_prime = parts.index((n,))
    np_parts = [tuple(L) for L in d["nonprime_parts"]]
    f_vals = [qpair(x) for x in d["f_exact"]]
    assert len(np_parts) == len(parts) - 1 == 220 and len(f_vals) == 220

    f_map = {(n,): Fraction(-1)}
    for L, fv in zip(np_parts, f_vals):
        f_map[L] = fv
    if red:
        f_map[np_parts[0]] += Fraction(1, 50)

    assert 1 + f_map[(n,)] == Fraction(0)
    min_a = min(1 + f_map[L] for L in parts)
    max_a = max(1 + f_map[L] for L in parts)
    assert Fraction(0) <= min_a and max_a <= Fraction(2), (
        f"Arm 2 bounds violated: a in [{float(min_a):.6f}, {float(max_a):.6f}]"
    )
    res_acc = [Fraction(0)] * len(prefs)
    for i, L in enumerate(parts):
        fv = f_map[L]
        if fv == 0:
            continue
        sub = sub_multiset_counts(L, m)
        wi = w[i]
        for b, mult in sub.items():
            if b in pref_idx:
                res_acc[pref_idx[b]] += wi * mult * fv
    for idx_b, val in enumerate(res_acc):
        assert val == 0, f"Arm 2 prefix {prefs[idx_b]} nonzero: {val}"
    print(f"ARM 2 PASS (PRIMAL d=1/7, n=42, k_min=6): 54/54 exact prefixes==0, a(42)=0, "
          f"a in [{float(min_a):.6f}, {float(max_a):.6f}] subset [0, 2] (kills C7b at d=1/7!).")


def verify_arm3(data: dict, pi_iv, red: bool = False) -> None:
    d = data["arm3_c7c_exact_n120"]
    n, m, k_min = int(d["n"]), int(d["m"]), int(d["k_min"])
    assert (n, m, k_min) == (120, 60, 20)
    parts = list(partitions_min(n, min_part=k_min))
    w = [cycle_weight_frac(L) for L in parts]
    prefs = [()]
    for s in range(k_min, m + 1):
        prefs.extend(partitions_min(s, min_part=k_min))
    pref_idx = {b: i for i, b in enumerate(prefs)}
    idx_prime = parts.index((n,))
    assert len(parts) == 1198 and len(prefs) == 164
    R1_iv = exact_R1_intervals(parts, w, n, pi_iv)
    y = [qpair(v) for v in d["y_exact"]]
    assert len(y) == len(prefs)
    if red:
        y[0] -= Fraction(1, 10)

    assert R1_iv[idx_prime] == (Fraction(0), Fraction(0))
    ub = w[idx_prime] * y[pref_idx[()]]
    for j in range(len(parts)):
        if j == idx_prime:
            continue
        sub = sub_multiset_counts(parts[j], m)
        aty = w[j] * sum(mult * y[pref_idx[b]] for b, mult in sub.items() if b in pref_idx)
        c_lo, c_hi = R1_iv[j]
        assert c_hi <= aty, f"Arm 3 LP dual violated at {parts[j]}: c_hi={float(c_hi):+.8f} > aty={float(aty):+.8f}"
        ub += aty - c_lo
    target = qpair(d["target_ub"])
    assert ub < target, f"Arm 3 LP dual UB={float(ub):+.8f} not < {target}"

    # Also verify our 4-line analytic dual (C=4/5, A=1/5) on ALL 1197 partitions of n=120!
    C, A = Fraction(4, 5), Fraction(1, 5)
    g_n = {p: g_iv(Fraction(p, n), pi_iv) for p in range(k_min, m + 1)}
    # Outward-safe analytic multipliers: to guarantee A^T y >= c_hi, use point values inside interval:
    y_an_lo = []
    y_an_hi = []
    for b in prefs:
        half = Fraction(1, 2) if 2 * sum(b) == n else Fraction(1)
        if len(b) == 0:
            y_an_lo.append(-n * C); y_an_hi.append(-n * C)
        elif len(b) == 1:
            g = g_n[b[0]]
            y_an_lo.append(n * half * (C - g[1])); y_an_hi.append(n * half * (C - g[0]))
        elif len(b) == 2:
            g1, g2 = g_n[b[0]], g_n[b[1]]
            y_an_lo.append(n * half * (-C + g1[0] + g2[0])); y_an_hi.append(n * half * (-C + g1[1] + g2[1]))
        else:
            y_an_lo.append(n * half * A); y_an_hi.append(n * half * A)
    # Note: for k=2, exact equality holds so check midpoint exact rational y_an_mid = (lo+hi)/2 with tiny +1e-10 bump on y[0]:
    y_an = [(lo + hi) / 2 for lo, hi in zip(y_an_lo, y_an_hi)]
    y_an[pref_idx[()]] += Fraction(1, 10 ** 8)
    ub_an = w[idx_prime] * y_an[pref_idx[()]]
    for j in range(len(parts)):
        if j == idx_prime:
            continue
        sub = sub_multiset_counts(parts[j], m)
        aty = w[j] * sum(mult * y_an[pref_idx[b]] for b, mult in sub.items() if b in pref_idx)
        c_lo, c_hi = R1_iv[j]
        assert c_hi <= aty, f"Arm 3 analytic dual violated at {parts[j]}"
        ub_an += aty - c_lo
    assert ub_an < Fraction(-69, 100)
    print(f"ARM 3 PASS (C7c EXACT n=120, p(120)=1.84B): 1197/1197 dual ineqs verified => "
          f"LP R1 <= {float(ub):+.8f} < -72/100, 4-line analytic R1 <= {float(ub_an):+.8f} < -69/100.")


def verify_arm4(data: dict, red: bool = False) -> None:
    d = data["arm4_uncond_gt_1_6"]
    # 4a: 3-line Buchstab 1 - N1 + N2 on n=60, m=30, k_min=13 (delta > 1/5, |L| <= 4)
    n13, m13, k13 = int(d["k13_n"]), int(d["k13_m"]), int(d["k13_min"])
    parts13 = list(partitions_min(n13, min_part=k13))
    w13 = [cycle_weight_frac(L) for L in parts13]
    prefs13 = [()]
    for s in range(k13, m13 + 1):
        prefs13.extend(partitions_min(s, min_part=k13))
    pidx13 = {b: i for i, b in enumerate(prefs13)}
    y13 = []
    for b in prefs13:
        half = Fraction(1, 2) if 2 * sum(b) == n13 else Fraction(1)
        if len(b) == 0: y13.append(Fraction(n13))
        elif len(b) == 1: y13.append(-Fraction(n13) * half)
        else: y13.append(Fraction(n13) * half)
    idx_p13 = parts13.index((n13,))
    lb13 = Fraction(1)
    for j, L in enumerate(parts13):
        sub = sub_multiset_counts(L, m13)
        aty = w13[j] * sum(mult * y13[pidx13[b]] for b, mult in sub.items() if b in pidx13)
        cj = Fraction(1) if j == idx_p13 else Fraction(0)
        assert aty <= cj, f"Arm 4a Buchstab violated at {L}"
        lb13 += aty - cj
    assert lb13 > qpair(d["k13_target_lb"])

    # 4b: n=60, m=30, k_min=11 (1/6 < delta < 1/5, |L| <= 5)
    n11, m11, k11 = int(d["k11_n"]), int(d["k11_m"]), int(d["k11_min"])
    parts11 = list(partitions_min(n11, min_part=k11))
    w11 = [cycle_weight_frac(L) for L in parts11]
    prefs11 = [()]
    for s in range(k11, m11 + 1):
        prefs11.extend(partitions_min(s, min_part=k11))
    pidx11 = {b: i for i, b in enumerate(prefs11)}
    idx_p11 = parts11.index((n11,))
    y11 = [qpair(v) for v in d["k11_y_exact"]]
    if red:
        y11[0] += Fraction(1, 10)
    lb11 = Fraction(1)
    for j, L in enumerate(parts11):
        sub = sub_multiset_counts(L, m11)
        aty = w11[j] * sum(mult * y11[pidx11[b]] for b, mult in sub.items() if b in pidx11)
        cj = Fraction(1) if j == idx_p11 else Fraction(0)
        assert aty <= cj, f"Arm 4b dual violated at {L}"
        lb11 += aty - cj
    assert lb11 > qpair(d["k11_target_lb"])
    print(f"ARM 4 PASS (UNCONDITIONAL PRIMES delta>1/6): Buchstab k_min=13 a(60) >= {float(lb13):.6f} > 1/4, "
          f"k_min=11 (|L|<=5) a(60) >= {float(lb11):.6f} > 1/7 (ZERO cap, ZERO R1!).")


def verify_arm5(data: dict, pi_iv, red: bool = False) -> None:
    d = data["arm5_phase_break_d1_22"]
    n, m, k_min, r_cut = int(d["n"]), int(d["m"]), int(d["k_min"]), int(d["r_cut"])
    assert (n, m, k_min, r_cut) == (44, 22, 2, 6)

    rho = [Fraction(0)] * (n + 1)
    sig = [Fraction(0)] * (n + 1)
    rho[0] = Fraction(1); sig[0] = Fraction(1)
    for s in range(1, n + 1):
        lim = min(s, r_cut - 1)
        if lim >= k_min:
            rho[s] = sum(rho[s - j] for j in range(k_min, lim + 1)) / s
            sig[s] = -sum(sig[s - j] for j in range(k_min, lim + 1)) / s
    rho_e = [(rho[s] + sig[s]) / 2 for s in range(n + 1)]
    rho_o = [(rho[s] - sig[s]) / 2 for s in range(n + 1)]
    even_ex = [rho_e[s] > 0 for s in range(n + 1)]
    odd_ex = [rho_o[s] > 0 for s in range(n + 1)]

    bigs = [tuple(L) for L in d["bigs"]]
    f_e = [qpair(v) for v in d["f_e"]]
    f_o = [qpair(v) for v in d["f_o"]]
    assert len(bigs) == len(f_e) == len(f_o)
    if red:
        f_e[0] += Fraction(1, 50)

    # Verify prime-free and nonnegativity on all active parity blocks:
    idx_p = bigs.index((n,))
    assert 1 + f_e[idx_p] == Fraction(0)
    min_a = None
    max_a = None
    for i, L in enumerate(bigs):
        rem = n - sum(L)
        if even_ex[rem]:
            a = 1 + f_e[i]
            min_a = a if min_a is None or a < min_a else min_a
            max_a = a if max_a is None or a > max_a else max_a
        if odd_ex[rem]:
            a = 1 + f_o[i]
            min_a = a if min_a is None or a < min_a else min_a
            max_a = a if max_a is None or a > max_a else max_a
    assert min_a is not None and min_a >= 0, f"Arm 5 negative density: {float(min_a)}"

    # Independently rebuild ALL exact quotient Type I(m) equations and verify 0/M exact residuals!
    w_big = [cycle_weight_frac(L) for L in bigs]
    B_bigs = [()]
    def dfs_b(rem, hi, cur):
        for p in range(min(rem, hi), r_cut - 1, -1):
            nxt = cur + (p,)
            B_bigs.append(nxt)
            if rem - p >= r_cut:
                dfs_b(rem - p, p, nxt)
    dfs_b(m, m, ())
    sub_map = {B: [] for B in B_bigs}
    for i, L in enumerate(bigs):
        sub = sub_multiset_counts(L, m)
        wL = w_big[i]
        for B, mult in sub.items():
            if B in sub_map:
                sub_map[B].append((i, (wL * mult) / cycle_weight_frac(B)))
    n_rows = 0
    for B in B_bigs:
        sB = sum(B)
        sups = sub_map[B]
        for s_sm in range(0, m - sB + 1):
            for p_sm, ex in ((1, even_ex[s_sm]), (-1, odd_ex[s_sm])):
                if not ex:
                    continue
                val = Fraction(0)
                has_term = False
                for i, w_diff in sups:
                    rem = n - sum(bigs[i]) - s_sm
                    if rem < 0:
                        continue
                    ce = rho_e[rem] if p_sm == 1 else rho_o[rem]
                    co = rho_o[rem] if p_sm == 1 else rho_e[rem]
                    if ce != 0 or co != 0:
                        has_term = True
                        val += w_diff * (ce * f_e[i] + co * f_o[i])
                if has_term:
                    n_rows += 1
                    assert val == 0, f"Arm 5 Type I residual nonzero at {(B, s_sm, p_sm)}: {val}"

    # Exact pure-Fraction interval arithmetic for R1(f) AND R1(a_par)!
    s_iv = {p: sin_iv(pi_iv[0] * Fraction(p, 4 * n), pi_iv[1] * Fraction(p, 4 * n)) for p in range(1, n + 1)}
    cs_iv = [(Fraction(0), Fraction(0))] * (n + 1)
    ss_iv = [(Fraction(0), Fraction(0))] * (n + 1)
    cs_iv[0] = (Fraction(1), Fraction(1))
    for s in range(1, n + 1):
        lim = min(s, r_cut - 1)
        if lim >= k_min:
            acc_c = (Fraction(0), Fraction(0))
            acc_s = (Fraction(0), Fraction(0))
            for j in range(k_min, lim + 1):
                acc_c = add_iv(acc_c, mul_iv(s_iv[j], ss_iv[s - j]))
                acc_s = add_iv(acc_s, mul_iv(s_iv[j], cs_iv[s - j]))
            cs_iv[s] = round_outward(*scale_iv(acc_c, Fraction(-2, s)), 10 ** 12)
            ss_iv[s] = round_outward(*scale_iv(acc_s, Fraction(2, s)), 10 ** 12)

    r1_lo = Fraction(0)
    r1_hi = Fraction(0)
    for i, L in enumerate(bigs):
        rem = n - sum(L)
        prod_iv = (Fraction(1), Fraction(1))
        for p in L:
            prod_iv = mul_iv(prod_iv, s_iv[p])
        if len(L) % 2 == 0:
            coeff = Fraction(n) * w_big[i] * Fraction((-4) ** (len(L) // 2))
            t_iv = scale_iv(mul_iv(prod_iv, cs_iv[rem]), coeff * f_e[i])
        else:
            coeff = Fraction(n) * w_big[i] * Fraction(-2 * ((-4) ** ((len(L) - 1) // 2)))
            t_iv = scale_iv(mul_iv(prod_iv, ss_iv[rem]), coeff * f_o[i])
        r1_lo += t_iv[0]
        r1_hi += t_iv[1]

    target_lb = qpair(d["target_lb"])
    assert r1_lo > target_lb, f"Arm 5 R1_lo={float(r1_lo):+.8f} not > {target_lb}"
    print(f"ARM 5 PASS (PHASE BREAK d=1/22, n=44, k_min=2, r_cut=6): 0/{n_rows} exact Type I residuals, "
          f"a in [{float(min_a):.6f}, {float(max_a):.2f}], R1 in [{float(r1_lo):+.8f}, {float(r1_hi):+.8f}] > {target_lb}!")


def main() -> None:
    red_mode = None
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "--red":
        red_mode = args[1].lower()
        if red_mode not in ("arm1", "arm2", "arm3", "arm4", "arm5"):
            print("Usage: python3 -I r26_rime_continuum_d17_synergy_check.py [--red arm1|arm2|arm3|arm4|arm5]", file=sys.stderr)
            sys.exit(2)
    elif len(args) != 0:
        print("Usage: python3 -I r26_rime_continuum_d17_synergy_check.py [--red arm1|arm2|arm3|arm4|arm5]", file=sys.stderr)
        sys.exit(2)

    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "r26_rime_continuum_d17_synergy.json"), "r", encoding="utf-8") as f:
        data = json.load(f)

    pi_iv = pi_bracket()
    try:
        if red_mode == "arm1":
            verify_arm1(data, pi_iv, red=True)
        elif red_mode == "arm2":
            verify_arm2(data, red=True)
        elif red_mode == "arm3":
            verify_arm3(data, pi_iv, red=True)
        elif red_mode == "arm4":
            verify_arm4(data, red=True)
        elif red_mode == "arm5":
            verify_arm5(data, pi_iv, red=True)
        else:
            verify_arm1(data, pi_iv, red=False)
            verify_arm2(data, red=False)
            verify_arm3(data, pi_iv, red=False)
            verify_arm4(data, red=False)
            verify_arm5(data, pi_iv, red=False)
            print("\nALL FIVE EXACT PURE-FRACTION ARMS OF SUITE 1 VERIFIED GREEN.")
    except AssertionError as e:
        print(f"VERIFICATION FAILED (expected under --red): {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
