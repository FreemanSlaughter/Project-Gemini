#!/usr/bin/env python3
"""Standalone zero-float pure-Fraction verifier for Round 24 simultaneous
1-pt+2-pt rough Chowla = 0 and 1-pt+2-pt Pouly R(1) = 0 crossing at n = 23, m = 10 (M = 2)
via the Rank-1 Parity Lift a(L1, L2) = 1 - f1(L1)*f1(L2), plus exact dual contrasts at
n = 21, m = 9 (R(1) <= -1/2000) and n = 23, m = 10 (R(3) <= -11/10).

Usage:
  python3 -I r24_n23_chowla_pouly_lift_verify.py                      # full green check
  python3 -I r24_n23_chowla_pouly_lift_verify.py --red n23_perturb    # red control 1 (exit 1)
  python3 -I r24_n23_chowla_pouly_lift_verify.py --red n21_dual       # red control 2 (exit 1)
  python3 -I r24_n23_chowla_pouly_lift_verify.py --red n23_r3_dual    # red control 3 (exit 1)
"""
import json, math, os, sys
from collections import Counter
from fractions import Fraction


def partitions(n, max_v=None):
    if max_v is None:
        max_v = n
    if n == 0:
        yield ()
        return
    for v in range(min(n, max_v), 0, -1):
        for rest in partitions(n - v, v):
            yield (v,) + rest


def z_L(L):
    c = Counter(L)
    res = 1
    for k, m in c.items():
        res *= (k ** m) * math.factorial(m)
    return res


def mult_B_in_L(B, L):
    cB = Counter(B)
    cL = Counter(L)
    res = 1
    for k, m in cB.items():
        if cL[k] < m:
            return 0
        for i in range(m):
            res *= (cL[k] - i)
    return res


def outward_round(lo: Fraction, hi: Fraction, scale: int = 10**18):
    """Mathematically sound outward rounding to denominator `scale`: r_lo <= lo <= hi <= r_hi."""
    lo_n = (lo.numerator * scale) // lo.denominator
    hi_n = (hi.numerator * scale + hi.denominator - 1) // hi.denominator
    r_lo = Fraction(lo_n, scale)
    r_hi = Fraction(hi_n, scale)
    assert r_lo <= lo and hi <= r_hi
    return r_lo, r_hi


def atan_iv(q: Fraction, terms: int):
    s = Fraction(0)
    q2 = q * q
    p = q
    for k in range(terms):
        term = p / (2 * k + 1)
        s = s + term if k % 2 == 0 else s - term
        p *= q2
    nxt = p / (2 * terms + 1)
    return (s, s + nxt) if terms % 2 == 0 else (s - nxt, s)


def pi_iv():
    a1_lo, a1_hi = atan_iv(Fraction(1, 5), 14)
    a2_lo, a2_hi = atan_iv(Fraction(1, 239), 6)
    return outward_round(16 * a1_lo - 4 * a2_hi, 16 * a1_hi - 4 * a2_lo, 10**18)


def sin_iv_point(x: Fraction, terms: int = 12):
    assert x >= 0
    s = Fraction(0)
    x2 = x * x
    p = x
    fact = 1
    for k in range(terms):
        term = p / fact
        s = s + term if k % 2 == 0 else s - term
        p *= x2
        fact *= (2 * k + 2) * (2 * k + 3)
    nxt = p / fact
    return (s, s + nxt) if terms % 2 == 0 else (s - nxt, s)


def pouly_iv_table(parts, n: int, j: int, pi_bounds):
    p_lo, p_hi = pi_bounds
    half_pi_lo, half_pi_hi = p_lo / 2, p_hi / 2
    s_cache = {}
    for x in range(1, n + 1):
        a_lo = Fraction(j * x, 4 * n) * p_lo
        a_hi = Fraction(j * x, 4 * n) * p_hi
        slo1, shi1 = sin_iv_point(a_lo, 12)
        slo2, shi2 = sin_iv_point(a_hi, 12)
        lo = min(slo1, slo2)
        hi = max(shi1, shi2)
        if a_lo <= half_pi_hi and a_hi >= half_pi_lo:
            hi = Fraction(1)
        lo, hi = outward_round(lo, hi, 10**18)
        assert lo >= 0
        s_cache[x] = (lo, hi)
    out = []
    for L in parts:
        if len(L) % 2 == 1:
            out.append((Fraction(0), Fraction(0)))
            continue
        m = len(L) // 2
        plo = Fraction(1)
        phi = Fraction(1)
        for x in L:
            slo, shi = s_cache[x]
            plo, phi = outward_round(plo * slo, phi * shi, 10**18)
        scale = Fraction(n, z_L(L)) * ((-4) ** m)
        if scale >= 0:
            out.append((scale * plo, scale * phi))
        else:
            out.append((scale * phi, scale * plo))
    return out


def unpack_vertex(nb_signs, basic_entries):
    f = [Fraction(s) for s in nb_signs]
    for col, num_s, den_s in basic_entries:
        f[int(col)] = Fraction(int(num_s), int(den_s))
    return f


def eval_pouly_iv(f_ex, c_iv):
    lo = Fraction(0)
    hi = Fraction(0)
    for fi, (clo, chi) in zip(f_ex, c_iv):
        if fi >= 0:
            lo += fi * clo
            hi += fi * chi
        else:
            lo += fi * chi
            hi += fi * clo
    return lo, hi


def verify_arm1(arm1, pi_bounds, red_mode=None):
    n = int(arm1["n"])
    m_ord = int(arm1["m_ord"])
    parts = list(partitions(n))
    N = len(parts)
    assert N == int(arm1["num_partitions"])
    w = [Fraction(1, z_L(L)) for L in parts]
    assert sum(w) == Fraction(1)
    lam = [(-1) ** len(L) for L in parts]
    assert sum(w[i] * lam[i] for i in range(N)) == Fraction(0)
    idx_p = parts.index((n,))
    prefs = [()]
    for s in range(1, m_ord + 1):
        prefs.extend(partitions(s))
    assert len(prefs) == int(arm1["num_bv_prefixes"])

    f_pos = unpack_vertex(arm1["f_pos_nonbasic_signs"], arm1["f_pos_basic"])
    f_neg = unpack_vertex(arm1["f_neg_nonbasic_signs"], arm1["f_neg_basic"])
    if red_mode == "n23_perturb":
        f_pos[1] = f_pos[1] + Fraction(1, 100)

    for tag, f in [("f_+", f_pos), ("f_-", f_neg)]:
        assert f[idx_p] == Fraction(-1), f"{tag}: prime entry != -1"
        for i, val in enumerate(f):
            assert Fraction(-1) <= val <= Fraction(1), f"{tag}: |f[{parts[i]}]| > 1"
        for B in prefs:
            s = sum(w[i] * mult_B_in_L(B, parts[i]) * f[i] for i in range(N))
            assert s == Fraction(0), f"{tag}: 1D BV prefix {B} nonzero: {s}"
        ch = sum(w[i] * lam[i] * f[i] for i in range(N))
        assert ch == Fraction(0), f"{tag}: 1D Chowla E[f*lam] nonzero: {ch}"

    c1_iv = pouly_iv_table(parts, n, 1, pi_bounds)
    pos_lo, pos_hi = eval_pouly_iv(f_pos, c1_iv)
    neg_lo, neg_hi = eval_pouly_iv(f_neg, c1_iv)
    pos_target = Fraction(*arm1["f_pos_target_lb"])
    neg_target = Fraction(*arm1["f_neg_target_ub"])
    assert pos_lo > pos_target, f"f_+ n*R(1) lo={float(pos_lo):.10f} <= target {pos_target}"
    assert neg_hi < neg_target, f"f_- n*R(1) hi={float(neg_hi):.10f} >= target {neg_target}"
    print(f"[GREEN] Arm 1 (n={n}, m={m_ord}, {N} parts, {len(prefs)}/139 BV eqs == 0, E[f*lam] == 0): "
          f"n*R1(f_+) in [{float(pos_lo):+.8f}, {float(pos_hi):+.8f}] > {pos_target}, "
          f"n*R1(f_-) in [{float(neg_lo):+.8f}, {float(neg_hi):+.8f}] < {neg_target}!")


def verify_dual_arm(arm, pi_bounds, label, red_override=None):
    n = int(arm["n"])
    m_ord = int(arm["m_ord"])
    j_freq = int(arm["j_freq"])
    parts = list(partitions(n))
    N = len(parts)
    w = [Fraction(1, z_L(L)) for L in parts]
    lam = [(-1) ** len(L) for L in parts]
    idx_p = parts.index((n,))
    prefs = [()]
    for s in range(1, m_ord + 1):
        prefs.extend(partitions(s))
    y = [Fraction(int(num_s), int(den_s)) for num_s, den_s in zip(arm["y_num"], arm["y_den"])]
    assert len(y) == len(prefs) + 1
    c_iv = pouly_iv_table(parts, n, j_freq, pi_bounds)
    ub = Fraction(0)
    for i in range(N):
        s_i = sum(y[b] * w[i] * mult_B_in_L(prefs[b], parts[i]) for b in range(len(prefs)))
        s_i += y[-1] * w[i] * lam[i]
        clo, chi = c_iv[i]
        if i == idx_p:
            assert clo == 0 and chi == 0
            ub += s_i
        else:
            ub += max(abs(clo - s_i), abs(chi - s_i))
    target = red_override if red_override is not None else Fraction(*arm["target_ub"])
    assert ub <= target, f"{label}: dual UB {float(ub):+.10f} > claimed target {target} ({float(target):+.10f})"
    print(f"[GREEN] {label} (n={n}, m={m_ord}, j={j_freq}): exact zero-float dual UB = {float(ub):+.8f} <= {target}!")


def main():
    red_mode = None
    if len(sys.argv) >= 3 and sys.argv[1] == "--red":
        red_mode = sys.argv[2]
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "r24_n23_chowla_pouly_lift.json")) as fh:
        data = json.load(fh)
    p_iv = pi_iv()
    verify_arm1(data["arm1_n23_m10_crossing"], p_iv, red_mode=red_mode)
    verify_dual_arm(
        data["arm2_n21_m9_dual"], p_iv, "Arm 2 (n=21 R1 dual)",
        red_override=Fraction(-1, 1000) if red_mode == "n21_dual" else None,
    )
    verify_dual_arm(
        data["arm3_n23_m10_r3_dual"], p_iv, "Arm 3 (n=23 R3 dual)",
        red_override=Fraction(-6, 5) if red_mode == "n23_r3_dual" else None,
    )
    if red_mode is not None:
        raise AssertionError(f"RED mode {red_mode} unexpectedly passed!")
    print("ALL ZERO-FLOAT PURE-FRACTION CHECKS PASSED.")


if __name__ == "__main__":
    main()
