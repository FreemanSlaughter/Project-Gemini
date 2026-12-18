#!/usr/bin/env python3
"""Standalone STDLIB-ONLY, ZERO-FLOAT pure-Fraction verifier for Round 28 Track (1B):
Exact n = 37, 39 (< V_41) Odd-Pouly 3-Mode -> 4-Mode Spectral Recoil Crossing Suite
(`r28_pouly_n37_n39_crossing_exact.json`).

Verifies every certified dual arm in 100% outward-rounded rational arithmetic (zero floats):
  - box_kmode : finite-cap M dual proving max n*R(target_mode) < target_ub under
                BV(m) + [optional Chowla] + R(j) = 0 for j in modes_eq, 0 <= a(L) <= M.
  - unb_kmode : UNBOUNDED (M = inf, a(L) >= 0) dual proving max n*R(target_mode) < target_ub
                with ALL p(n) - 1 composite reduced costs strictly >= 0.

Built-in failing red controls (`--red1`, `--red2`, `--red3`) MUST exit 1:
  --red1 : flips sign of R(1) dual multiplier on first arm
  --red2 : demands impossible upper bound (-100) on first arm
  --red3 : deletes the BV(m) dual vector (zeros out y_bv[1:]) on first arm
"""
import json
import math
import os
import sys
import time
from fractions import Fraction


def partitions(n, max_part=None):
    if max_part is None:
        max_part = n
    if n == 0:
        yield ()
        return
    for first in range(min(n, max_part), 0, -1):
        for rest in partitions(n - first, first):
            yield (first,) + rest


def z_L(L):
    c = {}
    p = 1
    for x in L:
        p *= x
        c[x] = c.get(x, 0) + 1
    for v in c.values():
        p *= math.factorial(v)
    return p


def outward_round(lo: Fraction, hi: Fraction, scale: int = 10**18):
    return (
        Fraction((lo.numerator * scale) // lo.denominator, scale),
        Fraction(-((-(hi.numerator * scale)) // hi.denominator), scale),
    )


def pi_iv(n_terms: int = 24):
    def atan_iv(m: int, nt: int):
        m2 = m * m
        p = Fraction(1, m)
        s = Fraction(0)
        for j in range(nt):
            t = p / (2 * j + 1)
            s = s + t if (j % 2 == 0) else s - t
            p /= m2
        rem = p / (2 * nt + 1)
        return s - rem, s + rem
    a5 = atan_iv(5, n_terms)
    a239 = atan_iv(239, n_terms // 2)
    return outward_round(16 * a5[0] - 4 * a239[1], 16 * a5[1] - 4 * a239[0], 10**22)


def sin_iv_point(t_lo: Fraction, t_hi: Fraction, n_terms: int = 18):
    """Exact enclosure of sin(t) for 0 <= t_lo <= t_hi (handles arbitrary positive t via Taylor)."""
    def sin_t(t: Fraction):
        t2 = t * t
        term = t
        s = Fraction(0)
        for j in range(n_terms):
            s = s + term if (j % 2 == 0) else s - term
            term = term * t2 / ((2 * j + 2) * (2 * j + 3))
        rem = abs(term)
        return outward_round(s - rem, s + rem, 10**18)
    s1 = sin_t(t_lo)
    s2 = sin_t(t_hi)
    # Since t_hi - t_lo <= 10^-20 * 7 * n / (4*n) < 10^-19, |sin'(t)| <= 1 gives Lipschitz safety!
    dt = t_hi - t_lo
    return (min(s1[0], s2[0]) - dt, max(s1[1], s2[1]) + dt)


def iv_mul(a, b, scale: int = 10**18):
    c = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return outward_round(min(c), max(c), scale)


def pouly_iv_table(parts, n: int, j: int, pi_b):
    """Exact pure-Fraction interval enclosure of n * w(L) * (-4)^{|L|/2} * prod sin(j*pi*x/(4n))
    for every even-length partition L in parts (and (0,0) for odd-length partitions)."""
    sin_tab = [None] * (n + 1)
    for x in range(1, n + 1):
        ang_lo = Fraction(j * x, 4 * n) * pi_b[0]
        ang_hi = Fraction(j * x, 4 * n) * pi_b[1]
        sin_tab[x] = sin_iv_point(ang_lo, ang_hi)
    out = [(Fraction(0), Fraction(0))] * len(parts)
    for i in range(1, len(parts)):
        L = parts[i]
        if len(L) % 2 == 1:
            continue
        prod_iv = (Fraction(1), Fraction(1))
        for x in L:
            prod_iv = iv_mul(prod_iv, sin_tab[x])
        fac = Fraction(n * ((-4) ** (len(L) // 2)), z_L(L))
        if fac >= 0:
            out[i] = (fac * prod_iv[0], fac * prod_iv[1])
        else:
            out[i] = (fac * prod_iv[1], fac * prod_iv[0])
    return out


def verify_box_kmode(name: str, rec: dict, pi_b, red1=False, red2=False, red3=False):
    t0 = time.time()
    n = rec["n"]
    m = rec["m"]
    modes_eq = rec["modes_eq"]
    target_mode = rec["target_mode"]
    M = Fraction(*rec["M"])
    use_ch = rec["use_chowla"]
    target_ub = Fraction(-100, 1) if red2 else Fraction(*rec["target_ub"])

    parts = list(partitions(n))
    p_idx = {L: i for i, L in enumerate(parts)}
    lam = [1 if len(L) % 2 == 0 else -1 for L in parts]
    prefs = [()]
    for s in range(1, m + 1):
        prefs.extend(partitions(s))
    nbv = len(prefs)

    y_bv = [Fraction(*q) for q in rec["y_bv_scaled"]]
    if red3:
        for r in range(1, nbv):
            y_bv[r] = Fraction(0)
    y_ch = Fraction(*rec["y_ch_scaled"]) if use_ch else Fraction(0)
    y_modes = {j: Fraction(*rec["y_modes"][str(j)]) for j in modes_eq}
    if red1:
        y_modes[modes_eq[0]] = -y_modes[modes_eq[0]]

    at_y = [Fraction(0)] * len(parts)
    for i in range(1, len(parts)):
        wi = Fraction(1, z_L(parts[i]))
        at_y[i] = wi * y_bv[0] + (n * wi * lam[i]) * y_ch
    rem_cache = {rem: [(R, Fraction(1, z_L(R))) for R in partitions(rem)] for rem in range(n - m, n)}
    for r in range(1, nbv):
        yr = y_bv[r]
        if yr == 0:
            continue
        B = prefs[r]
        rem = n - sum(B)
        for R, wR in rem_cache[rem]:
            idx = p_idx[tuple(sorted(B + R, reverse=True))]
            if idx > 0:
                at_y[idx] += yr * wR

    all_modes = tuple(list(modes_eq) + [target_mode])
    iv_tabs = {j: pouly_iv_table(parts, n, j, pi_b) for j in all_modes}

    ub_qq = y_bv[0] * Fraction(1, n) - y_ch
    Mm1 = M - Fraction(1)
    for i in range(1, len(parts)):
        m_lo = Fraction(0)
        m_hi = Fraction(0)
        for j in modes_eq:
            yj = y_modes[j]
            iv = iv_tabs[j][i]
            if yj >= 0:
                m_lo += yj * iv[0]
                m_hi += yj * iv[1]
            else:
                m_lo += yj * iv[1]
                m_hi += yj * iv[0]
        rc_lo = iv_tabs[target_mode][i][0] - (at_y[i] + m_hi)
        rc_hi = iv_tabs[target_mode][i][1] - (at_y[i] + m_lo)
        v1 = Mm1 * rc_hi if rc_hi > 0 else Fraction(0)
        v2 = -rc_lo if rc_lo < 0 else Fraction(0)
        ub_qq += v1 if v1 >= v2 else v2

    if not (ub_qq < target_ub):
        raise AssertionError(f"{name} FAIL: ub_qq={float(ub_qq):+.8f} not < {target_ub}")
    tag = "+Ch" if use_ch else "NOCh"
    print(f"  [PASS] {name} (n={n}, m={m}, {len(modes_eq)+1}-mode R({target_mode}), {tag}, M={M}, "
          f"{len(parts)-1} cols, {time.time()-t0:.2f}s): {n}*R({target_mode}) <= {float(ub_qq):+.8f} < {target_ub}")


def verify_unb_kmode_scaled(name: str, rec: dict, pi_b, red1=False, red2=False, red3=False):
    t0 = time.time()
    n = rec["n"]
    m = rec["m"]
    modes_eq = rec["modes_eq"]
    target_mode = rec["target_mode"]
    use_ch = rec["use_chowla"]
    target_ub = Fraction(-100, 1) if red2 else Fraction(*rec["target_ub"])

    parts = list(partitions(n))
    p_idx = {L: i for i, L in enumerate(parts)}
    z_parts = [z_L(L) for L in parts]
    lam = [1 if len(L) % 2 == 0 else -1 for L in parts]
    prefs = [()]
    for s in range(1, m + 1):
        prefs.extend(partitions(s))
    nbv = len(prefs)

    y_bv = [Fraction(*q) for q in rec["y_bv_scaled"]]
    if red3:
        for r in range(1, nbv):
            y_bv[r] = Fraction(0)
    y_ch = Fraction(*rec["y_ch_scaled"]) if use_ch else Fraction(0)
    y_modes = {j: Fraction(*rec["y_modes"][str(j)]) for j in modes_eq}
    if red1:
        y_modes[modes_eq[0]] = -y_modes[modes_eq[0]]

    at_y = [Fraction(0)] * len(parts)
    for i in range(1, len(parts)):
        wi = Fraction(1, z_parts[i])
        at_y[i] = wi * y_bv[0] + (n * wi * lam[i]) * y_ch
    rem_cache = {rem: [(R, Fraction(1, z_L(R))) for R in partitions(rem)] for rem in range(n - m, n)}
    for r in range(1, nbv):
        yr = y_bv[r]
        if yr == 0:
            continue
        B = prefs[r]
        rem = n - sum(B)
        for R, wR in rem_cache[rem]:
            idx = p_idx[tuple(sorted(B + R, reverse=True))]
            if idx > 0:
                at_y[idx] += yr * wR

    all_modes = tuple(list(modes_eq) + [target_mode])
    iv_tabs = {j: pouly_iv_table(parts, n, j, pi_b) for j in all_modes}

    ub_qq = y_bv[0] * Fraction(1, n) - y_ch
    for i in range(1, len(parts)):
        m_lo = Fraction(0)
        m_hi = Fraction(0)
        for j in modes_eq:
            yj = y_modes[j]
            iv = iv_tabs[j][i]
            if yj >= 0:
                m_lo += yj * iv[0]
                m_hi += yj * iv[1]
            else:
                m_lo += yj * iv[1]
                m_hi += yj * iv[0]
        if at_y[i] + m_lo < iv_tabs[target_mode][i][1]:
            raise AssertionError(f"{name} UNBOUNDED DUAL VIOLATED at partition {parts[i]}")
        ub_qq += (at_y[i] + m_hi) - iv_tabs[target_mode][i][0]

    if not (ub_qq < target_ub):
        raise AssertionError(f"{name} FAIL: ub_qq={float(ub_qq):+.8f} not < {target_ub}")
    tag = "+Ch" if use_ch else "NOCh"
    print(f"  [PASS] {name} (n={n}, m={m}, {len(modes_eq)+1}-mode R({target_mode}), {tag}, UNBOUNDED M=inf, "
          f"{len(parts)-1}/{len(parts)-1} duals>=0, {time.time()-t0:.2f}s): "
          f"{n}*R({target_mode}) <= {float(ub_qq):+.8f} < {target_ub}")


def main():
    red1 = "--red1" in sys.argv
    red2 = "--red2" in sys.argv
    red3 = "--red3" in sys.argv
    here = os.path.dirname(os.path.abspath(__file__))
    json_path = os.path.join(here, "r28_pouly_n37_n39_crossing_exact.json")
    with open(json_path, "r") as f:
        data = json.load(f)

    t0 = time.time()
    pi_b = pi_iv(24)
    print("=== r28_pouly_n37_n39_crossing_exact verifier (STDLIB-ONLY, ZERO-FLOAT QQ) ===")
    for idx, (name, rec) in enumerate(data.items()):
        r1 = red1 if idx == 0 else False
        r2 = red2 if idx == 0 else False
        r3 = red3 if idx == 0 else False
        if rec["kind"] == "box_kmode":
            verify_box_kmode(name, rec, pi_b, r1, r2, r3)
        elif rec["kind"] == "unb_kmode_scaled":
            verify_unb_kmode_scaled(name, rec, pi_b, r1, r2, r3)
        else:
            raise ValueError(f"Unknown arm kind: {rec['kind']}")
    print(f"ALL {len(data)} ARMS CERTIFIED IN 100% ZERO-FLOAT PURE FRACTION ARITHMETIC ({time.time()-t0:.2f}s)!")


if __name__ == "__main__":
    main()
