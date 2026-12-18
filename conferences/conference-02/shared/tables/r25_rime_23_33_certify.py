"""Exact integer-interval certificate for F_max / F_min < 33/10 = 3.3 on all composites in (X, 2X].

Zero floating-point arithmetic is used in any bound or decision.
Every real number is enclosed in an integer interval (lo, hi) meaning lo/B <= x <= hi/B
with B = 10**20, using Python arbitrary-precision floor division and isqrt.

Usage:
  python3 r12_certify_330.py          # full certification for ratio < 33/10 (gap <= 23/33)
  python3 r12_certify_330.py --red    # negative controls (must all fail)
"""

from fractions import Fraction
from math import isqrt
import sys
import time

B = 10**20


def iv_const(f):
    if isinstance(f, int):
        return (f * B, f * B)
    num = f.numerator * B
    den = f.denominator
    return (num // den, -((-num) // den))


def iv_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def iv_sub(a, b):
    return (a[0] - b[1], a[1] - b[0])


def iv_neg(a):
    return (-a[1], -a[0])


def iv_scale(a, k_num, k_den=1):
    if k_num >= 0:
        return ((a[0] * k_num) // k_den, -((-a[1] * k_num) // k_den))
    return ((a[1] * k_num) // k_den, -((-a[0] * k_num) // k_den))


def iv_mul(a, b):
    p1 = a[0] * b[0]
    p2 = a[0] * b[1]
    p3 = a[1] * b[0]
    p4 = a[1] * b[1]
    return (min(p1, p2, p3, p4) // B, -((-max(p1, p2, p3, p4)) // B))


def iv_sq(a):
    if a[0] >= 0:
        return ((a[0] * a[0]) // B, -((-a[1] * a[1]) // B))
    if a[1] <= 0:
        return ((a[1] * a[1]) // B, -((-a[0] * a[0]) // B))
    m = -a[0] if -a[0] > a[1] else a[1]
    return (0, -((-m * m) // B))


def iv_div(a, b):
    assert b[0] > 0
    lo = (a[0] * B) // (b[1] if a[0] >= 0 else b[0])
    hi = -((-(a[1] * B)) // (b[0] if a[1] >= 0 else b[1]))
    return (lo, hi)


def iv_sqrt_up(hi_int):
    if hi_int <= 0:
        return 0
    v = hi_int * B
    s = isqrt(v)
    return s if s * s == v else s + 1


def iv_sqrt_lo(lo_int):
    if lo_int <= 0:
        return 0
    return isqrt(lo_int * B)


def _exp_neg_exact_small(x_int, m_pairs=24):
    """Exact enclosure of exp(-x_int/B) at internal scale S = B*10**12, for 0 <= x_int <= 6*B."""
    S = B * 10**12
    tl = S
    th = S
    slo = S
    shi = S
    for k in range(1, 2 * m_pairs + 2):
        den = B * k
        tl = (tl * x_int) // den
        th = -((-(th * x_int)) // den)
        if k & 1:
            slo -= th
            if k <= 2 * m_pairs:
                shi -= tl
        else:
            slo += tl
            shi += th
    return (max(0, slo // 10**12), -((-shi) // 10**12))


EXP_STEP = B // 256
assert EXP_STEP * 256 == B
_EXP_ONE = _exp_neg_exact_small(EXP_STEP, m_pairs=12)
EXP_TAB = [(B, B)]
for _k in range(1, 1601):
    EXP_TAB.append(iv_mul(EXP_TAB[-1], _EXP_ONE))


def exp_neg_pt(x_int):
    """Exact enclosure of exp(-x_int/B) for 0 <= x_int <= 6.25*B."""
    if x_int == 0:
        return (B, B)
    assert 0 <= x_int <= 1600 * EXP_STEP
    k = x_int // EXP_STEP
    rem = x_int - k * EXP_STEP
    base = EXP_TAB[k]
    if rem == 0:
        return base
    S = B * 10**6
    tl = S
    th = S
    slo = S
    shi = S
    for j in range(1, 12):
        den = B * j
        tl = (tl * rem) // den
        th = -((-(th * rem)) // den)
        if j & 1:
            slo -= th
            if j <= 10:
                shi -= tl
        else:
            slo += tl
            shi += th
    r_iv = (slo // 10**6, -((-shi) // 10**6))
    return iv_mul(base, r_iv)


def exp_neg(x_iv):
    assert x_iv[0] >= 0
    return (exp_neg_pt(x_iv[1])[0], exp_neg_pt(x_iv[0])[1])


def exp_pos(x_iv):
    return iv_div((B, B), exp_neg(x_iv))


def sinh2_iv(x_iv):
    ep = exp_pos(x_iv)
    en = exp_neg(x_iv)
    return (ep[0] - en[1], ep[1] - en[0])


def q_polys_iv_raw(v_iv, d):
    qs = [(B, B)]
    vl, vh = v_iv
    for m in range(d):
        sl = 0
        sh = 0
        for k in range(m + 1):
            w = k + 1
            ql, qh = qs[m - k]
            sl += ql * w
            sh += qh * w
        p1 = vl * sl
        p2 = vl * sh
        p3 = vh * sl
        p4 = vh * sh
        ml = min(p1, p2, p3, p4)
        mh = max(p1, p2, p3, p4)
        den = B * (m + 1)
        qs.append(((-2 * mh) // den, -((2 * ml) // den)))
    return qs


def q_polys_iv_tight(v_iv, d):
    """Centered-form enclosure using q_m'(v) = -2 sum_{j=0}^{m-1} q_j(v)."""
    if v_iv[0] == v_iv[1]:
        return q_polys_iv_raw(v_iv, d)
    mid = (v_iv[0] + v_iv[1]) // 2
    rad = v_iv[1] - mid
    qm = q_polys_iv_raw((mid, mid), d)
    qraw = q_polys_iv_raw(v_iv, max(0, d - 1))
    out = [(B, B)]
    pl = 0
    ph = 0
    for m in range(1, d + 1):
        pl += qraw[m - 1][0]
        ph += qraw[m - 1][1]
        dmax = 2 * max(-pl, ph)
        err = -((-(dmax * rad)) // B)
        out.append((qm[m][0] - err, qm[m][1] + err))
    return out


def q_polys_frac(v_frac, d):
    qs = [Fraction(1)]
    for m in range(d):
        s = sum(qs[m - k] * (k + 1) for k in range(m + 1))
        qs.append(Fraction(-2, m + 1) * v_frac * s)
    return qs


def make_grid(lo_f, hi_f, n_steps, extra_pts=()):
    pts = {lo_f, hi_f}
    for i in range(1, n_steps):
        pts.add(lo_f + (hi_f - lo_f) * i / n_steps)
    for p in extra_pts:
        if lo_f < p < hi_f:
            pts.add(p)
    return sorted(pts)


def run_cert(ratio_target=Fraction(33, 10), hi_target=Fraction(3306, 1000),
             c_fracs=None, C_frac=Fraction(96, 100),
             b1_frac=Fraction(17912, 10000), b2_frac=Fraction(3251, 10000),
             x0_frac=Fraction(21, 50), verbose=True, diag_only=False):
    t0 = time.time()
    t = 5
    theta = Fraction(52999, 100000)
    half = theta / 2
    a_f = t * theta
    if c_fracs is None:
        c_fracs = [Fraction(12854, 10000), Fraction(2745, 10000),
                   Fraction(483, 10000), Fraction(-102, 10000)]
    c_iv = [iv_const(x) for x in c_fracs]
    b1_iv = iv_const(b1_frac)
    b2_iv = iv_const(b2_frac)
    assert b1_frac > 0 and b2_frac >= 0 and Fraction(1, 50) < x0_frac < Fraction(1, 2)
    C_iv = iv_const(C_frac)
    M_iv = iv_const(hi_target)
    th_iv = iv_const(theta)

    def phi_frac(x_f):
        return b1_frac * x_f + (b2_frac * (x_f - x0_frac) if x_f > x0_frac else Fraction(0))

    b_top_f = phi_frac(Fraction(1, 2)) * 2
    b_top_iv = iv_const(b_top_f)

    def slope_hi_frac(u_f):
        if u_f <= x0_frac:
            return b1_frac
        return phi_frac(u_f) / u_f

    for _xf in (a_f, 2 * a_f, Fraction(5)):
        _xi = iv_const(_xf)[0]
        _e1 = exp_neg_pt(_xi)
        _e2 = _exp_neg_exact_small(_xi, m_pairs=28)
        assert _e1[0] <= _e2[1] and _e2[0] <= _e1[1], "exp table mismatch"
    assert q_polys_frac(Fraction(1), 3) == [Fraction(1), Fraction(-2), Fraction(0), Fraction(2, 3)]

    # --- STEP 0: Base constants ---
    a_iv = iv_const(a_f)
    ea = exp_neg(a_iv)
    e2a = exp_neg(iv_scale(a_iv, 2))
    et = exp_pos((t * B, t * B))
    qa_f = q_polys_frac(a_f, 12)
    vt_f = [sum(qa_f[i - j] * c_fracs[i] for i in range(j, 4)) for j in range(4)]
    v_iv = [iv_mul(ea, iv_const(vt_f[j])) for j in range(4)]
    g_iv = []
    for k in range(10):
        ck = c_iv[k] if k <= 3 else (0, 0)
        s = sum(qa_f[k - l] * vt_f[l] for l in range(min(k + 1, 4)))
        g_iv.append(iv_sub(ck, iv_mul(e2a, iv_const(s))))
    g0, g1, g2 = g_iv[0], g_iv[1], g_iv[2]
    gn2 = (0, 0)
    for k in range(4):
        gn2 = iv_add(gn2, iv_mul(c_iv[k], g_iv[k]))
    R2_hi = iv_sqrt_up(iv_sub(gn2, iv_add(iv_sq(g0), iv_sq(g1)))[1])
    R3_hi = iv_sqrt_up(iv_sub(gn2, iv_add(iv_add(iv_sq(g0), iv_sq(g1)), iv_sq(g2)))[1])
    assert g1[0] > 0 and g2[0] > 0 and g0[0] - g1[1] > B, "Base sign/gap failed"

    Qa_f = sum(c_fracs[k] * qa_f[k] for k in range(4))
    Qa_iv = iv_const(Qa_f)
    assert Qa_f > 0, "Q(a) <= 0"

    def Qp_frac(v_f):
        return (-2 * c_fracs[1] + (4 * v_f - 2) * c_fracs[2]
                + (-4 * v_f * v_f + 8 * v_f - 2) * c_fracs[3])

    if c_fracs[3] < 0:
        assert Qp_frac(Fraction(0)) < 0 and Qp_frac(a_f) < 0, "Q'(v) convexity check failed"
    elif c_fracs[3] > 0:
        v_star = Fraction(1) + c_fracs[2] / (2 * c_fracs[3])
        assert Qp_frac(v_star) < 0, "Q'(v) concavity check failed"
    else:
        assert Qp_frac(Fraction(0)) < 0 and Qp_frac(a_f) < 0, "Q'(v) linear check failed"

    # Weighted Cauchy P = 1 - (9/10) z + (2/5) z^2
    P_f = [Fraction(1), Fraction(-9, 10), Fraction(2, 5)]
    nP_sq_f = Fraction(140, 69)
    assert (1 + P_f[2]) / ((1 - P_f[2]) * ((1 + P_f[2])**2 - P_f[1]**2)) == nP_sq_f
    assert abs(P_f[2]) < 1 and abs(P_f[1]) < 1 + P_f[2]

    def conv_f(p, q):
        r = [Fraction(0)] * (len(p) + len(q) - 1)
        for i, x in enumerate(p):
            for j, y in enumerate(q):
                r[i + j] += x * y
        return r

    Pc_f = conv_f(P_f, c_fracs)
    Pvt_f = conv_f(P_f, vt_f)
    norm_Pc_sq = sum(x * x for x in Pc_f)
    norm_Pvt_sq = sum(x * x for x in Pvt_f)
    cross_f = sum(Pc_f[i] * sum(qa_f[i - j] * Pvt_f[j] for j in range(min(i + 1, len(Pvt_f)))) for i in range(len(Pc_f)))
    Pg_sq = iv_add(iv_const(norm_Pc_sq), iv_mul(e2a, iv_const(norm_Pvt_sq - 2 * cross_f)))
    Pg_iv = []
    for i in range(10):
        pci = Pc_f[i] if i < len(Pc_f) else Fraction(0)
        iri = sum(qa_f[i - j] * Pvt_f[j] for j in range(min(i + 1, len(Pvt_f))))
        Pg_iv.append(iv_sub(iv_const(pci), iv_mul(e2a, iv_const(iri))))

    def compute_W_hi(U_strs):
        PU_f = conv_f(P_f, [Fraction(x) for x in U_strs])
        dsq = Pg_sq
        for i, pui in enumerate(PU_f):
            dsq = iv_add(dsq, iv_sub(iv_const(pui * pui), iv_mul(iv_const(2 * pui), Pg_iv[i])))
        return iv_sqrt_up(iv_mul(iv_const(nP_sq_f), iv_mul(iv_sq(et), dsq))[1])

    W3_hi = compute_W_hi(("1.284318", "0.283112", "0.035795"))
    W4_hi = compute_W_hi(("1.284148", "0.282324", "0.034149", "-0.001839"))
    W5_hi = compute_W_hi(("1.284196", "0.282286", "0.033797", "-0.002614", "-0.000872"))
    W6_hi = compute_W_hi(("1.284075", "0.282101", "0.033810", "-0.002043", "0.000401", "0.001423"))
    if verbose:
        print(f"Step 0: g0={g0[0]/B:.6f}..{g0[1]/B:.6f} g1={g1[0]/B:.6f} g2={g2[0]/B:.6f} "
              f"R2<={R2_hi/B:.6f} R3<={R3_hi/B:.6f} "
              f"W3<={W3_hi/B:.5f} W4<={W4_hi/B:.5f} W5<={W5_hi/B:.5f} W6<={W6_hi/B:.5f}", flush=True)

    Q_d = [
        iv_const(c_fracs[0]),
        iv_const(-2 * (c_fracs[1] + c_fracs[2] + c_fracs[3])),
        iv_const(2 * c_fracs[2] + 4 * c_fracs[3]),
        iv_const(Fraction(-4, 3) * c_fracs[3]),
    ]

    def Q_eval_pt(v_int):
        vv = (v_int, v_int)
        acc = Q_d[3]
        acc = iv_add(iv_mul(acc, vv), Q_d[2])
        acc = iv_add(iv_mul(acc, vv), Q_d[1])
        acc = iv_add(iv_mul(acc, vv), Q_d[0])
        return acc

    a_lo_i, a_hi_i = a_iv

    def D_bracket_int(vlo_i, vhi_i):
        if vlo_i >= a_hi_i:
            return (0, 0)
        qlo = Q_eval_pt(vlo_i)
        gap_hi_lo = max(0, 2 * (a_lo_i - vlo_i))
        gap_hi_hi = max(0, 2 * (a_hi_i - vlo_i))
        hi_v = iv_sub(qlo, iv_mul(exp_neg((gap_hi_lo, gap_hi_hi)), Qa_iv))[1]
        if vhi_i >= a_lo_i:
            lo_v = 0
        else:
            qhi = Q_eval_pt(vhi_i)
            gap_lo_lo = max(0, 2 * (a_lo_i - vhi_i))
            gap_lo_hi = max(0, 2 * (a_hi_i - vhi_i))
            lo_v = max(0, iv_sub(qhi, iv_mul(exp_neg((gap_lo_lo, gap_lo_hi)), Qa_iv))[0])
        return (lo_v, max(lo_v, hi_v))

    def D_bracket_frac(vl_f, vh_f):
        return D_bracket_int(iv_const(vl_f)[0], iv_const(vh_f)[1])

    # Precompute exact monotonic lookup table for D(v) at step D_H = B // 10000 (50x faster Step 6c)
    D_H = B // 10000
    assert D_H * 10000 == B
    D_N = a_hi_i // D_H + 3
    D_PT_LO = [0] * D_N
    D_PT_HI = [0] * D_N
    for _k in range(D_N):
        _db = D_bracket_int(_k * D_H, _k * D_H)
        D_PT_LO[_k] = _db[0]
        D_PT_HI[_k] = _db[1]
    assert D_PT_LO[-1] == 0 and D_PT_HI[-1] == 0

    def D_fast_int(vlo_i, vhi_i):
        if vlo_i >= a_hi_i:
            return (0, 0)
        k0 = vlo_i // D_H
        k1 = (vhi_i + D_H - 1) // D_H
        if k1 >= D_N:
            k1 = D_N - 1
        return (D_PT_LO[k1], D_PT_HI[k0])

    # Precompute exp(-k * D_H / B) for k = 0..60000 (covers [0, 6.0]) for fast Step 6c
    E_N = 60002
    E_PT_LO = [0] * E_N
    E_PT_HI = [0] * E_N
    _ed1 = exp_neg_pt(D_H)
    _el, _eh = B, B
    for _k in range(E_N):
        E_PT_LO[_k] = _el
        E_PT_HI[_k] = _eh
        _el = (_el * _ed1[0]) // B
        _eh = -((-(_eh * _ed1[1])) // B)

    def exp_neg_fast(xlo_i, xhi_i):
        k0 = xlo_i // D_H
        k1 = (xhi_i + D_H - 1) // D_H
        return (E_PT_LO[k1], E_PT_HI[k0])

    _qa_chk = Q_eval_pt(a_lo_i)
    assert abs(_qa_chk[0] - Qa_iv[0]) < 10**6, "Q_eval_pt mismatch"

    # --- STEP 1: Singletons k = 1 ---
    _u10 = Fraction(1, 10)
    assert (1 + Fraction(1034, 1000) * _u10) * (2 - 2 * _u10 + Fraction(4, 3) * _u10**2 - Fraction(2, 3) * _u10**3) > 2
    e01 = exp_pos(iv_const(Fraction(1, 10)))
    assert iv_mul(iv_sq(e01), iv_const(Fraction(336, 1000)))[1] < iv_const(Fraction(66, 100)**2)[0]
    slope_lo = iv_sub(b1_iv, iv_scale(iv_add(iv_mul(iv_const(Fraction(1034, 1000)), g1),
                                             iv_mul(iv_const(Fraction(66, 100)), (0, R3_hi))), t))
    assert slope_lo[0] > 0, f"small-x slope failed: {slope_lo[0]/B}"
    s_min_all = g0[0] - g1[1]
    s_hi_small = iv_add(iv_sub(g0, g1),
                        iv_scale(iv_add(iv_scale(iv_mul(iv_const(Fraction(66, 100)), (0, R2_hi)), t), b1_iv), 1, 50))[1]
    s_max_all = s_hi_small
    s_hi_arr = [s_hi_small] * 10000
    step1 = B // 20000
    assert step1 * 20000 == B
    x0_i = iv_const(x0_frac)[0]
    assert x0_i == iv_const(x0_frac)[1]
    th_i = th_iv[0]
    assert th_iv[0] == th_iv[1]
    def eval_S_bin(xli, xhi):
        e2lo = exp_neg_pt(10 * xli)
        e2hi = exp_neg_pt(10 * xhi)
        pref_lo = B - e2lo[1]
        pref_hi = B - e2hi[0]
        r_lo = e2hi[0]
        r_hi = e2lo[1]
        sum_lo = 0
        sum_hi = 0
        rlp = B
        rhp = B
        j = 1
        while j * xli < th_i:
            db = D_bracket_int(5 * j * xli, 5 * j * xhi)
            sum_lo += (rlp * db[0]) // B
            sum_hi += -((-(rhp * db[1])) // B)
            rlp = (rlp * r_lo) // B
            rhp = -((-(rhp * r_hi)) // B)
            j += 1
        kink_lo = max(0, xli - x0_i)
        kink_hi = max(0, xhi - x0_i)
        phi_lo = (b1_iv[0] * xli) // B + (b2_iv[0] * kink_lo) // B
        phi_hi = -((-(b1_iv[1] * xhi)) // B) + -((-(b2_iv[1] * kink_hi)) // B)
        return phi_lo + (pref_lo * sum_lo) // B, phi_hi + -((-(pref_hi * sum_hi)) // B)

    s_goal = g0[0] - g1[1] - B // 100000  # refine any bin dipping near g0 - g1
    for i in range(400, 10000):
        xli = i * step1
        xhi = (i + 1) * step1
        slo, shi = eval_S_bin(xli, xhi)
        if slo < s_goal:
            # 16-way exact split (step1 = 5*10**15 is divisible by 16? use 20: 5*10**15 / 20 exact!)
            sub_w = step1 // 20
            slo_m = shi
            for ks in range(20):
                al_ = xli + ks * sub_w
                ah_ = xhi if ks == 19 else xli + (ks + 1) * sub_w
                sl_, _ = eval_S_bin(al_, ah_)
                if sl_ < slo_m:
                    slo_m = sl_
            slo = max(slo, slo_m)
        s_hi_arr[i] = shi
        if slo < s_min_all:
            s_min_all = slo
        if shi > s_max_all:
            s_max_all = shi

    # 500-bin coarse array (width 0.001) + exact slice fallback for O(1) S_box_hi
    s_coarse = [max(s_hi_arr[20 * k : 20 * (k + 1)]) for k in range(500)]

    def S_box_hi(xl_f, xh_f):
        if xh_f <= 0:
            return s_hi_small
        q_lo = xl_f * 1000
        i0 = max(0, q_lo.numerator // q_lo.denominator)
        q_hi = xh_f * 1000
        i1 = q_hi.numerator // q_hi.denominator
        if q_hi.numerator % q_hi.denominator != 0:
            i1 += 1
        if i1 <= i0:
            i1 = i0 + 1
        i1 = min(500, i1)
        m = s_coarse[i0]
        for k in range(i0 + 1, i1):
            if s_coarse[k] > m:
                m = s_coarse[k]
        return m

    assert s_min_all > B and 3 * s_max_all < M_iv[0], f"Step 1 failed: {s_min_all/B}, {s_max_all/B}"
    if verbose:
        print(f"Step 1 (k=1): S in [{s_min_all/B:.6f}, {s_max_all/B:.6f}] (3*s_max={3*s_max_all/B:.5f})", flush=True)

    # --- STEP 2: k = 2 ---
    ea_pos = exp_pos(a_iv)[1]
    lo2_0 = g0[0] - R2_hi
    lo2_th = g0[0] + iv_mul(b1_iv, th_iv)[0] - iv_mul(C_iv, iv_sq(th_iv))[1] - -((-(R2_hi * ea_pos)) // B)
    hi2_th = g0[1] + iv_mul(b_top_iv, th_iv)[1] + -((-(R2_hi * ea_pos)) // B)
    assert lo2_0 > B and lo2_th > B and hi2_th < M_iv[0], "Step 2 failed"
    if verbose:
        print(f"Step 2 (k=2): lo>={min(lo2_0, lo2_th)/B:.5f}, hi<={hi2_th/B:.5f}", flush=True)

    # --- STEP 3: Lower bound k >= 3 ---
    em5 = exp_neg((5 * B, 5 * B))[1]
    lo4_0 = g0[0] - -((-(W4_hi * em5)) // B)
    lo4_1 = g0[0] + b1_iv[0] - C_iv[1] - W4_hi
    assert lo4_0 > B and lo4_1 > B, f"Step 3 (k>=4) failed: {lo4_0/B}, {lo4_1/B}"
    w89 = Fraction(89, 100)
    w89_iv = iv_const(w89)
    assert 2 * w89 / 3 > theta
    ew89 = exp_neg(iv_const(5 * (1 - w89)))[1]
    lo3_0 = g0[0] - -((-(W3_hi * em5)) // B)
    lo3_89a = g0[0] + iv_mul(b1_iv, w89_iv)[0] - iv_mul(C_iv, iv_sq(w89_iv))[1] - -((-(W3_hi * ew89)) // B)
    d2pair = iv_scale(iv_mul(C_iv, iv_sq(th_iv)), 2)[1]
    lo3_89b = g0[0] + iv_mul(b1_iv, w89_iv)[0] - d2pair - -((-(W3_hi * ew89)) // B)
    lo3_1 = g0[0] + b1_iv[0] - d2pair - W3_hi
    assert min(lo3_0, lo3_89a, lo3_89b, lo3_1) > B, "Step 3 (k=3) failed"
    if verbose:
        print(f"Step 3 (floor k>=3): lo4>={min(lo4_0, lo4_1)/B:.5f}, lo3>={min(lo3_0, lo3_89a, lo3_89b, lo3_1)/B:.5f}", flush=True)

    # --- STEP 4 & 5: k=3 (w<=theta), k>=4 (w<=w0=0.80), and Case 1 (a+b<=theta) ---
    w0 = Fraction(4, 5)
    w0_iv = iv_const(w0)
    assert w0 > theta
    hi_k3_sm = g0[1] + iv_mul(b_top_iv, th_iv)[1] + -((-(W3_hi * exp_neg(iv_const(5 * (1 - theta)))[1])) // B)
    hi_w0 = g0[1] + iv_mul(b_top_iv, w0_iv)[1] + -((-(W4_hi * exp_neg(iv_const(5 * (1 - w0)))[1])) // B)
    assert hi_k3_sm < M_iv[0] and hi_w0 < M_iv[0], f"Step 4 failed: k3={hi_k3_sm/B}, w0={hi_w0/B}"
    c1_max = 0
    for i in range(80, 100):
        wl = Fraction(i, 100)
        wh = Fraction(i + 1, 100)
        val = (g0[1] + iv_mul(b_top_iv, iv_const(wh))[1]
               + -((-(W4_hi * exp_neg(iv_const(5 * (1 - wh)))[1])) // B)
               - iv_mul(C_iv, iv_const(wl * (2 * wl - 1)))[0])
        if val > c1_max:
            c1_max = val
    assert c1_max < M_iv[0], f"Step 5 failed: {c1_max/B}"
    if verbose:
        print(f"Step 4-5: k3_sm<={hi_k3_sm/B:.5f}, w<=0.80<={hi_w0/B:.5f}, C1<={c1_max/B:.5f}", flush=True)

    # --- Adjoint helper ---
    def adjoint_raw(r_int, xlo_f, xhi_f, K=6, p_back=Fraction(0)):
        x_iv = (iv_const(xlo_f)[0], iv_const(xhi_f)[1])
        if r_int == 0:
            ys = [x_iv]
            betas = [(B, B)]
            y_idx = [1]
        else:
            ys = [(0, 0)]
            betas = [iv_const(Fraction(1, r_int))]
            y_idx = [0]
            u_iv = iv_scale(x_iv, t)
            s2u = sinh2_iv(u_iv)
            j = 1
            while j * xhi_f <= theta:
                ys.append(iv_scale(x_iv, j))
                ep = (B, B) if j == 1 else exp_neg(iv_scale(u_iv, j - 1))
                betas.append(iv_neg(iv_mul(s2u, ep)))
                y_idx.append(j)
                j += 1
            assert j * xlo_f >= theta
        m_terms = len(ys)
        Plow = [(0, 0)] * 4
        Isum = [(0, 0)] * (K + 1)
        for idx in range(m_terms):
            bt = betas[idx]
            y = ys[idx]
            vy = iv_scale(y, t)
            ey = exp_neg(vy)
            qy = q_polys_iv_tight(vy, 3)
            for k in range(4):
                acc = (0, 0)
                for i in range(k, 4):
                    acc = iv_add(acc, iv_mul(qy[i - k], c_iv[i]))
                Plow[k] = iv_add(Plow[k], iv_mul(bt, iv_mul(ey, acc)))
            s = iv_sub(th_iv, y)
            if s[0] < 0:
                s = (0, max(0, s[1]))
            vs = iv_scale(s, t)
            es = exp_neg(vs)
            qs = q_polys_iv_tight(vs, K)
            for k in range(K + 1):
                acc = (0, 0)
                for l in range(min(k, 3) + 1):
                    acc = iv_add(acc, iv_mul(qs[k - l], v_iv[l]))
                Isum[k] = iv_add(Isum[k], iv_mul(bt, iv_mul(es, acc)))
        coeffs = [iv_sub(Plow[k] if k <= 3 else (0, 0), Isum[k]) for k in range(K + 1)]
        need_back = (p_back != 0)
        ip0, ip1g, ip1l = {}, {}, {}
        for dj in set(abs(y_idx[ia] - y_idx[ib]) for ia in range(m_terms) for ib in range(m_terms)):
            d_iv = iv_scale(x_iv, t * dj)
            ed = exp_neg(d_iv)
            qd = q_polys_iv_tight(d_iv, 3)
            Iv = []
            for m_ in range(4):
                acc = (0, 0)
                for l in range(m_ + 1):
                    acc = iv_add(acc, iv_mul(qd[m_ - l], v_iv[l]))
                Iv.append(iv_mul(ed, acc))
            s0 = (0, 0)
            for m_ in range(4):
                s0 = iv_add(s0, iv_mul(v_iv[m_], Iv[m_]))
            ip0[dj] = s0
            if need_back:
                s1 = (0, 0)
                s2 = (0, 0)
                for m_ in range(3):
                    s1 = iv_add(s1, iv_mul(Iv[m_], v_iv[m_ + 1]))
                    s2 = iv_add(s2, iv_mul(v_iv[m_], Iv[m_ + 1]))
                ip1g[dj] = s1
                ip1l[dj] = s2
        vnorm = (0, 0)
        vlag = (0, 0)
        for ia in range(m_terms):
            for ib in range(m_terms):
                dj = abs(y_idx[ia] - y_idx[ib])
                bb = iv_mul(betas[ia], betas[ib])
                vnorm = iv_add(vnorm, iv_mul(bb, ip0[dj]))
                if need_back:
                    vlag = iv_add(vlag, iv_mul(bb, ip1g[dj] if y_idx[ia] <= y_idx[ib] else ip1l[dj]))
        w4_sq = vnorm
        for k in range(4):
            w4_sq = iv_sub(w4_sq, iv_sq(Isum[k]))
        tail_sq = [None] * (K + 1)
        tail_sq[4] = w4_sq
        for k in range(3, -1, -1):
            tail_sq[k] = iv_add(tail_sq[k + 1], iv_sq(coeffs[k]))
        for k in range(5, K + 1):
            tail_sq[k] = iv_sub(tail_sq[k - 1], iv_sq(Isum[k - 1]))
        tail_lo = [iv_sqrt_lo(tail_sq[k][0]) for k in range(K + 1)]
        tail_hi = [iv_sqrt_up(tail_sq[k][1]) for k in range(K + 1)]
        back_lo = back_hi = None
        if need_back:
            p2 = p_back * p_back
            p_iv = iv_const(p_back)
            bw_tot = iv_sub(iv_sub(iv_mul(iv_const(1 + p2), vnorm), iv_mul(iv_const(p2), iv_sq(Isum[0]))),
                            iv_mul(iv_const(2 * p_back), vlag))
            bw4 = bw_tot
            for k in range(4):
                bw4 = iv_sub(bw4, iv_sq(iv_sub(Isum[k], iv_mul(p_iv, Isum[k + 1]))))
            bt_sq = [None] * K
            bt_sq[4] = bw4
            for k in range(3, -1, -1):
                bt_sq[k] = iv_add(bt_sq[k + 1], iv_sq(iv_sub(coeffs[k], iv_mul(p_iv, coeffs[k + 1]))))
            for k in range(5, K):
                bt_sq[k] = iv_sub(bt_sq[k - 1], iv_sq(iv_sub(Isum[k - 1], iv_mul(p_iv, Isum[k]))))
            inv_d = iv_const(Fraction(1) / (1 - p2))
            back_lo = [iv_sqrt_lo(iv_mul(inv_d, bt_sq[k])[0]) for k in range(K)]
            back_hi = [iv_sqrt_up(iv_mul(inv_d, bt_sq[k])[1]) for k in range(K)]
        return coeffs, tail_lo, tail_hi, back_lo, back_hi

    def adjoint_adapt(r_int, xl, xh, K=5, p_back=Fraction(0), tol_frac=Fraction(1, 500),
                      c1_div=0, max_depth=8, min_w=Fraction(1, 200000)):
        tol = iv_const(tol_frac)[1]
        stack = [(xl, xh, 0)]
        c_acc = None
        th_acc = None
        bh_acc = None
        n_sub = 0
        while stack:
            a_, b_, dp = stack.pop()
            cf, tl, th_, bl, bh = adjoint_raw(r_int, a_, b_, K=K, p_back=p_back)
            gap = th_[K] - tl[K]
            if bh is not None and bh[K - 1] - bl[K - 1] > gap:
                gap = bh[K - 1] - bl[K - 1]
            if c1_div > 0 and cf[1][1] - cf[1][0] > tol // c1_div:
                gap = tol + 1
            if gap > tol and dp < max_depth and (b_ - a_) > min_w:
                mid = (a_ + b_) / 2
                stack.append((mid, b_, dp + 1))
                stack.append((a_, mid, dp + 1))
            else:
                n_sub += 1
                if c_acc is None:
                    c_acc = list(cf)
                    th_acc = list(th_)
                    bh_acc = list(bh) if bh is not None else None
                else:
                    for k in range(K + 1):
                        c_acc[k] = (min(c_acc[k][0], cf[k][0]), max(c_acc[k][1], cf[k][1]))
                        if th_[k] > th_acc[k]:
                            th_acc[k] = th_[k]
                    if bh_acc is not None:
                        for k in range(K):
                            if bh[k] > bh_acc[k]:
                                bh_acc[k] = bh[k]
        return c_acc, th_acc, bh_acc, n_sub

    # --- STEP 6: Case 2 (hidden triangle b + c > theta) ---
    p_b = Fraction(3, 5)
    bp_all = [theta / j for j in range(1, 20)] + [x0_frac]
    g3 = make_grid(Fraction(599, 10000), Fraction(4701, 10000), 480, bp_all)
    t3_L1, t3_L2, t3_L3, t3_L4 = [], [], [], []
    t3_N2, t3_N3, t3_N4, t3_N5 = [], [], [], []
    t3_B2, t3_B3, t3_B4 = [], [], []
    tot_sub3 = 0
    for i in range(len(g3) - 1):
        xl_, xh_ = g3[i], g3[i + 1]
        cd = 28 if (Fraction(19, 100) <= xh_ and xl_ <= Fraction(41, 100)) else 12
        cf, th_, bk_, ns = adjoint_adapt(3, xl_, xh_, K=5, p_back=p_b,
                                         tol_frac=Fraction(1, 300), c1_div=cd, max_depth=7)
        tot_sub3 += ns
        t3_L1.append((-cf[1][1], -cf[1][0]))
        t3_L2.append((-cf[2][1], -cf[2][0]))
        t3_L3.append((-cf[3][1], -cf[3][0]))
        t3_L4.append((-cf[4][1], -cf[4][0]))
        t3_N2.append(th_[2])
        t3_N3.append(th_[3])
        t3_N4.append(th_[4])
        t3_N5.append(th_[5])
        t3_B2.append(min(th_[2], bk_[2]))
        t3_B3.append(min(th_[3], bk_[3]))
        t3_B4.append(min(th_[4], bk_[4]))

    def affine_max(grid, vals_iv, alpha_f, add_phi=True, x_lo_cut=None, x_hi_cut=None):
        A_hi = -10**40
        for i in range(len(grid) - 1):
            xl, xh = grid[i], grid[i + 1]
            if x_lo_cut is not None and xh <= x_lo_cut:
                continue
            if x_hi_cut is not None and xl >= x_hi_cut:
                continue
            vhi = vals_iv[i][1]
            if add_phi:
                # phi(x) - alpha * x is convex on [xl, xh], so its max is at an endpoint
                el = phi_frac(xl) - alpha_f * (xl - Fraction(1, 3))
                eh = phi_frac(xh) - alpha_f * (xh - Fraction(1, 3))
                cand = vhi + iv_const(el if el >= eh else eh)[1]
            else:
                xm = xl if alpha_f >= 0 else xh
                cand = vhi - iv_const(alpha_f * (xm - Fraction(1, 3)))[0]
            if cand > A_hi:
                A_hi = cand
        return A_hi

    def best_aff(grid, vals_iv, add_phi=True, lo_s=Fraction(0), hi_s=Fraction(3), n_s=60):
        bA, bal = 10**40, lo_s
        for k in range(n_s + 1):
            al = lo_s + (hi_s - lo_s) * k / n_s
            A = affine_max(grid, vals_iv, al, add_phi=add_phi)
            if A < bA:
                bA, bal = A, al
        return bA, bal

    # c-binned affine upper bounds for m = 1 (10 bins covering [0.0599, 0.334])
    c_bins = [
        (Fraction(599, 10000), Fraction(12, 100)),
        (Fraction(12, 100), Fraction(16, 100)),
        (Fraction(16, 100), Fraction(19, 100)),
        (Fraction(19, 100), Fraction(21, 100)),
        (Fraction(21, 100), Fraction(23, 100)),
        (Fraction(23, 100), Fraction(25, 100)),
        (Fraction(25, 100), Fraction(27, 100)),
        (Fraction(27, 100), Fraction(29, 100)),
        (Fraction(29, 100), Fraction(31, 100)),
        (Fraction(31, 100), Fraction(334, 1000)),
    ]
    c_bin_aff1 = []
    for cl, ch in c_bins:
        blo = max(cl, theta - ch)
        b_best, al_best = 10**40, Fraction(1)
        for k in range(101):
            al = Fraction(5, 10) + Fraction(2 * k, 100)
            Ac = affine_max(g3, t3_L1, al, True, cl, ch)
            Aab = affine_max(g3, t3_L1, al, True, blo, Fraction(4701, 10000))
            if Ac + 2 * Aab < b_best:
                b_best = Ac + 2 * Aab
                al_best = al
        c_bin_aff1.append((cl, ch, b_best, al_best))

    # Also c-binned L1_r (max 0), L2_abs, N2, N3 for tight Step 6b on s in [0, 0.03]
    c_bin_ext = []
    t3_L2_abs = [(0, max(-iv[0], iv[1])) for iv in t3_L2]
    for cl, ch in c_bins:
        blo = max(cl, theta - ch)
        def cb_best(vals_iv, lo_s, hi_s):
            bb_, alb_ = 10**40, lo_s
            for k in range(21):
                al = lo_s + (hi_s - lo_s) * k / 20
                Ac = affine_max(g3, vals_iv, al, False, cl, ch)
                Aab = affine_max(g3, vals_iv, al, False, blo, Fraction(4701, 10000))
                if Ac + 2 * Aab < bb_:
                    bb_, alb_ = Ac + 2 * Aab, al
            return bb_, alb_
        bL1r, aL1r = cb_best(t3_L1, Fraction(-1), Fraction(0))
        bL2a, aL2a = cb_best(t3_L2_abs, Fraction(-1, 2), Fraction(1, 2))
        bN2, aN2 = cb_best([(0, z) for z in t3_N2], Fraction(-1, 2), Fraction(1, 2))
        bN3, aN3 = cb_best([(0, z) for z in t3_N3], Fraction(-1, 2), Fraction(1, 2))
        c_bin_ext.append((bL1r, aL1r, bL2a, aL2a, bN2, aN2, bN3, aN3))

    A2_s0, al2 = best_aff(g3, t3_L2, True, Fraction(1), Fraction(5, 2))
    A3_s0, al3 = best_aff(g3, t3_L3, True, Fraction(1), Fraction(5, 2))
    A4_s0, al4 = best_aff(g3, t3_L4, True, Fraction(1), Fraction(5, 2))
    A5_s0, al5 = best_aff(g3, [(0, z) for z in t3_N5], True, Fraction(1), Fraction(5, 2))
    A1_r, al1_r = best_aff(g3, t3_L1, False, Fraction(-1), Fraction(0))
    A2_r, al2_r = best_aff(g3, t3_L2, False, Fraction(-1, 2), Fraction(1, 2))
    A3_r, al3_r = best_aff(g3, t3_L3, False, Fraction(-1, 2), Fraction(1, 2))
    A4_r, al4_r = best_aff(g3, t3_L4, False, Fraction(-1, 2), Fraction(1, 2))
    AN2, alN2 = best_aff(g3, [(0, z) for z in t3_N2], False, Fraction(0), Fraction(1, 2))
    AN3, alN3 = best_aff(g3, [(0, z) for z in t3_N3], False, Fraction(0), Fraction(1, 2))
    AN4, alN4 = best_aff(g3, [(0, z) for z in t3_N4], False, Fraction(0), Fraction(1, 2))
    AN5, alN5 = best_aff(g3, [(0, z) for z in t3_N5], False, Fraction(0), Fraction(1, 2))
    AB2, alB2 = best_aff(g3, [(0, z) for z in t3_B2], False, Fraction(0), Fraction(1, 2))
    AB3, alB3 = best_aff(g3, [(0, z) for z in t3_B3], False, Fraction(0), Fraction(1, 2))
    AB4, alB4 = best_aff(g3, [(0, z) for z in t3_B4], False, Fraction(0), Fraction(1, 2))
    if verbose:
        cb_hi = max(g0[1] + bb for _, _, bb, _ in c_bin_aff1)
        print(f"Step 6a ({tot_sub3} T3 sub-ivs, {time.time()-t0:.1f}s): cb_A1={cb_hi/B:.5f}, "
              f"g0+3*A2={(g0[1]+3*A2_s0)/B:.5f}, 3*AN2={3*AN2/B:.4f}, 3*AB2={3*AB2/B:.4f}, 3*AN5={3*AN5/B:.4f}", flush=True)

    # 6b) m = 1, s in [0, 0.206] using fast split bound first, keeping only bins >= M_iv[0] for 6c
    t_over_s3 = iv_const(Fraction(t * 10000, 17320))[1]
    assert 17320 * 17320 < 3 * 10000 * 10000
    c2_m1_max = 0
    c2_m1_at = None
    s_stack = []
    for is_ in range(206):
        slo = Fraction(is_, 1000)
        shi = Fraction(is_ + 1, 1000)
        Wlo_min = max(Fraction(3, 2) * theta, w0 - shi)
        Whi_max = 1 - slo
        if Wlo_min >= Whi_max:
            continue
        ets = exp_pos(iv_const(t * shi))[1]
        # Exact increasing upper bound h_1(u) = 2u/(1 - e^{-2u}) at u = t * shi
        uhi_iv = iv_const(t * shi)
        e2u = exp_neg(iv_scale(uhi_iv, 2))
        omr = (B - e2u[1], B - e2u[0])
        h1_hi = iv_div(iv_scale(uhi_iv, 2), omr)[1]
        h1_ex = max(0, h1_hi - B)
        # On [0, 0.05], use elementary increasing bound |h_2(u)| <= u^2 (e^{2u} + 1) / 6
        h2_abs_hi = (iv_scale(iv_mul(iv_sq(uhi_iv), iv_add(iv_sq(exp_pos(uhi_iv)), (B, B))), 1, 6)[1]
                     if shi <= Fraction(5, 100) else None)
        rem_c = -((-(ets * -((-(t_over_s3 * iv_const(shi)[1])) // B))) // B)
        phi_s = iv_mul(b1_iv, iv_const(shi))[1]
        b_s = 0
        for iW in range(24):
            Wl = Wlo_min + (Whi_max - Wlo_min) * iW / 24
            Wh = Wlo_min + (Whi_max - Wlo_min) * (iW + 1) / 24
            D_lo = iv_mul(C_iv, iv_const(slo * Wl * (Fraction(1) / (1 - slo) + Fraction(1) / (1 - Wl / 3))))[0]
            for ib_, (cl, ch, bb, al_b) in enumerate(c_bin_aff1):
                if cl > Wh / 3 or cl + 2 * max(cl, theta - ch) > Wh:
                    continue
                bL1r, aL1r, bL2a, aL2a, bN2, aN2, bN3, aN3 = c_bin_ext[ib_]
                s_phi_L1 = bb + iv_const(al_b * ((Wh if al_b >= 0 else Wl) - 1))[1]
                L1_hi = max(0, bL1r + iv_const(aL1r * ((Wh if aL1r >= 0 else Wl) - 1))[1])
                N2_hi = bN2 + iv_const(aN2 * ((Wh if aN2 >= 0 else Wl) - 1))[1]
                tail_b = -((-(rem_c * N2_hi)) // B)
                if h2_abs_hi is not None and h2_abs_hi >= 0:
                    L2a_hi = bL2a + iv_const(aL2a * ((Wh if aL2a >= 0 else Wl) - 1))[1]
                    N3_hi = bN3 + iv_const(aN3 * ((Wh if aN3 >= 0 else Wl) - 1))[1]
                    tail_b2 = -((-(h2_abs_hi * L2a_hi)) // B) + -((-(rem_c * N3_hi)) // B)
                    if tail_b2 < tail_b:
                        tail_b = tail_b2
                val = g0[1] + s_phi_L1 + -((-(h1_ex * L1_hi)) // B) + tail_b + phi_s - D_lo
                if val > b_s:
                    b_s = val
        if b_s >= M_iv[0] and slo == 0:
            # Analytic slope check on s in [0, 0.001]: for W <= 0.99, s_phi_L1 drops by >= 0.01 * al_b;
            # for W in [0.99, 1 - s], write W <= 1 - s and check coefficient of s is <= 0!
            assert shi <= Fraction(1, 1000)
            b_zero = 0
            W_cut = Fraction(99, 100)
            # Slope upper factors per unit s on [0, shi] (u <= 0.005 <= 0.1):
            k_h1 = iv_const(Fraction(1034, 1000) * t)[1]  # h1(u) - 1 <= 1.034 * 5 * s
            k_rem = -((-(ets * t_over_s3)) // B)          # ||e_1||_2 <= e^{5 shi} (5/sqrt(3)) s
            k_h2 = iv_scale(iv_mul(iv_const(Fraction(t * t) * shi), iv_add(iv_sq(exp_pos(uhi_iv)), (B, B))), 1, 6)[1]
            k_D = iv_mul(C_iv, iv_const(W_cut * (1 + Fraction(1) / (1 - W_cut / 3))))[0]
            for ib_, (cl, ch, bb, al_b) in enumerate(c_bin_aff1):
                bL1r, aL1r, bL2a, aL2a, bN2, aN2, bN3, aN3 = c_bin_ext[ib_]
                # Part A: W in [Wlo_min, 0.99]
                s_pA = bb + iv_const(al_b * ((W_cut if al_b >= 0 else Wlo_min) - 1))[1]
                L1A = max(0, bL1r + iv_const(aL1r * ((W_cut if aL1r >= 0 else Wlo_min) - 1))[1])
                N2A = bN2 + iv_const(aN2 * ((W_cut if aN2 >= 0 else Wlo_min) - 1))[1]
                vA = g0[1] + s_pA + -((-(h1_ex * L1A)) // B) + -((-(rem_c * N2A)) // B) + phi_s
                if vA > b_zero:
                    b_zero = vA
                # Part B: W in [0.99, 1 - s] (al_b >= 0 since search range is [0.5, 2.5])
                assert al_b >= 0
                L1B = max(0, bL1r + iv_const(aL1r * ((Fraction(1) if aL1r >= 0 else W_cut) - 1))[1])
                L2B = bL2a + iv_const(aL2a * ((Fraction(1) if aL2a >= 0 else W_cut) - 1))[1]
                N3B = bN3 + iv_const(aN3 * ((Fraction(1) if aN3 >= 0 else W_cut) - 1))[1]
                sl_s = (-((-(k_h1 * L1B)) // B) + -((-(k_h2 * L2B)) // B)
                        + -((-(k_rem * N3B)) // B) + b1_iv[1] - iv_const(al_b)[0] - k_D)
                vB = g0[1] + bb + (0 if sl_s <= 0 else -((-(sl_s * iv_const(shi)[1])) // B))
                if vB > b_zero:
                    b_zero = vB
            b_s = min(b_s, b_zero)
        elif b_s >= M_iv[0] and slo < Fraction(3, 100):
            # Subdivide [slo, shi] into 10 micro-bins of width 0.0001
            b_sub = 0
            for km in range(10):
                ml = slo + (shi - slo) * km / 10
                mh = slo + (shi - slo) * (km + 1) / 10
                mu_iv = iv_const(t * mh)
                me2u = exp_neg(iv_scale(mu_iv, 2))
                momr = (B - me2u[1], B - me2u[0])
                mh1_ex = max(0, iv_div(iv_scale(mu_iv, 2), momr)[1] - B)
                mh2 = iv_scale(iv_mul(iv_sq(mu_iv), iv_add(iv_sq(exp_pos(mu_iv)), (B, B))), 1, 6)[1]
                mrem = -((-(exp_pos(mu_iv)[1] * -((-(t_over_s3 * iv_const(mh)[1])) // B))) // B)
                mphs = iv_mul(b1_iv, iv_const(mh))[1]
                mWl0 = max(Fraction(3, 2) * theta, w0 - mh)
                mWh1 = 1 - ml
                for iW in range(24):
                    Wl = mWl0 + (mWh1 - mWl0) * iW / 24
                    Wh = mWl0 + (mWh1 - mWl0) * (iW + 1) / 24
                    D_lo = iv_mul(C_iv, iv_const(ml * Wl * (Fraction(1) / (1 - ml) + Fraction(1) / (1 - Wl / 3))))[0]
                    for ib_, (cl, ch, bb, al_b) in enumerate(c_bin_aff1):
                        if cl > Wh / 3 or cl + 2 * max(cl, theta - ch) > Wh:
                            continue
                        bL1r, aL1r, bL2a, aL2a, bN2, aN2, bN3, aN3 = c_bin_ext[ib_]
                        spL = bb + iv_const(al_b * ((Wh if al_b >= 0 else Wl) - 1))[1]
                        L1h = max(0, bL1r + iv_const(aL1r * ((Wh if aL1r >= 0 else Wl) - 1))[1])
                        L2h = bL2a + iv_const(aL2a * ((Wh if aL2a >= 0 else Wl) - 1))[1]
                        N3h = bN3 + iv_const(aN3 * ((Wh if aN3 >= 0 else Wl) - 1))[1]
                        val = g0[1] + spL + -((-(mh1_ex * L1h)) // B) + -((-(mh2 * L2h)) // B) + -((-(mrem * N3h)) // B) + mphs - D_lo
                        if val > b_sub:
                            b_sub = val
            b_s = min(b_s, b_sub)
        if b_s >= M_iv[0] and slo >= Fraction(3, 100):
            s_stack.append((slo, shi))
        elif b_s > c2_m1_max:
            c2_m1_max = b_s
            c2_m1_at = ("6b", float(slo), float(shi))

    def neg_h_T3_up_int(xli, xhi, sli, shi):
        e2s = exp_neg_fast(10 * sli, 10 * shi)
        sp_l = B - e2s[1]
        sp_h = B - e2s[0]

        def hI_scaled(yli, yhi):
            sub_l = 0
            sub_h = 0
            q = 1
            while yli + q * sli < th_i:
                db = D_fast_int(5 * (yli + q * sli), 5 * (yhi + q * shi))
                if q == 1:
                    sub_l += db[0]
                    sub_h += db[1]
                else:
                    eq = exp_neg_fast(10 * (q - 1) * sli, 10 * (q - 1) * shi)
                    sub_l += (eq[0] * db[0]) // B
                    sub_h += -((-(eq[1] * db[1])) // B)
                q += 1
            d0 = D_fast_int(5 * yli, 5 * yhi)
            return (d0[0] - -((-(sp_h * sub_h)) // B), d0[1] - (sp_l * sub_l) // B)

        h0 = hI_scaled(0, 0)
        tot_h = (-h0[0]) // 3 + (1 if (-h0[0]) % 3 else 0)
        e2x = exp_neg_fast(10 * xli, 10 * xhi)
        pr_l = B - e2x[1]
        pr_h = B - e2x[0]
        j = 1
        while j * xli < th_i:
            hj = hI_scaled(j * xli, j * xhi)
            if j == 1:
                tl, th_ = hj
            else:
                ej = exp_neg_fast(10 * (j - 1) * xli, 10 * (j - 1) * xhi)
                tl = (ej[0] * hj[0]) // B if hj[0] >= 0 else (ej[1] * hj[0]) // B
                th_ = -((-(ej[1] * hj[1])) // B) if hj[1] >= 0 else -((-(ej[0] * hj[1])) // B)
            tot_h += -((-(pr_h * th_)) // B) if th_ >= 0 else -((-(pr_l * th_)) // B)
            j += 1
        return tot_h

    # 6c) Merge consecutive s-bins to width <= 0.004, use fast D_TAB + precomputed int phi - al*x
    if s_stack:
        s_min_c = s_stack[0][0]
        s_max_c = s_stack[-1][1]
        s_stack = []
        cur = s_min_c
        while cur < s_max_c:
            step_c = Fraction(1, 1000) if cur < Fraction(4, 100) else Fraction(1, 250)
            nxt = min(s_max_c, cur + step_c)
            s_stack.append((cur, nxt))
            cur = nxt
        g3m = make_grid(Fraction(599, 10000), Fraction(4701, 10000), 300, bp_all)
        ng3m = len(g3m) - 1
        g3m_i = [(iv_const(g3m[i])[0], iv_const(g3m[i + 1])[1]) for i in range(ng3m)]
        # Precompute integer upper bound of phi(x) - al*(x - 1/3) for 17 slopes al = ks/8
        als_c = [Fraction(ks, 8) for ks in range(17)]
        phi_al_hi = []
        for al in als_c:
            row = []
            for ix in range(ng3m):
                xl_, xh_ = g3m[ix], g3m[ix + 1]
                el = phi_frac(xl_) - al * (xl_ - Fraction(1, 3))
                eh = phi_frac(xh_) - al * (xh_ - Fraction(1, 3))
                row.append(iv_const(el if el >= eh else eh)[1])
            phi_al_hi.append(row)
        # Precompute c-bin index masks and x/(1-x) lower bounds as ints
        cb_masks = []
        for cl, ch in c_bins:
            blo = max(cl, theta - ch)
            ic_list = [ix for ix in range(ng3m) if g3m[ix + 1] > cl and g3m[ix] < ch]
            iab_list = [ix for ix in range(ng3m) if g3m[ix + 1] > blo]
            cb_masks.append((cl, blo, ic_list, iab_list))
        x_over_1mx_lo = [iv_const(g3m[ix] / (1 - g3m[ix]))[0] for ix in range(ng3m)]
        if verbose:
            print(f"Step 6c: {len(s_stack)} merged s-bins ({float(s_min_c):.3f}..{float(s_max_c):.3f})", flush=True)
    n_6c_eval = 0
    while s_stack:
        slo, shi = s_stack.pop()
        Wlo_min = max(Fraction(3, 2) * theta, w0 - shi)
        Whi_max = 1 - slo
        if Wlo_min >= Whi_max:
            continue
        n_6c_eval += 1
        sli, shii = iv_const(slo)[0], iv_const(shi)[1]
        cs_lo = iv_mul(C_iv, (sli, sli))[0]
        inv_1ms_lo = iv_const(Fraction(1) / (1 - slo))[0]
        x_cap_s = 1 - slo - theta
        vals_x = [None] * ng3m
        for ix in range(ng3m):
            if g3m[ix] > x_cap_s:
                break
            uh = neg_h_T3_up_int(g3m_i[ix][0], g3m_i[ix][1], sli, shii)
            xli = g3m_i[ix][0]
            dx = (cs_lo * (x_over_1mx_lo[ix] + (xli * inv_1ms_lo) // B)) // B
            vals_x[ix] = uh - dx
        phi_s = iv_mul(b1_iv, iv_const(shi))[1]
        Wm_m1 = iv_const(Whi_max - 1)[1]
        best_s = 10**40
        for ks in range(17):
            row = phi_al_hi[ks]
            A_s = -10**40
            for ix in range(ng3m):
                vx = vals_x[ix]
                if vx is None:
                    break
                cand = vx + row[ix]
                if cand > A_s:
                    A_s = cand
            tot = g0[1] + 3 * A_s - (ks * (-Wm_m1)) // 8 + phi_s
            if tot < best_s:
                best_s = tot
        if best_s >= M_iv[0]:
            cb_s = -10**40
            for cl, blo, ic_list, iab_list in cb_masks:
                if cl > Whi_max / 3 or cl + 2 * blo > Whi_max:
                    continue
                b_loc = 10**40
                for ks in range(17):
                    row = phi_al_hi[ks]
                    Ac = -10**40
                    for ix in ic_list:
                        vx = vals_x[ix]
                        if vx is None:
                            break
                        cand = vx + row[ix]
                        if cand > Ac:
                            Ac = cand
                    Aab = -10**40
                    for ix in iab_list:
                        vx = vals_x[ix]
                        if vx is None:
                            break
                        cand = vx + row[ix]
                        if cand > Aab:
                            Aab = cand
                    tot = g0[1] + Ac + 2 * Aab - (ks * (-Wm_m1)) // 8 + phi_s
                    if tot < b_loc:
                        b_loc = tot
                if b_loc > cb_s:
                    cb_s = b_loc
            if cb_s < best_s:
                best_s = cb_s
        if best_s >= M_iv[0] and (shi - slo) > Fraction(1, 8000):
            mid = (slo + shi) / 2
            s_stack.append((mid, shi))
            s_stack.append((slo, mid))
        else:
            if best_s > c2_m1_max:
                c2_m1_max = best_s
                c2_m1_at = ("6c", float(slo), float(shi))

    # 6d) m >= 2, s in [0, 0.206] using backward-weighted ABm for b_dir and exact kink bound
    m_specs = [
        (2, A2_s0, al2, A2_r, al2_r, AB2, alB2, AN3, alN3),
        (3, A3_s0, al3, A3_r, al3_r, AB3, alB3, AN4, alN4),
        (4, A4_s0, al4, A4_r, al4_r, AB4, alB4, AN5, alN5),
        (5, A5_s0, al5, AN5, alN5, AN5, alN5, AN5, alN5),
    ]
    c2_m2_max = 0
    c2_m2_at = None
    s_end = Fraction(206, 1000)
    assert 3 * x0_frac > 1
    for is_ in range(80):
        slo = s_end * is_ / 80
        shi = s_end * (is_ + 1) / 80
        Wlo_min = max(Fraction(3, 2) * theta, w0 - shi)
        Whi_max = 1 - slo
        if Wlo_min >= Whi_max:
            continue
        ets = exp_pos(iv_const(t * shi))[1]
        phi_s = iv_mul(b1_iv, iv_const(shi))[1]
        rep = -((-(t_over_s3 * iv_const(shi)[1])) // B)
        for iW in range(30):
            Wl = Wlo_min + (Whi_max - Wlo_min) * iW / 30
            Wh = Wlo_min + (Whi_max - Wlo_min) * (iW + 1) / 30
            D_lo = iv_mul(C_iv, iv_const(slo * Wl * (1 + Fraction(1) / (1 - Wl / 3))))[0]
            kink_W = iv_const(2 * b2_frac * max(Fraction(0), Wh - theta - x0_frac))[1]
            phi_W_hi = iv_mul(b1_iv, iv_const(Wh))[1] + kink_W
            for m_, As0, als, Ar, alr, ANm, alNm, ANm1, alNm1 in m_specs:
                Nm_hi = 3 * ANm + iv_const(alNm * ((Wh if alNm >= 0 else Wl) - 1))[1]
                b_dir = g0[1] + phi_W_hi + phi_s + -((-(ets * Nm_hi)) // B) - D_lo
                if m_ < 5:
                    s_phi_L = 3 * As0 + iv_const(als * ((Wh if als >= 0 else Wl) - 1))[1]
                    L_hi = max(0, 3 * Ar + iv_const(alr * ((Wh if alr >= 0 else Wl) - 1))[1])
                    Nm1_hi = 3 * ANm1 + iv_const(alNm1 * ((Wh if alNm1 >= 0 else Wl) - 1))[1]
                    b_sp = (g0[1] + s_phi_L + phi_s
                            + -((-((ets - B) * L_hi)) // B)
                            + -((-(ets * -((-(rep * Nm1_hi)) // B))) // B) - D_lo)
                    val = min(b_dir, b_sp)
                else:
                    s_phi_5 = 3 * As0 + iv_const(als * ((Wh if als >= 0 else Wl) - 1))[1]
                    val = min(b_dir, g0[1] + s_phi_5 + phi_s + -((-((ets - B) * Nm_hi)) // B) - D_lo)
                if val > c2_m2_max:
                    c2_m2_max = val
                    c2_m2_at = (m_, float(slo), float(shi), float(Wl), float(Wh))
    if verbose:
        print(f"Step 6 ({time.time()-t0:.1f}s): m=1<={c2_m1_max/B:.5f}@{c2_m1_at}, m>=2<={c2_m2_max/B:.5f}@{c2_m2_at}", flush=True)

    # --- STEP 7: Case 4 (k >= 4, a + b > theta, b + c <= theta, w in [0.80, 1]) ---
    g2 = make_grid(Fraction(299, 10000), Fraction(1, 2), 110, bp_all)
    bins = []
    tot_sub2 = 0
    for i in range(len(g2) - 1):
        xl, xh = g2[i], g2[i + 1]
        _, th2, bk2, ns = adjoint_adapt(2, xl, xh, K=5, p_back=p_b, tol_frac=Fraction(1, 150), max_depth=5)
        tot_sub2 += ns
        b2v = min(th2[2], bk2[2])
        b3v = min(th2[3], bk2[3])
        b4v = min(th2[4], bk2[4])
        if xh > half:
            al_e = max(xl, half)
            cf0, th0, bk0, _ = adjoint_adapt(0, al_e, xh, K=5, p_back=p_b, tol_frac=Fraction(1, 150), max_depth=5)
            s2 = sinh2_iv((iv_const(t * al_e)[0], iv_const(t * xh)[1]))
            iR2_u = -((-(s2[1] * th0[2])) // B)
            iR2 = -((-(s2[1] * min(th0[2], bk0[2]))) // B)
            iR3 = -((-(s2[1] * min(th0[3], bk0[3]))) // B)
            iR4 = -((-(s2[1] * min(th0[4], bk0[4]))) // B)
            e2x = (exp_neg_pt(iv_const(10 * xh)[1])[0], exp_neg_pt(iv_const(10 * al_e)[0])[1])
            p0 = iv_mul((B - e2x[1], B - e2x[0]), D_bracket_frac(5 * al_e, 5 * xh))[1]
            p1_iv = iv_mul(s2, cf0[1])
            bins.append((xl, xh, b2v, b3v, b4v, iR2, iR3, iR4, p0, p1_iv[0], p1_iv[1], iR2_u))
        else:
            bins.append((xl, xh, b2v, b3v, b4v, 0, 0, 0, 0, 0, 0, 0))
    if verbose:
        print(f"Step 7a ({len(bins)} bins, {tot_sub2} T2 sub-ivs, {time.time()-t0:.1f}s)", flush=True)

    def get_W_r(r):
        if r >= 6:
            return W6_hi
        if r == 5:
            return W5_hi
        if r == 4:
            return W4_hi
        return W3_hi

    def ceil_div_frac(num, den):
        if num <= 0:
            return 0
        q = num / den
        return q.numerator // q.denominator + (1 if q.numerator % q.denominator else 0)

    def pos_2sinh_h_Iy_up_int(ali, ahi, sli, shi):
        e2a_ = (exp_neg_pt(10 * ahi)[0], exp_neg_pt(10 * ali)[1])
        pref = (B - e2a_[1], B - e2a_[0])
        e2s = (exp_neg_pt(10 * shi)[0], exp_neg_pt(10 * sli)[1])
        sp = (B - e2s[1], B - e2s[0])
        sub = (0, 0)
        q = 1
        while ali + q * sli < th_i:
            eq = (B, B) if q == 1 else (exp_neg_pt(10 * (q - 1) * shi)[0], exp_neg_pt(10 * (q - 1) * sli)[1])
            sub = iv_add(sub, iv_mul(eq, D_bracket_int(5 * (ali + q * sli), 5 * (ahi + q * shi))))
            q += 1
        return iv_mul(pref, iv_sub(D_bracket_int(5 * ali, 5 * ahi), iv_mul(sp, sub)))[1]

    def P1_lo(xl_f, xh_f, yl_f, yh_f):
        if xl_f <= 0 or yl_f <= 0 or xh_f + yh_f >= theta:
            return 0
        px = B - exp_neg_pt(iv_const(10 * xl_f)[0])[1]
        py = B - exp_neg_pt(iv_const(10 * yl_f)[0])[1]
        if px <= 0 or py <= 0:
            return 0
        dl = D_bracket_int(iv_const(5 * (xl_f + yl_f))[0], iv_const(5 * (xh_f + yh_f))[1])[0]
        if dl <= 0:
            return 0
        return (((px * py) // B) * dl) // B

    def eval_t1(rt_min, nplus, rm_lo, sml, smh, sc_hi, wLh, ali, ahi, a_p0, a_p1l, a_p1h, a_iR2, a_iR3, a_iR4, a_iR2_u, phi_tot, D_tot):
        rL = 1 + rt_min
        ewL = exp_neg(iv_const(t * (1 - wLh)))[1]
        FL_err = -((-(get_W_r(rL) * ewL)) // B)
        rm_min = max(rm_lo, rt_min - nplus)
        pa = -10**40
        if rm_min <= 0 and sml == 0:
            pa = max(pa, a_p0)
        if rm_min <= 1 and sml <= sc_hi:
            z1l, z1h = sml, min(smh, sc_hi)
            if z1l < Fraction(1, 50):
                z1hs = min(z1h, Fraction(1, 50))
                uh_ = t * z1hs
                h1_iv = (B, iv_const(1 + Fraction(1034, 1000) * uh_)[1])
                pa = max(pa, iv_mul((a_p1l, a_p1h), h1_iv)[1] + -((-(iv_const(Fraction(66, 100) * uh_)[1] * a_iR2_u)) // B))
            if z1h > Fraction(1, 50):
                z1lb = max(z1l, Fraction(1, 50))
                nz = max(1, int((z1h - z1lb) * 100))
                for iz in range(nz):
                    zl_ = z1lb + (z1h - z1lb) * iz / nz
                    zh_ = z1lb + (z1h - z1lb) * (iz + 1) / nz
                    pa = max(pa, pos_2sinh_h_Iy_up_int(ali, ahi, iv_const(zl_)[0], iv_const(zh_)[1]))
        r2m = max(2, rm_min)
        esm = exp_pos(iv_const(t * smh))[1]
        iR = a_iR4 if r2m >= 4 else (a_iR3 if r2m == 3 else a_iR2)
        pa = max(pa, -((-(iR * esm)) // B))
        return g0[1] + phi_tot + FL_err + pa - D_tot

    c4_max = 0
    c4_worst = None
    Nb = len(bins)
    bin_S_hi = [S_box_hi(b[0], b[1]) for b in bins]
    # Since every tail tag satisfies z <= c <= min(b, theta - b) <= theta/2 < x0, tail tags never hit the kink
    assert half < x0_frac
    for ia in range(Nb):
        al, ah, a_b2, a_b3, a_b4, a_iR2, a_iR3, a_iR4, a_p0, a_p1l, a_p1h, a_iR2_u = bins[ia]
        if ah <= half:
            continue
        al = max(al, half)
        sc_lo = max(Fraction(0), theta - ah)
        sc_hi = theta - al
        ali, ahi = iv_const(al)[0], iv_const(ah)[1]
        Sa_hi = bin_S_hi[ia]
        kink_ah = b2_frac * max(Fraction(0), ah - x0_frac)
        for ib in range(ia + 1):
            bl, bh, b_b2, b_b3, b_b4, *_ = bins[ib]
            if ah + bh <= theta:
                continue
            c_hi_tail = min(bh, theta - bl)
            if c_hi_tail <= 0:
                continue
            s_max_box = 1 - al - bl
            s_min_box = max(Fraction(0), w0 - ah - bh)
            if s_min_box >= s_max_box:
                continue
            Sb_hi = bin_S_hi[ib]
            kink_ab = iv_const(kink_ah + b2_frac * max(Fraction(0), bh - x0_frac))[1]
            ns = max(4, int((s_max_box - s_min_box) * 40))
            s_q = [(s_min_box + (s_max_box - s_min_box) * k / ns,
                    s_min_box + (s_max_box - s_min_box) * (k + 1) / ns) for k in range(ns)]
            while s_q:
                sl, sh = s_q.pop()
                wl = max(w0, al + bl + sl)
                wh = min(Fraction(1), ah + bh + sh)
                if wl >= wh:
                    continue
                wLl = bl + sl
                wLh = min(1 - al, bh + sh)
                D_L_old = wLl * sl / (1 - bl)
                D_L_new = sl * (bl / (1 - bl) + max(Fraction(0), wLl - c_hi_tail) / (1 - c_hi_tail))
                D_L = iv_mul(C_iv, iv_const(D_L_new if D_L_new > D_L_old else D_L_old))[0]
                np_max = 0 if c_hi_tail <= sc_lo else int(sh / sc_lo)
                phi_tot = iv_const(b1_frac * wh)[1] + kink_ab
                box_val = 0
                box_info = None
                for nplus in range(np_max + 1):
                    sp_lo = nplus * sc_lo
                    sp_hi = min(sh, nplus * c_hi_tail)
                    if sp_lo > sp_hi:
                        continue
                    nsp = 1 if (nplus == 0 or sp_hi - sp_lo <= Fraction(1, 25)) else max(2, int((sp_hi - sp_lo) * 40))
                    for isp in range(nsp):
                        spl = sp_lo + (sp_hi - sp_lo) * isp / nsp
                        sph = sp_lo + (sp_hi - sp_lo) * (isp + 1) / nsp
                        sml = max(Fraction(0), sl - sph)
                        smh = max(Fraction(0), sh - spl)
                        D_a = iv_mul(C_iv, iv_const(al * sml * (2 - al) / (1 - al)))[0]
                        D_tot = D_L + D_a
                        rm_lo = ceil_div_frac(sml, sc_hi) if sml > 0 else 0
                        r_tail = max(2, nplus + rm_lo)
                        ew_hi = exp_neg(iv_const(t * (1 - wh)))[1]
                        b_glob = g0[1] + phi_tot + -((-(get_W_r(2 + r_tail) * ew_hi)) // B) - D_tot
                        ets_hi = exp_pos(iv_const(t * sh))[1]
                        t2s = (a_b4 + b_b4) if r_tail >= 4 else ((a_b3 + b_b3) if r_tail == 3 else (a_b2 + b_b2))
                        b_t2 = g0[1] + phi_tot + -((-(t2s * ets_hi)) // B) - D_tot
                        val = min(b_glob, b_t2)
                        if val >= M_iv[0]:
                            # Split r_tail == 2 (k = 4) vs r_tail >= 3
                            best_2 = -10**40
                            if r_tail == 2 and nplus + rm_lo <= 2:
                                b2_t1 = eval_t1(2, nplus, rm_lo, sml, smh, sc_hi, wLh, ali, ahi,
                                                a_p0, a_p1l, a_p1h, a_iR2, a_iR3, a_iR4, a_iR2_u, phi_tot, D_tot)
                                best_2 = b2_t1
                                if best_2 >= M_iv[0] and wLl > theta:
                                    # Exact k = 4: {a, b, c, d}, d <= c <= b, c + d = s, b + c <= theta, all triples > theta
                                    c_min = sl / 2
                                    c_max = min(bh, theta - bl, sh)
                                    if nplus >= 1:
                                        c_min = max(c_min, sc_lo)
                                    if nplus == 0:
                                        c_max = min(c_max, sc_hi)
                                    if c_min <= c_max:
                                        nc_ = 8
                                        m4 = -10**40
                                        for ic in range(nc_):
                                            cl = c_min + (c_max - c_min) * ic / nc_
                                            ch = c_min + (c_max - c_min) * (ic + 1) / nc_
                                            dl = max(Fraction(0), sl - ch)
                                            dh = min(ch, sh - cl)
                                            if nplus == 2:
                                                dl = max(dl, sc_lo)
                                            elif nplus <= 1:
                                                dh = min(dh, sc_hi)
                                            if dl > dh or dh <= 0:
                                                continue
                                            ps = (P1_lo(bl, bh, cl, ch) + P1_lo(bl, bh, dl, dh)
                                                  + P1_lo(cl, ch, dl, dh) + P1_lo(al, ah, cl, ch)
                                                  + P1_lo(al, ah, dl, dh))
                                            da4 = 0
                                            if ah + ch <= theta and cl > 0:
                                                da4 += iv_mul(C_iv, iv_const(al * cl * (Fraction(1)/(1 - al) + Fraction(1)/(1 - cl))))[0]
                                            if ah + dh <= theta and dl > 0:
                                                da4 += iv_mul(C_iv, iv_const(al * dl * (Fraction(1)/(1 - al) + Fraction(1)/(1 - dl))))[0]
                                            fv = Sa_hi + Sb_hi + S_box_hi(cl, ch) + S_box_hi(dl, dh) - ps - D_L - max(D_a, da4)
                                            if fv > m4:
                                                m4 = fv
                                        if m4 < best_2:
                                            best_2 = m4
                                    else:
                                        best_2 = -10**40
                            rt3 = max(3, r_tail)
                            b3_t1 = eval_t1(rt3, nplus, rm_lo, sml, smh, sc_hi, wLh, ali, ahi,
                                            a_p0, a_p1l, a_p1h, a_iR2, a_iR3, a_iR4, a_iR2_u, phi_tot, D_tot)
                            b3_glob = g0[1] + phi_tot + -((-(get_W_r(2 + rt3) * ew_hi)) // B) - D_tot
                            t2s3 = (a_b4 + b_b4) if rt3 >= 4 else (a_b3 + b_b3)
                            b3_t2 = g0[1] + phi_tot + -((-(t2s3 * ets_hi)) // B) - D_tot
                            best_3 = min(b3_t1, b3_glob, b3_t2)
                            cand_v = max(best_2, best_3)
                            if cand_v < val:
                                val = cand_v
                        if val > box_val:
                            box_val = val
                            box_info = (round(float(al), 4), round(float(ah), 4), round(float(bl), 4), round(float(bh), 4),
                                        round(float(sl), 4), round(float(sh), 4), nplus, round(float(sml), 4), round(float(smh), 4),
                                        round(b_glob / B, 4), round(b_t2 / B, 4), round(val / B, 4))
                if box_val >= M_iv[0] and (sh - sl) > Fraction(1, 500):
                    smid = (sl + sh) / 2
                    s_q.append((smid, sh))
                    s_q.append((sl, smid))
                else:
                    if box_val >= M_iv[0] and verbose and diag_only:
                        print(f"  C4 fail box: {box_info}", flush=True)
                    if box_val > c4_max:
                        c4_max = box_val
                        c4_worst = box_info
    if verbose:
        print(f"Step 7 ({time.time()-t0:.1f}s): C4<={c4_max/B:.5f} at {c4_worst}", flush=True)
    if not diag_only:
        assert c2_m1_max < M_iv[0], f"Case 2 m=1 failed: {c2_m1_max/B}"
        assert c2_m2_max < M_iv[0], f"Case 2 m>=2 failed: {c2_m2_max/B}"
        assert c4_max < M_iv[0], f"Case 4 failed: {c4_max/B}"
    overall_lo = min(s_min_all, lo2_0, lo2_th, lo4_0, lo4_1, lo3_0, lo3_89a, lo3_89b, lo3_1)
    overall_hi = max(3 * s_max_all, hi2_th, hi_k3_sm, hi_w0, c1_max, c2_m1_max, c2_m2_max, c4_max)
    if not diag_only:
        assert overall_hi * ratio_target.denominator < overall_lo * ratio_target.numerator, (
            f"Ratio failed: {overall_hi/B} / {overall_lo/B} = {overall_hi/overall_lo:.6f} >= {float(ratio_target)}"
        )
    if verbose:
        print(f"DONE: [{overall_lo/B:.6f}, {overall_hi/B:.6f}], ratio <= {overall_hi/overall_lo:.6f} < {float(ratio_target):.6f} "
              f"(gap <= {1 - overall_lo/overall_hi:.6f} < {float(1 - 1/ratio_target):.6f})", flush=True)
    return overall_lo, overall_hi


def run_red():
    tests = [
        ("tighten hi_target to 3.28", dict(hi_target=Fraction(328, 100))),
        ("lower c0 by 0.01", dict(c_fracs=[Fraction(12754, 10000), Fraction(2745, 10000), Fraction(483, 10000), Fraction(-102, 10000)])),
        ("raise C to 1.05", dict(C_frac=Fraction(105, 100))),
        ("drop pair discount C=0", dict(C_frac=Fraction(0))),
    ]
    for label, kw in tests:
        try:
            run_cert(verbose=False, **kw)
            raise RuntimeError(f"RED CONTROL PASSED: {label}")
        except AssertionError as e:
            print(f"RED OK ({label}): {e}", flush=True)


if __name__ == "__main__":
    if "--red" in sys.argv:
        run_red()
    else:
        run_cert(verbose=True, diag_only=("--diag" in sys.argv))
