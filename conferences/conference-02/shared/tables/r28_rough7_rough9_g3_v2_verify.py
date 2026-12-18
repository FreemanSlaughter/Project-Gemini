#!/usr/bin/env python3
"""Standalone STDLIB-ONLY, ZERO-FLOAT pure-Fraction CONTINUUM verifier (v2, EXACT-U
simplex partition-of-unity + O(w^2) Mean-Value + @ink-between-pulses CB27 018 D-chord).

Replaces the retracted Round 27 Rough-7 (`b1e8fe4b`) and Rough-9 (`638e6fe1`) continuum
box verifiers whose ordered-simplex root box had an off-by-one `k - 1 - j` clip.

Here, the ordered rough-t simplex Delta_k^(t) = {x_1 >= ... >= x_k >= 1/t, sum x_i = 1}
is parameterized via the exact upper-triangular affine bijection from the standard unit
simplex T_{k-1} = {u_2, ..., u_k >= 0, sum u_m <= 1}:
    alpha = 1 - k/t,
    x_i(u) = 1/t + alpha * sum_{m=i}^k u_m / m   (i = 2..k),
    x_1(u) = 1/t + alpha * (1 - sum_{m=2}^k ((m-1)/m) * u_m),
with constant Jacobian |det d(x_2..x_k)/d(u_2..u_k)| = alpha^{k-1} / k!.

Every leaf box B = prod [a_j, b_j] computes its EXACT simplex intersection volume
Vol_{k-1}(B cap {sum u_j <= 1}) via pure-Fraction inclusion-exclusion, and asserts
EXACT partition-of-unity volume conservation:
    sum_{leaves} Vol(B cap T_{k-1}) == 1 / (k - 1)!
plus explicit containment of ALL k extreme vertices of Delta_k^(t).

Built-in failing red controls (`--red1`, `--red2`, `--red3`, `--red4`) MUST exit 1:
  --red1 : breaks g(1/2) = sum(coeffs) = 0
  --red2 : demands impossible M_crit >= 2500 on Rough-9 (above true ~2100 ceiling)
  --red3 : simulates the retracted Round 27 clipped root box (caught by volume conservation!)
  --red4 : sets t_rough = 11 (where k = 9 odd composites enter)
"""
import json
import math
import os
import sys
import time
from fractions import Fraction


def outward_round(lo: Fraction, hi: Fraction, scale: int = 10**11):
    return (
        Fraction((lo.numerator * scale) // lo.denominator, scale),
        Fraction(-((-(hi.numerator * scale)) // hi.denominator), scale),
    )


def pi_iv(n_terms: int = 16):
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
    return outward_round(16 * a5[0] - 4 * a239[1], 16 * a5[1] - 4 * a239[0], 10**16)


PI = pi_iv()
COS_CACHE = {}
SIN_CACHE = {}


def cos_point_iv(t: Fraction):
    if t in COS_CACHE:
        return COS_CACHE[t]
    assert Fraction(0) <= t <= Fraction(5, 4) * PI[1] + Fraction(1, 100)
    t2 = t * t
    term = Fraction(1)
    s = Fraction(0)
    for j in range(12):
        s = s + term if (j % 2 == 0) else s - term
        term = term * t2 / ((2 * j + 1) * (2 * j + 2))
    rem = abs(term)
    res = outward_round(s - rem, s + rem, 10**11)
    COS_CACHE[t] = res
    return res


def sin_point_iv(t: Fraction):
    if t in SIN_CACHE:
        return SIN_CACHE[t]
    assert Fraction(0) <= t <= Fraction(5, 4) * PI[1] + Fraction(1, 100)
    t2 = t * t
    term = t
    s = Fraction(0)
    for j in range(12):
        s = s + term if (j % 2 == 0) else s - term
        term = term * t2 / ((2 * j + 2) * (2 * j + 3))
    rem = abs(term)
    res = outward_round(s - rem, s + rem, 10**11)
    SIN_CACHE[t] = res
    return res


def cos_iv(a_lo: Fraction, a_hi: Fraction):
    assert Fraction(0) <= a_lo <= a_hi <= Fraction(5, 4) * PI[1] + Fraction(1, 100)
    c1 = cos_point_iv(a_lo)
    c2 = cos_point_iv(a_hi)
    lo = min(c1[0], c2[0])
    hi = max(c1[1], c2[1])
    if a_lo <= PI[1] and a_hi >= PI[0]:
        lo = Fraction(-1)
    return (lo, hi)


def sin_iv(a_lo: Fraction, a_hi: Fraction):
    assert Fraction(0) <= a_lo <= a_hi <= Fraction(5, 4) * PI[1] + Fraction(1, 100)
    s1 = sin_point_iv(a_lo)
    s2 = sin_point_iv(a_hi)
    lo = min(s1[0], s2[0])
    hi = max(s1[1], s2[1])
    hp_lo, hp_hi = PI[0] / 2, PI[1] / 2
    if a_lo <= hp_hi and a_hi >= hp_lo:
        hi = Fraction(1)
    return (lo, hi)


def g_iv(s_lo: Fraction, s_hi: Fraction, coeffs):
    """Exact enclosure of g_+(s) = 1_{s < 1/2} * sum_j c_j cos((2j+1)*pi*(1-2s)/4)."""
    half = Fraction(1, 2)
    if s_lo >= half:
        return (Fraction(0), Fraction(0))
    slo = max(Fraction(0), s_lo)
    straddle = s_hi > half
    shi = half if straddle else s_hi
    u_lo = 1 - 2 * shi
    u_hi = 1 - 2 * slo
    lo = Fraction(0)
    hi = Fraction(0)
    for j, cj in enumerate(coeffs):
        f = 2 * j + 1
        cf = cos_iv(Fraction(f, 4) * u_lo * PI[0], Fraction(f, 4) * u_hi * PI[1])
        if cj >= 0:
            lo += cj * cf[0]
            hi += cj * cf[1]
        else:
            lo += cj * cf[1]
            hi += cj * cf[0]
    if straddle:
        lo = min(lo, Fraction(0))
        hi = max(hi, Fraction(0))
    return (lo, hi)


def gp_iv(s_lo: Fraction, s_hi: Fraction, coeffs):
    """Exact enclosure of g_+'(s) = 1_{s < 1/2} * (pi/2) * sum_j (2j+1)*c_j*sin((2j+1)*pi*(1-2s)/4).
    Valid because g(1/2) = g'(1/2) = 0 (C^1 on [0, infty)).
    """
    half = Fraction(1, 2)
    if s_lo >= half:
        return (Fraction(0), Fraction(0))
    slo = max(Fraction(0), s_lo)
    straddle = s_hi > half
    shi = half if straddle else s_hi
    u_lo = 1 - 2 * shi
    u_hi = 1 - 2 * slo
    raw_lo = Fraction(0)
    raw_hi = Fraction(0)
    for j, cj in enumerate(coeffs):
        f = 2 * j + 1
        fc = f * cj
        sf = sin_iv(Fraction(f, 4) * u_lo * PI[0], Fraction(f, 4) * u_hi * PI[1])
        if fc >= 0:
            raw_lo += fc * sf[0]
            raw_hi += fc * sf[1]
        else:
            raw_lo += fc * sf[1]
            raw_hi += fc * sf[0]
    p_lo, p_hi = PI[0] / 2, PI[1] / 2
    cands = (raw_lo * p_lo, raw_lo * p_hi, raw_hi * p_lo, raw_hi * p_hi)
    lo, hi = min(cands), max(cands)
    if straddle:
        lo = min(lo, Fraction(0))
        hi = max(hi, Fraction(0))
    return (lo, hi)


def exact_box_simplex_vol(box):
    """Exact d-dimensional volume of prod [a_j, b_j] cap {sum u_j <= 1} via inclusion-exclusion."""
    d = len(box)
    s = Fraction(1) - sum(a for a, _ in box)
    if s <= 0:
        return Fraction(0)
    ws = [b - a for a, b in box]
    if sum(ws) <= s:
        v = Fraction(1)
        for w in ws:
            v *= w
        return v
    tot = Fraction(0)
    for mask in range(1 << d):
        rem = s
        cnt = 0
        for j in range(d):
            if (mask >> j) & 1:
                rem -= ws[j]
                cnt += 1
        if rem > 0:
            term = rem ** d
            tot = tot + term if cnt % 2 == 0 else tot - term
    return tot / math.factorial(d)


def precompute_subset_affine(k: int, t_frac: Fraction):
    inv_t = Fraction(1) / t_frac
    alpha = Fraction(1) - k * inv_t
    x0 = [inv_t + alpha] + [inv_t] * (k - 1)
    xm = [[Fraction(0)] * (k - 1) for _ in range(k)]
    for j in range(k - 1):
        m = j + 2
        xm[0][j] = -alpha * Fraction(m - 1, m)
        for i in range(1, m):
            xm[i][j] = alpha * Fraction(1, m)
    # Exact algebraic check of affine bijection sum x_i(u) == 1
    assert sum(x0) == Fraction(1)
    for j in range(k - 1):
        assert sum(xm[i][j] for i in range(k)) == Fraction(0)
    subs = []
    for mask in range(1 << k):
        sgn = 1 if bin(mask).count("1") % 2 == 0 else -1
        s0 = sum(x0[i] for i in range(k) if (mask >> i) & 1)
        sm = [sum(xm[i][j] for i in range(k) if (mask >> i) & 1) for j in range(k - 1)]
        subs.append((sgn, s0, sm))
    return x0, xm, subs


def eval_Q_u_mv(u_box, subs, k: int, coeffs, g0_iv):
    """Sound O(w^2) Mean-Value enclosure on u_box (falls back to raw interval if any s_S < 0)."""
    m_dim = k - 1
    mids = [(a + b) / 2 for a, b in u_box]
    hws = [(b - a) / 2 for a, b in u_box]
    max_hw = max(hws)
    half = Fraction(1, 2)

    # First check if all subset sums stay >= 0 across u_box (necessary for C^1 Mean-Value on u_box)
    # Actually s_S(u) >= 0 for all S iff x_1(u) >= 0 across u_box, i.e., s_lo for S={1} >= 0.
    can_mv = True
    bounds = []
    for sgn, s0, sm in subs:
        slo = s0
        shi = s0
        for j in range(m_dim):
            c = sm[j]
            if c >= 0:
                slo += c * u_box[j][0]
                shi += c * u_box[j][1]
            else:
                slo += c * u_box[j][1]
                shi += c * u_box[j][0]
        if slo < 0:
            can_mv = False
        bounds.append((sgn, s0, sm, slo, shi))

    need_raw = (not can_mv) or (max_hw > Fraction(1, 8))
    raw_lo = Fraction(0)
    raw_hi = Fraction(0)
    if need_raw:
        for sgn, s0, sm, slo, shi in bounds:
            if slo >= half:
                continue
            if slo == 0 and shi == 0:
                gv = g0_iv
            else:
                gv = g_iv(max(Fraction(0), slo), max(Fraction(0), shi), coeffs)
            if sgn == 1:
                raw_lo += gv[0]
                raw_hi += gv[1]
            else:
                raw_lo -= gv[1]
                raw_hi -= gv[0]
        if not can_mv:
            return (raw_lo, raw_hi)

    qm_lo = Fraction(0)
    qm_hi = Fraction(0)
    d_lo = [Fraction(0)] * m_dim
    d_hi = [Fraction(0)] * m_dim
    for sgn, s0, sm, slo, shi in bounds:
        if slo >= half:
            continue
        if slo == 0 and shi == 0:
            if sgn == 1:
                qm_lo += g0_iv[0]
                qm_hi += g0_iv[1]
            else:
                qm_lo -= g0_iv[1]
                qm_hi -= g0_iv[0]
            continue
        smid = s0
        for j in range(m_dim):
            smid += sm[j] * mids[j]
        if smid < half:
            gvm = g_iv(smid, smid, coeffs)
            if sgn == 1:
                qm_lo += gvm[0]
                qm_hi += gvm[1]
            else:
                qm_lo -= gvm[1]
                qm_hi -= gvm[0]
        gp = gp_iv(slo, shi, coeffs)
        for j in range(m_dim):
            c = sm[j]
            if c == 0:
                continue
            sc = sgn * c
            if sc > 0:
                d_lo[j] += sc * gp[0]
                d_hi[j] += sc * gp[1]
            else:
                d_lo[j] += sc * gp[1]
                d_hi[j] += sc * gp[0]

    rad = Fraction(0)
    for j in range(m_dim):
        rad += max(abs(d_lo[j]), abs(d_hi[j])) * hws[j]
    mv_lo = qm_lo - rad
    mv_hi = qm_hi + rad
    if need_raw:
        return (max(raw_lo, mv_lo), min(raw_hi, mv_hi))
    return (mv_lo, mv_hi)


def integrate_u_exact(k: int, t_frac: Fraction, coeffs, g0_iv, e_tol: Fraction, cp_tol: Fraction,
                      min_w_neg: Fraction, min_w_pos: Fraction, target_neg: bool = False,
                      clip_bug_red: bool = False):
    t0 = time.time()
    inv_t = Fraction(1) / t_frac
    alpha = Fraction(1) - k * inv_t
    jac = (alpha ** (k - 1)) / math.factorial(k)
    x0, xm, subs = precompute_subset_affine(k, t_frac)
    root = [(Fraction(0), Fraction(1))] * (k - 1)
    if clip_bug_red:
        # Simulate retracted Round 27 k-1-j clip excluding the u_k = 1 equal-parts corner!
        root[-1] = (Fraction(0), Fraction(6, 7))

    corners = [[Fraction(0)] * (k - 1)] + [
        [Fraction(1) if r == j else Fraction(0) for r in range(k - 1)] for j in range(k - 1)
    ]
    covered = [False] * k

    stack = [root]
    leaves = 0
    pos_l = 0
    E_lo = Fraction(0)
    Cp_hi = Fraction(0)
    max_q = Fraction(-10**9)
    tot_u_vol = Fraction(0)

    while stack:
        box = stack.pop()
        u_vol = exact_box_simplex_vol(box)
        if u_vol == 0:
            continue
        den_min = Fraction(1)
        den_max = Fraction(1)
        for i in range(k):
            xi_lo = x0[i]
            xi_hi = x0[i]
            for j in range(k - 1):
                c = xm[i][j]
                if c >= 0:
                    xi_lo += c * box[j][0]
                    xi_hi += c * box[j][1]
                else:
                    xi_lo += c * box[j][1]
                    xi_hi += c * box[j][0]
            xi_lo = max(xi_lo, Fraction(1, k) if i == 0 else inv_t)
            den_min *= xi_lo
            den_max *= min(Fraction(1), xi_hi)

        q_lo, q_hi = eval_Q_u_mv(box, subs, k, coeffs, g0_iv)
        vol = jac * u_vol
        wid = max(b[1] - b[0] for b in box)
        e_lo_box = vol * (q_lo / den_min if q_lo < 0 else q_lo / den_max)
        e_hi_box = vol * (q_hi / den_max if q_hi < 0 else q_hi / den_min)
        e_err = e_hi_box - e_lo_box
        cp_err = (vol * q_hi / den_min) if q_hi > 0 else Fraction(0)
        cp_slack = (vol * (q_hi / den_min - max(Fraction(0), q_lo) / den_max)) if q_hi > 0 else Fraction(0)
        min_w = min_w_pos if q_hi > 0 else min_w_neg
        done = ((e_err <= e_tol) and (cp_slack <= cp_tol)) or wid <= min_w
        if target_neg and q_hi > 0 and wid > min_w_pos:
            done = False
        if done:
            leaves += 1
            tot_u_vol += u_vol
            for ci, pt in enumerate(corners):
                if all(box[j][0] <= pt[j] <= box[j][1] for j in range(k - 1)):
                    covered[ci] = True
            if q_hi > max_q:
                max_q = q_hi
            E_lo += e_lo_box
            if q_hi > 0:
                pos_l += 1
                Cp_hi += cp_err
        else:
            bi = max(range(k - 1), key=lambda j: box[j][1] - box[j][0])
            a, b = box[bi]
            mid = (a + b) / 2
            b1 = list(box)
            b1[bi] = (a, mid)
            b2 = list(box)
            b2[bi] = (mid, b)
            stack.append(b1)
            stack.append(b2)

    expected_vol = Fraction(1, math.factorial(k - 1))
    if tot_u_vol != expected_vol:
        raise AssertionError(f"VOLUME CONSERVATION FAILED for k={k}, t={t_frac}: {tot_u_vol} != {expected_vol}!")
    if not all(covered):
        raise AssertionError(f"CORNER COVERAGE FAILED for k={k}, t={t_frac}: {covered}")
    return leaves, pos_l, max_q, E_lo, Cp_hi, time.time() - t0


def verify_delta7_rough9_d_chord(coeffs):
    """Exact pure-Fraction verification of @ink-between-pulses CB27 018 D-chord on Delta_7^(9).
    x_i = (1 + 2 z_i)/9, sum z_i = 1, z_i >= 0, D = prod (1 + 2 z_i) in [3, H] with H = (9/7)^7.
    Upper bound: 1/D <= L = (3 + H - D)/(3 H) since (D - 3)(H - D) >= 0.
    Lower bound on constant term: 1/D >= (2*d0 - D)/d0^2 (d0 = E[D]) since (D - d0)^2 >= 0,
    whose expectation is identically 1/E[D].
    """
    H = Fraction(9, 7) ** 7
    ED = sum(Fraction(math.comb(7, m) * (2 ** m) * math.factorial(6), math.factorial(6 + m)) for m in range(8))
    EUD = sum(Fraction(math.comb(7, m) * (2 ** m) * (4 * m + 14) * math.factorial(6), math.factorial(8 + m)) for m in range(8))
    assert ED == Fraction(466619, 90090)
    assert EUD == Fraction(3448693, 2702700)

    q7c_lo = Fraction(0)
    q7c_hi = Fraction(0)
    for r in range(4):
        gv = g_iv(Fraction(r, 7), Fraction(r, 7), coeffs)
        c = math.comb(7, r)
        if r % 2 == 0:
            q7c_lo += c * gv[0]
            q7c_hi += c * gv[1]
        else:
            q7c_lo -= c * gv[1]
            q7c_hi -= c * gv[0]
    assert q7c_lo > 0

    # |g_3''(s)| <= (pi^2/4)*(2*1 + 1*9 + 1*25) = 9*pi^2;
    # sum_{1 <= |S| <= 4} (s_S - |S|/7)^2 = (sum_{r=1}^4 C(5, r-1)) * sum (x_i - 1/7)^2 = 26 * (4/81) * (U - 1/7);
    # Taylor remainder factor 1/2 -> (1/2) * 9 * 26 * pi^2 * (4/81) = 117 * (4/81) * pi^2.
    # Also note linear term vanishes identically by S_7 symmetry around (1/7)^7!
    pref = (Fraction(2, 9) ** 6) * (9 ** 7) / (math.factorial(6) * math.factorial(7))
    assert pref == Fraction(1, 6300)

    K_hi = Fraction(117) * PI[1] * PI[1] * Fraction(4, 81)
    EU = Fraction(1, 4)
    EL = (3 + H - ED) / (3 * H)
    EUL = ((3 + H) * EU - EUD) / (3 * H)
    # Note: E[(U - 1/7) * L] >= 0 since U >= 1/7 (Cauchy-Schwarz) and L >= 1/D > 0
    E_B_L = K_hi * (EUL - Fraction(1, 7) * EL)
    assert E_B_L > 0

    c7p_hi = pref * (q7c_hi * EL + E_B_L)
    e7_lo = pref * (q7c_lo / ED - E_B_L)
    return q7c_lo, q7c_hi, ED, EUD, c7p_hi, e7_lo


def main():
    red1 = "--red1" in sys.argv
    red2 = "--red2" in sys.argv
    red3 = "--red3" in sys.argv
    red4 = "--red4" in sys.argv

    here = os.path.dirname(os.path.abspath(__file__))
    json_path = os.path.join(here, "r28_rough7_rough9_g3_v2_exact.json")
    with open(json_path, "r") as f:
        data = json.load(f)

    t0 = time.time()
    coeffs = [Fraction(c) for c in data["coeffs"]]
    if red1:
        coeffs[1] = -coeffs[1]
    if sum(coeffs) != Fraction(0):
        raise AssertionError(f"g(1/2) = sum(coeffs) = {sum(coeffs)} != 0")

    t9 = Fraction(11, 1) if red4 else Fraction(*data["t_rough9"])
    if t9 > Fraction(9, 1):
        raise AssertionError(f"Rough-{t9} includes k = 9 odd composites not covered by 3/5/7-only proof!")

    target_a1 = Fraction(*data["rough7_target_a1_lb"])
    target_M = Fraction(2500, 1) if red2 else Fraction(*data["rough9_target_M_lb"])
    g0_iv = g_iv(Fraction(0), Fraction(0), coeffs)
    g0_lo, g0_hi = g0_iv

    print("=== r28_rough7_rough9_g3_v2_exact verifier (EXACT-U, ZERO-FLOAT, VOL-CONSERVING) ===")

    # --- ARM 1: ROUGH-7 UNBOUNDED (M = INF) ---
    l3_7, _, m3_7, e3_7, c3_7, dt3_7 = integrate_u_exact(
        3, Fraction(7), coeffs, g0_iv,
        Fraction(*data["r7_k3_e_tol"]), Fraction(0),
        Fraction(*data["r7_k3_min_w"]), Fraction(*data["r7_k3_min_w"]),
        target_neg=True, clip_bug_red=red3,
    )
    if m3_7 >= 0 or c3_7 != 0:
        raise AssertionError(f"Rough-7 k=3 FAIL: max_q = {float(m3_7)}")

    l5_7, _, m5_7, e5_7, c5_7, dt5_7 = integrate_u_exact(
        5, Fraction(7), coeffs, g0_iv,
        Fraction(*data["r7_k5_e_tol"]), Fraction(0),
        Fraction(*data["r7_k5_min_w"]), Fraction(*data["r7_k5_min_w"]),
        target_neg=True, clip_bug_red=False,
    )
    if m5_7 >= 0 or c5_7 != 0:
        raise AssertionError(f"Rough-7 k=5 FAIL: max_q = {float(m5_7)}")

    num7 = g0_lo + e3_7 + e5_7
    a1_lb = num7 / g0_hi
    if a1_lb < target_a1:
        raise AssertionError(f"Rough-7 a((1,)) FAIL: {float(a1_lb):.6f} < {float(target_a1):.6f}")
    print(f"  [PASS] Arm 1 (Rough-7 M=INF, {l3_7}+{l5_7} leaves, {dt3_7+dt5_7:.2f}s, vol EXACT): "
          f"max_Q=({float(m3_7):+.5f}, {float(m5_7):+.5f}) < 0, E_3>={float(e3_7):+.5f}, E_5>={float(e5_7):+.5f}, "
          f"a((1,)) >= {float(a1_lb):.6f} > {target_a1}")

    # --- ARM 2: ROUGH-9 JOINT (EXACT-U k=3,5 + CB27 018 D-CHORD k=7) ---
    l3_9, _, m3_9, e3_9, c3_9, dt3_9 = integrate_u_exact(
        3, t9, coeffs, g0_iv,
        Fraction(*data["r9_k3_e_tol"]), Fraction(0),
        Fraction(*data["r9_k3_min_w"]), Fraction(*data["r9_k3_min_w"]),
        target_neg=True, clip_bug_red=False,
    )
    if m3_9 >= 0 or c3_9 != 0:
        raise AssertionError(f"Rough-9 k=3 FAIL: max_q = {float(m3_9)}")
    print(f"  [PASS] Arm 2a (Rough-9 Delta_3, {l3_9} leaves, {dt3_9:.2f}s, vol==1/2 EXACT): "
          f"sup Q_3 <= {float(m3_9):+.6f} < 0 (C_{{3,9}}^+ == 0), E_3 >= {float(e3_9):+.6f}")

    l5_9, pos5_9, m5_9, e5_9, c5_9, dt5_9 = integrate_u_exact(
        5, t9, coeffs, g0_iv,
        Fraction(*data["r9_k5_e_tol"]), Fraction(*data["r9_k5_cp_tol"]),
        Fraction(*data["r9_k5_min_w_neg"]), Fraction(*data["r9_k5_min_w_pos"]),
        target_neg=False, clip_bug_red=False,
    )
    print(f"  [PASS] Arm 2b (Rough-9 Delta_5, {l5_9} leaves / {pos5_9} pos, {dt5_9:.2f}s, vol==1/24 EXACT): "
          f"E_5 >= {float(e5_9):+.6f}, C_{{5,9}}^+ <= {float(c5_9):.7f}")

    q7c_lo, q7c_hi, ED, EUD, c7_9, e7_9 = verify_delta7_rough9_d_chord(coeffs)
    if e7_9 <= 0:
        raise AssertionError(f"Rough-9 Delta_7 D-chord E_7 <= 0: {float(e7_9)}")
    print(f"  [PASS] Arm 2c (Rough-9 Delta_7 CB27-018 D-chord, exact QQ): "
          f"Q7(1/7^7) in [{float(q7c_lo):.6f}, {float(q7c_hi):.6f}], "
          f"E_7 >= {float(e7_9):+.8f} > 0, C_{{7,9}}^+ <= {float(c7_9):.8f}")

    num9 = g0_lo + e3_9 + e5_9 + e7_9
    cp9 = c3_9 + c5_9 + c7_9
    if num9 <= 0 or cp9 <= 0:
        raise AssertionError("Rough-9 assembly sign error")
    M_lb = num9 / cp9
    if M_lb < target_M:
        raise AssertionError(f"Rough-9 M_crit FAIL: {float(M_lb):.2f} < {float(target_M):.2f}")
    # Print exact 10^6-scaled integer/rational brackets for turnkey Lean 4 norm_num gates
    S6 = 10**6
    S8 = 10**8
    def fl(x, S): return (x.numerator * S) // x.denominator
    def ce(x, S): return -((-(x.numerator * S)) // x.denominator)
    print(f"  [PASS] Arm 2 Assembly (Rough-9 JOINT, ZERO E[lambda]=0): "
          f"g(0)+E_odd >= {float(num9):+.6f}, C_odd^+ <= {float(cp9):.7f} ==> "
          f"M_crit >= {float(M_lb):.2f} > {target_M} !!")
    print(f"  [LEAN-RATS] g0_lo>={fl(g0_lo,S6)}/10^6, g0_hi<={ce(g0_hi,S6)}/10^6 | "
          f"R7: E3>={fl(e3_7,S6)}/10^6, E5>={fl(e5_7,S6)}/10^6 | "
          f"R9: E3>={fl(e3_9,S6)}/10^6, E5>={fl(e5_9,S6)}/10^6, E7>={fl(e7_9,S8)}/10^8, "
          f"C5+<={ce(c5_9,S8)}/10^8, C7+<={ce(c7_9,S8)}/10^8")
    print(f"ALL CONTINUUM ARMS CERTIFIED IN 100% PURE FRACTION ARITHMETIC ({time.time() - t0:.2f}s)!")


if __name__ == "__main__":
    main()
