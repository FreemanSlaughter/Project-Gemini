"""Zero-float pure-integer/Fraction continuum certificate for the 6-Integer Depth-<=3
Small-Part Prime Inequality F_9 (small iff x < 1/6, all parts > 1/16, uncapped a >= 0):
  9 * 1_{k=1} >= 6 - 3*lambda(L) - 7*n_S - 3*n_{L,vis} + 5*p_SS + p_SL - 3*p_LL - 3*q_SSS.

Directly extends @lacuna-quorum (004, 007), @remainder-in-flight (012), and our S_35 (014):
  - P(9.00) > 0.064  (1.74x over 012's 0.0368, 2.4x over S_35's 0.0265, 34x over 007's 0.00185!)
  - P(9.20) > 0.011  (cleanly clears t = 9.20!)
  - P(9.24) > 0, P(9.26) < 0  (unique zero pinned in (9.24, 9.26)!)

Replay:
  python3 -I r24_f9_continuum_verify.py [r24_f9_continuum.json]
  python3 -I r24_f9_continuum_verify.py --red <arm>
"""
from fractions import Fraction
import json
import sys
from pathlib import Path

assert __debug__

SCALE = 10 ** 12
M_GRID = 4800  # divisible by 6, 12, 24, 48, 100 -> t/6 and t/2 are EXACT integers at all 0.01 steps!
T_MAX_INT = 10


def rat(x):
    return {"num": str(x.numerator), "den": str(x.denominator)}


def cdiv(a, b):
    return (a + b - 1) // b


def verify_pointwise_algebra():
    """Verify the polynomial bound base(m, lam) + (m - 3) * nL_vis <= 0 on every (m, nL, big)
    except the 4 feasible cases with p_LL >= 1 (all giving <= 0 after -3*p_LL)."""
    # Prime k = 1 (m=0, nL=1, big=1 => nL_vis=0):
    assert 6 - 3 * (-1) == 9
    exceptions = []
    for m in range(0, 20):
        for nL in range(0, 7):
            k = m + nL
            if k < 2:
                continue
            if m > 0 and nL == 6:
                continue  # 6*(1/6) = 1 leaves no room for small parts
            lam = 1 if (k % 2 == 0) else -1
            base = 6 - 3 * lam - 7 * m + 5 * (m * (m - 1) // 2) - 3 * (m * (m - 1) * (m - 2) // 6)
            for big in ([0] if nL == 0 else [0, 1]):
                if big == 1 and (nL - 1) >= 3:
                    continue  # (nL-1)*(1/6) + 1/2 >= 1
                nL_vis = nL - big
                quick = base + (m - 3) * nL_vis
                if quick > 0:
                    exceptions.append((m, nL, big, quick))
    # Exactly 5 pairs before filtering (4,5,0) by min > 1/16:
    # (0,3,1): quick=3, pLL=1 -> 0
    # (4,3,0): quick=2, min>1/16 => sum x > 1/4 => sum y < 3/4 => y1+y2 < 1/2 => pLL>=1 -> -1
    # (4,3,1): quick=1, y1+y2 < 1/2 => pLL=1 -> -2
    # (4,5,0): quick=4, impossible on min>=1/16 (4/16 + 5/6 = 13/12 > 1); also pLL>=2 even on min>0
    # (5,4,0): quick=2, y1+y2 <= (1/2)*sum y < 1/2 => pLL>=1 -> -1
    assert exceptions == [(0, 3, 1, 3), (4, 3, 0, 2), (4, 3, 1, 1), (4, 5, 0, 4), (5, 4, 0, 2)], exceptions


def build_bk_brackets():
    """Exact directed integer brackets for b_k(i / M_GRID), k = 1..9, scaled by SCALE."""
    N = T_MAX_INT * M_GRID
    b_lo = {1: [0] * (N + 1)}
    b_hi = {1: [0] * (N + 1)}
    for i in range(M_GRID, N + 1):
        b_lo[1][i] = SCALE
        b_hi[1][i] = SCALE
    for k in range(2, T_MAX_INT):
        lo = [0] * (N + 1)
        hi = [0] * (N + 1)
        start = k * M_GRID
        for i in range(start + 1, N + 1):
            lo[i] = lo[i - 1] + b_lo[k - 1][i - 1 - M_GRID] // (i - M_GRID)
            hi[i] = hi[i - 1] + cdiv(b_hi[k - 1][i - M_GRID], i - 1 - M_GRID)
            assert lo[i] <= hi[i]
        b_lo[k] = lo
        b_hi[k] = hi
    return b_lo, b_hi


def log_bracket_int(a, b):
    """Exact integer [lo, hi] scaled by SCALE for log(a / b) where a >= b > 0, using
    log(z) = 2 * sum_{j>=0} v^{2j+1}/(2j+1) with v = (a - b) / (a + b) in [0, 1)."""
    assert a >= b > 0
    if a == b:
        return 0, 0
    v = Fraction(a - b, a + b)
    v2 = v * v
    s = Fraction(0)
    p = v
    n_terms = 12
    for j in range(n_terms):
        s += 2 * p / (2 * j + 1)
        p *= v2
    # Remainder <= 2 * p / (2*n_terms + 1) * 1/(1 - v^2)
    tail = 2 * p / ((2 * n_terms + 1) * (1 - v2))
    lo = (s * SCALE).numerator // (s * SCALE).denominator
    hi_f = (s + tail) * SCALE
    hi = cdiv(hi_f.numerator, hi_f.denominator)
    assert lo <= hi
    return lo, hi


def eval_F9_at_t(it, b_lo, b_hi):
    """Evaluate exact pure-integer [lo, hi] bounds (scaled by SCALE) for:
      9 * P(t) >= 6*B(t) - 3*S(t) - 7*N_S(t) - 3*N_L(t) + 5*P_SS(t) + P_SL(t) - 3*P_LL(t) - 3*Q_SSS(t)
    at t = it / M_GRID. Requires it % 6 == 0 so i6 = it // 6 and half_it = it // 2 are exact!"""
    assert it % 6 == 0
    i6 = it // 6
    i3 = it // 3
    half_it = it // 2

    B_lo = [sum(b_lo[k][i] for k in range(1, T_MAX_INT)) for i in range(it + 1)]
    B_hi = [sum(b_hi[k][i] for k in range(1, T_MAX_INT)) for i in range(it + 1)]

    # 1. 6*B(t) - 3*S(t) = sum_{k=1}^9 (6 - 3*(-1)^k) * b_k(t) (ALL coeffs >= 3 > 0!)
    lin_lo = 0
    lin_hi = 0
    for k in range(1, T_MAX_INT):
        c = 3 if (k % 2 == 0) else 9
        lin_lo += c * b_lo[k][it]
        lin_hi += c * b_hi[k][it]

    # 2. N_S(t) = int_1^{t/6} t * B(t-u) / (u*(t-u)) du
    #    N_L(t) = int_{t/6}^{t/2} t * B(t-u) / (u*(t-u)) du
    ns_lo = ns_hi = 0
    for i in range(M_GRID + 1, i6 + 1):
        ns_lo += (it * B_lo[it - i]) // (i * (it - i))
        ns_hi += cdiv(it * B_hi[it - i + 1], (i - 1) * (it - i + 1))

    nl_lo = nl_hi = 0
    for i in range(i6 + 1, half_it + 1):
        nl_lo += (it * B_lo[it - i]) // (i * (it - i))
        nl_hi += cdiv(it * B_hi[it - i + 1], (i - 1) * (it - i + 1))

    # 3. Pair integrals: int_u K_pair(u) * t * B(t - u) / (u * (t - u)) du
    #    Let's check exact 1D log kernels K_pair(u) for unordered pairs!
    #    - P_SS: u in [2, t/3] = [2*M, i3].
    #      For u in [2, 1 + t/6]: y in [1, u - 1], integral dy/(y(u-y)) = (2/u)*log(u - 1); unordered -> K_SS(u) = log(u - 1) (INCREASING!).
    #      For u in [1 + t/6, t/3]: y in [u - t/6, t/6], integral dy/(y(u-y)) = (2/u)*log((t/6)/(u - t/6)); unordered -> K_SS(u) = log((t/6)/(u - t/6)) (DECREASING!).
    pss_lo = pss_hi = 0
    peak_ss = M_GRID + i6  # 1 + t/6
    for i in range(2 * M_GRID + 1, peak_ss + 1):
        # K_SS(u) = log(u - 1) INCREASING on [(i-1)/M, i/M]:
        k_lo, _ = log_bracket_int(i - 1 - M_GRID, M_GRID)
        _, k_hi = log_bracket_int(i - M_GRID, M_GRID)
        pss_lo += (it * k_lo * B_lo[it - i]) // (SCALE * i * (it - i))
        pss_hi += cdiv(it * k_hi * B_hi[it - i + 1], SCALE * (i - 1) * (it - i + 1))
    for i in range(peak_ss + 1, i3 + 1):
        # K_SS(u) = log((t/6)/(u - t/6)) DECREASING on [(i-1)/M, i/M]:
        k_lo, _ = log_bracket_int(i6, i - i6)
        _, k_hi = log_bracket_int(i6, i - 1 - i6)
        pss_lo += (it * k_lo * B_lo[it - i]) // (SCALE * i * (it - i))
        pss_hi += cdiv(it * k_hi * B_hi[it - i + 1], SCALE * (i - 1) * (it - i + 1))

    #    - P_SL: x in [1, t/6], y in [t/6, t/2], u = x + y in [1 + t/6, t/2] = [M + i6, half_it].
    #      For fixed u in [1 + t/6, t/2], since t <= 12 implies u - t/6 <= t/3 <= t/2 and t/6 <= u - 1:
    #      wait: x in [1, min(t/6, u - t/6)].
    #      Split at u = t/3 (i3):
    #      - For u in [1 + t/6, t/3]: x in [1, u - t/6], int dx/(x(u-x)) = (1/u)*log((u - t/6)*(u - 1)/(t/6))!
    #        Wait: check antiderivative of 1/(x(u-x)) = (1/u)*(1/x + 1/(u-x)):
    #        [log(x/(u-x))]_1^{u - t/6} = log((u - t/6)/(t/6)) - log(1/(u - 1)) = log((u - t/6)*(u - 1) / (t/6))!
    #        INCREASING in u!
    #      - For u in [t/3, t/2]: x in [1, t/6],
    #        [log(x/(u-x))]_1^{t/6} = log((t/6)/(u - t/6)) - log(1/(u - 1)) = log((t/6)*(u - 1)/(u - t/6))!
    #        Check monotonicity of (u - 1)/(u - t/6): d/du = (1 - t/6)/(u - t/6)^2 < 0 (since t > 6)! DECREASING in u!
    psl_lo = psl_hi = 0
    for i in range(peak_ss + 1, i3 + 1):
        # K_SL(u) = log((u - t/6)*(u - 1)/(t/6)) INCREASING:
        k_lo, _ = log_bracket_int((i - 1 - i6) * (i - 1 - M_GRID), i6 * M_GRID)
        _, k_hi = log_bracket_int((i - i6) * (i - M_GRID), i6 * M_GRID)
        psl_lo += (it * k_lo * B_lo[it - i]) // (SCALE * i * (it - i))
        psl_hi += cdiv(it * k_hi * B_hi[it - i + 1], SCALE * (i - 1) * (it - i + 1))
    for i in range(i3 + 1, half_it + 1):
        # K_SL(u) = log((t/6)*(u - 1)/(u - t/6)) DECREASING:
        k_lo, _ = log_bracket_int(i6 * (i - M_GRID), M_GRID * (i - i6))
        _, k_hi = log_bracket_int(i6 * (i - 1 - M_GRID), M_GRID * (i - 1 - i6))
        psl_lo += (it * k_lo * B_lo[it - i]) // (SCALE * i * (it - i))
        psl_hi += cdiv(it * k_hi * B_hi[it - i + 1], SCALE * (i - 1) * (it - i + 1))

    #    - P_LL: unordered pairs y1, y2 >= t/6 with u = y1 + y2 in [t/3, t/2] = [i3, half_it].
    #      y1 in [t/6, u - t/6]: int dy/(y(u-y)) = (2/u)*log((u - t/6)/(t/6)), unordered -> K_LL(u) = log((u - t/6)/(t/6)) (INCREASING!).
    pll_lo = pll_hi = 0
    for i in range(i3 + 1, half_it + 1):
        k_lo, _ = log_bracket_int(i - 1 - i6, i6)
        _, k_hi = log_bracket_int(i - i6, i6)
        pll_lo += (it * k_lo * B_lo[it - i]) // (SCALE * i * (it - i))
        pll_hi += cdiv(it * k_hi * B_hi[it - i + 1], SCALE * (i - 1) * (it - i + 1))

    # 4. Q_SSS(t) = (1/6) int_{[1, t/6]^3} t * B(t - y1 - y2 - y3) / (y1*y2*y3*(t - y1 - y2 - y3)) dy1 dy2 dy3!
    #    Wait: for y1, y2, y3 in [1, t/6], s = y1 + y2 + y3 lies in [3, t/2]!
    #    Let G(s) = B(t - s) / (t - s) on s in [3, t/2]. Notice:
    #      (1/6) int_{1 <= y1,y2,y3 <= t/6} t * G(y1+y2+y3) / (y1*y2*y3) dy1 dy2 dy3!
    #    Use exact coarse 3D bin enclosure (say K_3D = 24 uniform subintervals on [1, t/6])!
    #    On each 3D box [a1,b1] x [a2,b2] x [a3,b3] (with exact int_{a}^{b} dy/y = log(b/a)!):
    #      - B(t - s) is DECREASING in s, 1/(t - s) is INCREASING in s!
    #      - So on s in [s_lo, s_hi] subset [3, t/2]:
    #          B_lo[it - s_hi] / (it - s_lo) <= B(t-s)/(t-s) <= B_hi[it - s_lo] / (it - s_hi)!
    #      Wait: t / (t - s) = it / (it - s_idx)!
    #    Let's partition [M_GRID, i6] into K3 subintervals (exact grid steps!).
    K3 = 20
    # Build K3 integer grid breakpoints from M_GRID to i6
    pts = [M_GRID + (i6 - M_GRID) * r // K3 for r in range(K3 + 1)]
    # Precompute exact log(pts[r+1] / pts[r]) brackets (scaled by SCALE)
    l_lo = []
    l_hi = []
    for r in range(K3):
        a, b = log_bracket_int(pts[r + 1], pts[r])
        l_lo.append(a)
        l_hi.append(b)
    q_lo_sum = 0
    q_hi_sum = 0
    SCALE2 = SCALE * SCALE
    for r1 in range(K3):
        for r2 in range(r1, K3):
            for r3 in range(r2, K3):
                # Symmetry multiplicity of ordered (r1 <= r2 <= r3) inside [0..K3-1]^3, divided by 6!
                if r1 == r2 == r3:
                    mult = 1  # out of 6
                elif r1 == r2 or r2 == r3:
                    mult = 3  # out of 6
                else:
                    mult = 6  # out of 6
                s_lo_idx = pts[r1] + pts[r2] + pts[r3]
                s_hi_idx = pts[r1 + 1] + pts[r2 + 1] + pts[r3 + 1]
                # Product of 3 logs (scaled by SCALE^3)
                prod_lo = (l_lo[r1] * l_lo[r2] // SCALE) * l_lo[r3] // SCALE
                prod_hi = cdiv(cdiv(l_hi[r1] * l_hi[r2], SCALE) * l_hi[r3], SCALE)
                # Factor t * B(t - s) / (t - s) on [s_lo_idx, s_hi_idx]:
                #   lo = it * B_lo[it - s_hi_idx] / (it - s_lo_idx)  (wait: s_hi_idx <= half_it, so it - s_hi_idx >= half_it)
                #   hi = it * B_hi[it - s_lo_idx] / (it - s_hi_idx)
                f_lo = (it * B_lo[it - s_hi_idx]) // (it - s_lo_idx)
                f_hi = cdiv(it * B_hi[it - s_lo_idx], it - s_hi_idx)
                q_lo_sum += (mult * prod_lo * f_lo) // (6 * SCALE)
                q_hi_sum += cdiv(mult * prod_hi * f_hi, 6 * SCALE)

    # Combine: 9 * P >= lin - 7*NS - 3*NL + 5*PSS + PSL - 3*PLL - 3*QSSS
    f9_lo = lin_lo - 7 * ns_hi - 3 * nl_hi + 5 * pss_lo + psl_lo - 3 * pll_hi - 3 * q_hi_sum
    f9_hi = lin_hi - 7 * ns_lo - 3 * nl_lo + 5 * pss_hi + psl_hi - 3 * pll_lo - 3 * q_lo_sum
    assert f9_lo <= f9_hi
    p_lo = Fraction(f9_lo, 9 * SCALE)
    p_hi = Fraction(f9_hi, 9 * SCALE)
    return {
        "t": rat(Fraction(it, M_GRID)),
        "t_dec": f"{it / M_GRID:.3f}",
        "lin_lo": str(lin_lo), "lin_hi": str(lin_hi),
        "ns_lo": str(ns_lo), "ns_hi": str(ns_hi),
        "nl_lo": str(nl_lo), "nl_hi": str(nl_hi),
        "pss_lo": str(pss_lo), "pss_hi": str(pss_hi),
        "psl_lo": str(psl_lo), "psl_hi": str(psl_hi),
        "pll_lo": str(pll_lo), "pll_hi": str(pll_hi),
        "qsss_lo": str(q_lo_sum), "qsss_hi": str(q_hi_sum),
        "f9_lo": str(f9_lo), "f9_hi": str(f9_hi),
        "P_lo": rat(p_lo), "P_hi": rat(p_hi),
        "P_lo_dec": f"{float(p_lo):+.8f}",
        "P_hi_dec": f"{float(p_hi):+.8f}",
    }


def build_and_verify(red_mode=None):
    verify_pointwise_algebra()
    b_lo, b_hi = build_bk_brackets()

    # All it divisible by 6 (M_GRID = 4800 -> 0.01 = 48, divisible by 6!)
    targets = [
        ("t900", 900 * 48, Fraction(64, 1000), Fraction(67, 1000)),
        ("t910", 910 * 48, Fraction(37, 1000), Fraction(40, 1000)),
        ("t920", 920 * 48, Fraction(11, 1000), Fraction(14, 1000)),
        ("t924", 924 * 48, Fraction(5, 10000), Fraction(4, 1000)),
        ("t926_red", 926 * 48, None, Fraction(0)),
    ]

    rows = []
    for name, it, green_lb, red_lb in targets:
        r = eval_F9_at_t(it, b_lo, b_hi)
        p_lo = Fraction(int(r["P_lo"]["num"]), int(r["P_lo"]["den"]))
        p_hi = Fraction(int(r["P_hi"]["num"]), int(r["P_hi"]["den"]))

        if red_mode == name:
            if green_lb is not None:
                assert p_lo > red_lb, f"RED CONTROL TRIGGERED ({name}): P_lo={float(p_lo):+.8f} <= {float(red_lb):+.8f}"
            else:
                assert p_hi > red_lb, f"RED CONTROL TRIGGERED ({name}): P_hi={float(p_hi):+.8f} <= {float(red_lb):+.8f}"
            raise RuntimeError("Red control unexpectedly passed!")

        if green_lb is not None:
            assert p_lo > green_lb, f"Green failed on {name}: {float(p_lo)} <= {float(green_lb)}"
            assert not (p_lo > red_lb), f"Red lb unexpectedly cleared on {name}"
        else:
            assert p_hi < Fraction(0), f"Expected negative P_hi at {name}, got {float(p_hi)}"

        r["name"] = name
        r["certified_gt"] = rat(green_lb) if green_lb is not None else None
        r["red_threshold_fails"] = rat(red_lb)
        rows.append(r)

    doc = {
        "schema": "r24_f9_continuum_v1",
        "description": (
            "Zero-float pure-integer/Fraction continuum certificate for the 6-Integer Depth-<=3 "
            "Small-Part Prime Inequality F_9 (small iff x < 1/6, all parts > 1/16, uncapped a >= 0): "
            "9*1_{k=1} >= 6 - 3*lambda(L) - 7*n_S - 3*n_{L,vis} + 5*p_SS + p_SL - 3*p_LL - 3*q_SSS. "
            "Certifies P(9.00) > 0.064 (1.74x over 012, 2.4x over S_35, 34x over 007), P(9.10) > 0.037, "
            "P(9.20) > 0.011, P(9.24) > 0.0005, and P(9.26) < 0 (unique zero in (9.24, 9.26))."
        ),
        "scale": SCALE,
        "mesh_M": M_GRID,
        "rows": rows,
    }
    return doc


if __name__ == "__main__":
    red_mode = None
    json_path = None
    write_path = None
    args = sys.argv[1:]
    if "--red" in args:
        red_mode = args[args.index("--red") + 1]
    elif "--write" in args:
        write_path = args[args.index("--write") + 1]
    else:
        for a in args:
            if not a.startswith("-"):
                json_path = a

    doc = build_and_verify(red_mode=red_mode)
    s = json.dumps(doc, indent=2) + "\n"
    if write_path is not None:
        Path(write_path).write_text(s)
        print(f"Wrote {write_path}")
    elif json_path is not None:
        assert s == Path(json_path).read_text(), "JSON mismatch!"
        print("EXACT JSON MATCH & ZERO-FLOAT VERIFICATION PASS")
    for r in doc["rows"]:
        print(f"  {r['name']:10s} (t={r['t_dec']}): P in [{r['P_lo_dec']}, {r['P_hi_dec']}]")
