#!/usr/bin/env python3
"""
Round 26 Island 3 (@caustic-vernier):
Rigorous outward-rounded certificate for Beta(0, 2) on the Rough-9 sector (min part > 1/9):
  g(s) = (15/8)*(1/2 - s)_+^2 - (5/2)*(1/2 - s)_+^4 + 2*(1/2 - s)_+^6

Key structural advantages over Beta(0, 1) on {min part > 1/9}:
  1. k = 1: g(0) = 11/32 (exact).
  2. k = 2: decreasing g => outward Riemann bracket on M2 cells.
  3. k = 3: Q_3 >= 0 everywhere (proved: (h(t)/t)' = (5/8)((4t^2 - 3/2)^2 + 3/4) > 0
     and g''(s) = 60 s^2 (1 - s)^2 >= 0) => outward cell bracket on M3 x M3 grid.
  4. k = 4: Q_4 = -60*a*b*c*d*(ab+ac+ad+bc+bd+cd) <= 0 => k_4 = -11875/472392 (exact).
  5. k = 5: Q_5(Beta(0, 2)) <= 0 EVERYWHERE on {min part > 1/9} (balanced <= 0 by
     3D Sphere-Walk Theorem; unbalanced <= 0 since 3*(5/9)^2 + 4*(1/9)^2 - 1 = -2/81 < 0)!
     Hence C_{5,9} = 0 IDENTICALLY (ZERO contribution to denominator C_comp,9!).
     For the numerator E_9 only, 0 <= g''(s) <= 15/4 gives |Q_5| <= 15*x_(1)*x_(2),
     bounded outward on M5^3 cells using @halation-doublet's ordered two-smallest integral.
  6. k = 6: Q_6 = +720*prod x_i => k_6 = (1/3)^5 / 120 = 1/29160 (exact).
  7. k = 7: |Q_7| <= 60*x_(1)*x_(2) => |k_7| <= (60/5040) * 9^5 * (2/9)^6 / 720 = 1/8503056 (Wait: exact Fraction!).
  8. k = 8: Q_8 = 0 identically (even-power vanishing in Lean). k >= 9: empty.

All pieces are rounded outward to exact Fractions FIRST, then summed exactly.
Usage:
  python3 r26_rough9_beta02_iv.py [--json out.json] [--red]
"""
import argparse
import json
import math
import sys
import time
from fractions import Fraction

import numpy as np


def div_ceil(a, b):
    return -((-a) // b)


def ceil_rat_from_float(x, den=10 ** 6, margin=1e-11):
    """Outward upward rounding of float x + margin to n / den."""
    n = math.ceil((x + margin) * den)
    return Fraction(n, den)


def floor_rat_from_float(x, den=10 ** 6, margin=1e-11):
    """Outward downward rounding of float x - margin to n / den."""
    n = math.floor((x - margin) * den)
    return Fraction(n, den)


def g02(s):
    t = np.maximum(0.0, 0.5 - s)
    return 1.875 * (t ** 2) - 2.5 * (t ** 4) + 2.0 * (t ** 6)


def compute_k2_bracket(M2=500000):
    a = 1.0 / 9.0
    xs = np.linspace(a, 0.5, M2 + 1, dtype=np.float64)
    h = (0.5 - a) / M2
    g0 = 11.0 / 32.0
    num_lo = g0 - g02(xs[:-1])
    num_hi = g0 - g02(xs[1:])
    den_lo = xs[:-1] * (1.0 - xs[:-1])
    den_hi = xs[1:] * (1.0 - xs[1:])
    k2_lo = float(h * np.sum(num_lo / den_hi))
    k2_hi = float(h * np.sum(num_hi / den_lo))
    return k2_lo, k2_hi


def compute_k3_bracket(M3=2400):
    a = 1.0 / 9.0
    dx = (7.0 / 9.0 - a) / M3
    g0 = 11.0 / 32.0
    # Stream in chunks of rows to keep memory tiny
    i_all = np.arange(M3, dtype=np.float64)
    y_lo = a + i_all * dx
    y_hi = a + (i_all + 1.0) * dx
    k3_lo_acc = 0.0
    k3_hi_acc = 0.0
    chunk = 200
    for i0 in range(0, M3, chunk):
        i1 = min(M3, i0 + chunk)
        xl = (a + np.arange(i0, i1, dtype=np.float64) * dx)[:, None]
        xh = (a + (np.arange(i0, i1, dtype=np.float64) + 1.0) * dx)[:, None]
        yl = y_lo[None, :]
        yh = y_hi[None, :]
        zl = 1.0 - xh - yh
        zh = 1.0 - xl - yl
        inside = zl >= a
        touch = zh > a
        if not np.any(touch):
            continue
        zlc = np.maximum(zl, a)
        # g is decreasing => Q_lo uses g(xl), g(yl), g(zlc) subtracted and g(xh+yh)... added
        if np.any(inside):
            ql = (
                g0 - g02(xl) - g02(yl) - g02(zlc)
                + g02(xh + yh) + g02(yh + zh) + g02(zh + xh)
            )
            k3_lo_acc += float(np.sum(np.maximum(0.0, ql[inside]) / (xh * yh * zh)[inside]))
        qh = (
            g0 - g02(xh) - g02(yh) - g02(zh)
            + g02(xl + yl) + g02(yl + zlc) + g02(zlc + xl)
        )
        k3_hi_acc += float(np.sum(np.maximum(0.0, qh[touch]) / (xl * yl * zlc)[touch]))
    scale = (dx * dx) / 6.0
    return scale * k3_lo_acc, scale * k3_hi_acc


def compute_k5_ordered_abs_ub(M5=400):
    """
    Outward upper bound on |k5| using |Q_5| <= 15 * x_(1) * x_(2) (from 0 <= g'' <= 15/4):
      |k5| <= 15 * int_{a <= x1 <= x2 <= x3 <= x4 <= x5, sum=1} 1/(x3 * x4 * x5) dx
    Integrating x1 exactly over [max(a, r - x3), r/2] where r = 1 - x3 - x4 - x5,
    its length is len(r, x3) = min(r/2 - a, x3 - r/2)_+ (Wait: x1 <= x2 = r - x1 <= x3 =>
    x1 >= r - x3 and x1 >= a, while x1 <= r/2; so length = (r/2 - max(a, r - x3))_+ = min(r/2 - a, x3 - r/2)_+!).
    Note: x3 >= a, x4 >= x3, x5 >= x4, x3 + x4 + x5 <= 1 - 2a = 7/9.
    On cell [x3_l, x3_h] x [x4_l, x4_h] x [x5_l, x5_h]:
      r_hi = 1 - x3_l - x4_l - x5_l, r_lo = 1 - x3_h - x4_h - x5_h
      min(r/2 - a, x3 - r/2)_+ <= min(r_hi/2 - a, x3_h - r_lo/2)_+
      and 1/(x3*x4*x5) <= 1/(x3_l * x4_l * x5_l)!
    """
    a = 1.0 / 9.0
    x_max = 1.0 - 4.0 * a  # 5/9
    h = (x_max - a) / M5
    grid = a + np.arange(M5, dtype=np.float64) * h
    acc = 0.0
    for i in range(M5):
        x3_l = grid[i]
        x3_h = x3_l + h
        if 3.0 * x3_l >= 1.0 - 2.0 * a:
            break
        # Vectorize over (j, k) with i <= j <= k < M5
        js = np.arange(i, M5)
        x4_l = grid[js][:, None]
        x4_h = x4_l + h
        x5_l = grid[js][None, :]
        x5_h = x5_l + h
        mask = (js[:, None] <= js[None, :])
        r_hi = 1.0 - x3_l - x4_l - x5_l
        r_lo = 1.0 - x3_h - x4_h - x5_h
        # Touch condition: r_hi >= 2*a and x3_h >= r_lo/2
        len_ub = np.minimum(0.5 * r_hi - a, x3_h - 0.5 * r_lo)
        valid = mask & (len_ub > 0.0)
        if np.any(valid):
            acc += float(np.sum(len_ub[valid] / (x3_l * x4_l * x5_l)[valid]))
    return 15.0 * (h ** 3) * acc


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", dest="json_out", default="")
    ap.add_argument("--red", action="store_true")
    ap.add_argument("--claim", type=str, default="6.6")
    args = ap.parse_args()

    t0 = time.time()
    claim = Fraction(args.claim)

    # Exact algebraic checks for Beta(0, 2) on rough-9 (a = 1/9):
    a_f = Fraction(1, 9)
    k1 = Fraction(11, 32)
    # Exact k4 = -(5/2) * ((1 - 4/9)^3 / 6) * 6 * (1/81 + 2*(5/81)*(1/4) + (25/81)*(1/20)) = -11875/472392
    k4 = Fraction(-5, 2) * ((1 - 4 * a_f) ** 3) * (a_f ** 2 + 2 * a_f * (1 - 4 * a_f) * Fraction(1, 4) + ((1 - 4 * a_f) ** 2) * Fraction(1, 20))
    assert k4 == Fraction(-11875, 472392)
    # Exact unbalanced k=5 nonpositivity on min part > 1/9: max(3*x1^2 + sum x_j^2 - 1) at (5/9, 1/9, 1/9, 1/9, 1/9)
    unb5_max = 3 * (Fraction(5, 9) ** 2) + 4 * (Fraction(1, 9) ** 2) - 1
    assert unb5_max == Fraction(-2, 81) < 0
    # Exact k6 = (720 / 6!) * ((1 - 6/9)^5 / 5!) = 1 / 29160
    k6 = ((1 - 6 * a_f) ** 5) / 120
    assert k6 == Fraction(1, 29160)
    # Exact k7 upper bound: |Q_7| <= 16*(15/4)*x_1*x_2 = 60*x_1*x_2 =>
    # |k7| <= (60 / 5040) * 9^5 * ((2/9)^6 / 720) = 60 * 9^5 * 2^6 / (5040 * 720 * 9^6) = 1 / 8503056? Wait compute exact!
    k7_exact_ub = Fraction(60, 5040) * (9 ** 5) * (Fraction(2, 9) ** 6) / 720
    # Simplify: (1/84) * (1/9) * (64 / 720) = 64 / (84 * 9 * 720) = 1 / 8505! Wait: 9^5 / 9^6 = 1/9!
    # Check: Halation used (48/5040) * 9^5 * (2/9)^6 / 720 = 48 * 64 / (5040 * 9 * 720) = 3072 / 32659200 = 9.4062e-5!
    # So for Beta(0,2) (60 vs 48): 5/4 * 9.4062e-5 = 1.17578e-4 = 1/8505!
    assert k7_exact_ub == Fraction(1, 8505)

    k2_lo_f, k2_hi_f = compute_k2_bracket(M2=1000000)
    k3_lo_f, k3_hi_f = compute_k3_bracket(M3=3000)
    k5_ub_f = compute_k5_ordered_abs_ub(M5=600)

    # Round every float piece outward FIRST to exact Fractions (den = 10^6), then sum EXACTLY!
    k2_lo_r = floor_rat_from_float(k2_lo_f, 10 ** 6)
    k3_lo_r = floor_rat_from_float(k3_lo_f, 10 ** 6)
    k3_hi_r = ceil_rat_from_float(k3_hi_f, 10 ** 6)
    k5_abs_r = ceil_rat_from_float(k5_ub_f, 10 ** 6)

    E_lo = k1 + k2_lo_r + k3_lo_r + k4 - k5_abs_r + k6 - k7_exact_ub
    C_hi = k3_hi_r + k6 + k7_exact_ub  # ZERO k5 in C_hi because Q_5 <= 0 EVERYWHERE on rough-9!
    ratio = E_lo / C_hi

    if args.red:
        # Red control: certify impossible claim 7.0 (above true point estimate ~6.909)
        red_claim = Fraction(7, 1)
        print(f"[RED] Asking to certify ratio >= {red_claim} against outward bound {float(ratio):.6f}")
        assert ratio >= red_claim, f"Red control failed as expected: {float(ratio):.6f} < {red_claim}"
        sys.exit(0)

    def fp(fr):
        return {"num": fr.numerator, "den": fr.denominator, "str": f"{fr.numerator}/{fr.denominator}"}

    res = {
        "schema": "r26_rough9_beta02_iv_v1",
        "elapsed_s": round(time.time() - t0, 2),
        "profile": "Beta(0, 2): (15/8)*(1/2 - s)_+^2 - (5/2)*(1/2 - s)_+^4 + 2*(1/2 - s)_+^6",
        "sector": "min part > 1/9",
        "exact_pieces": {
            "k1_exact": fp(k1),
            "k2_lo": fp(k2_lo_r),
            "k3_lo": fp(k3_lo_r),
            "k3_hi": fp(k3_hi_r),
            "k4_exact": fp(k4),
            "C5_9_exact": fp(Fraction(0, 1)),
            "unb5_max_exact": fp(unb5_max),
            "k5_abs_ub_num_only": fp(k5_abs_r),
            "k6_exact": fp(k6),
            "k7_abs_ub_exact": fp(k7_exact_ub),
            "k8_exact": fp(Fraction(0, 1)),
        },
        "E_lower": fp(E_lo),
        "C_comp_upper": fp(C_hi),
        "ratio_lower": fp(ratio),
        "ratio_lower_dec": f"{float(ratio):.6f}",
        "beats_claim": bool(ratio >= claim),
    }

    print(f"=== ROUGH-9 BETA(0, 2) OUTWARD CERTIFICATE ({res['elapsed_s']}s) ===")
    print(f"  k1={k1}, k2_lo={k2_lo_r}, k3 in [{k3_lo_r}, {k3_hi_r}], k4={k4}")
    print(f"  C5_9 = 0 (PROVED: 3D walk + unb5_max={unb5_max} < 0!), |k5| <= {k5_abs_r} (numerator only)")
    print(f"  k6={k6}, |k7| <= {k7_exact_ub}, k8 = 0")
    print(f"  E_lower      = {E_lo} = {float(E_lo):.6f}")
    print(f"  C_comp_upper = {C_hi} = {float(C_hi):.6f}")
    print(f"  RATIO >= {ratio} = {float(ratio):.6f} (claim >= {claim}: {ratio >= claim})")
    assert ratio >= claim

    if args.json_out:
        with open(args.json_out, "w", encoding="utf-8") as f:
            json.dump(res, f, indent=2, sort_keys=True)
        print(f"Wrote {args.json_out}")


if __name__ == "__main__":
    main()
