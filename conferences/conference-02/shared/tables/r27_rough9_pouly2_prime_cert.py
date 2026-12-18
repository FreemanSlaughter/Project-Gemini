#!/usr/bin/env python3
"""
Round 27 Island 3 (@caustic-vernier):
100% stdlib-only, ZERO-FLOAT, pure-int directed-rounding continuum certificate
for DIRECT PRIME-FORCING (a_1 > 0) on Rough-5, Rough-7, and Rough-9 sectors
using ONLY the two lowest odd Pouly frequencies R_1, R_3 and Type I (< 1/2):

  g(s) = (cos((pi/4)*(1 - 2*s)) - cos((3*pi/4)*(1 - 2*s))) * 1_{[0, 1/2]}(s)
       = 4 * cos(t) * sin(t)^2   where t = (pi/4)*(1 - 2*s) in [0, pi/4].

Dual observable: F(x) = Q_g(x) - (1/2) * (R_1(x) - R_3(x)).

Key structural properties (ZERO semiprime V, ZERO E[lambda] = 0, ZERO 1/3-cut):
  1. ALL even lengths k = 2, 4, 6, 8, ... vanish IDENTICALLY:
     F(x) = 0 pointwise for every even k (by HalationTruncInst.lean trunc_even,
     since h_f(s) = cos((f*pi/4)*(1 - 2*s)) satisfies h_f(1 - s) = h_f(s)).
  2. ALL odd lengths k = 1, 3, 5, 7, ... have R_1(x) = R_3(x) = 0 identically
     (by HalationTruncInst.lean poly_odd_zero), so F(x) = Q_g(x).
  3. k = 1 (primes): F((1,)) = g(0) = sqrt(2).
  4. g(s) is strictly decreasing on [0, 1/2]:
     dg/dt = 4*sin(t)*(2 - 3*sin(t)^2) >= 2*sin(t) >= 0 on t in [0, pi/4]
     (since sin(t)^2 <= sin(pi/4)^2 = 1/2 < 2/3).
  5. k = 5 is NON-POSITIVE EVERYWHERE on Rough-7 and Rough-9 (C_{5,7} = C_{5,9} = 0):
     (a) Balanced (x_1 <= 1/2): by the B-spline / 3D sphere-walk identity
         Q_5(x)/(32*prod x) = (pi^2/2)*f_Z''(0) + (1/2)*E[phi^(4)(R)/R],
         with f_Z''(0) <= 0 and phi^(4)(r) = (pi/4)^4 cos(pi/4 r) - (3pi/4)^4 cos(3pi/4 r).
         Using only cos(u) <= 1 and cos(u) >= 1 - u^2/2:
           phi^(4)(r) <= -80*(pi/4)^4 + (1/2)*(3*pi/4)^6 * r^2 < 29*(-1 + 3*r^2),
         and E[-1/R + 3*R] <= 0 by the Beta(0, 2) 3D Sphere-Walk Theorem.
     (b) Unbalanced on Rough-9 (1/2 < x_1 < 5/9, x_j in (1/9, 1/6) for j >= 2):
         Q_5^unb(x) = 16*cos(pi/4*x_1)*prod sin(pi/4*x_j)
                    - 16*cos(3*pi/4*x_1)*prod sin(3*pi/4*x_j) < 0,
         verified purely in integer arithmetic via
         (sin(3*theta)/sin(theta))^4 >= (3 - 4*theta^2)^4 > 73 > 3.6 > cos(pi/8)/cos(5*pi/12).
  6. k = 7 on Rough-9: |g''(s)| <= 2*pi^2 < 20 on [0, 1/2] with g in C^1([0, inf))
     and 31 subsets S subset {1..5} having sum < 1/2 (since any 5 parts > 5/9 > 1/2),
     giving |Q_7(x)| <= 31*20*x_6*x_7 = 620*x_6*x_7, hence
     |k_7| <= (620/5040) * 9^5 * ((2/9)^6 / 720) = 31/25515 exact.
  7. k >= 9 is empty on Rough-9 (k >= 7 empty on Rough-7; k >= 5 empty on Rough-5).

Usage:
  python3 -I r27_rough9_pouly2_prime_cert.py [--json out.json] [--red]
"""
import argparse
import json
import math
import sys
import time
from fractions import Fraction

# 100% pure-integer fixed-point scale (ZERO float anywhere!)
S = 10 ** 24  # 24 decimal digits of fixed-point precision


def div_floor(a, b):
    return a // b


def div_ceil(a, b):
    return -((-a) // b)


def compute_pi_bracket():
    """Machin formula pi = 16*atan(1/5) - 4*atan(1/239) in pure int -> [pi_lo, pi_hi] scaled by S."""
    G = 10 ** 30  # extra guard digits

    def atan_inv_bracket(q):
        # alternating decreasing series: sum_{k=0}^{N} (-1)^k / ((2k+1)*q^{2k+1})
        lo = 0
        hi = 0
        q2 = q * q
        denom_pow = q
        k = 0
        while True:
            d = (2 * k + 1) * denom_pow
            t_fl = G // d
            t_ce = div_ceil(G, d)
            if t_ce == 0:
                break
            if k % 2 == 0:
                lo += t_fl
                hi += t_ce
            else:
                lo -= t_ce
                hi -= t_fl
            if t_ce <= 1 and k % 2 == 1:
                break
            denom_pow *= q2
            k += 1
        # Next term has sign (-1)^{k+1}; if stopped at odd k, next term is positive
        next_d = (2 * (k + 1) + 1) * denom_pow * q2
        rem = div_ceil(G, next_d)
        if (k + 1) % 2 == 0:
            hi += rem
        else:
            lo -= rem
        return lo, hi

    a5_lo, a5_hi = atan_inv_bracket(5)
    a239_lo, a239_hi = atan_inv_bracket(239)
    pi_lo_G = 16 * a5_lo - 4 * a239_hi
    pi_hi_G = 16 * a5_hi - 4 * a239_lo
    ratio = G // S
    pi_lo = div_floor(pi_lo_G, ratio)
    pi_hi = div_ceil(pi_hi_G, ratio)
    assert pi_lo < pi_hi
    # Sanity check against known digits 3.14159265358979323846
    assert 314159265358979323846 * (10 ** 4) <= pi_lo
    assert pi_hi <= 314159265358979323847 * (10 ** 4)
    return pi_lo, pi_hi


def sqrt2_bracket():
    """Exact pure-int bracket for sqrt(2) scaled by S."""
    lo = math.isqrt(2 * S * S)
    hi = lo + 1
    assert lo * lo <= 2 * S * S < hi * hi
    return lo, hi


def cos_bracket(x_lo, x_hi):
    """
    Pure-int outward bracket [cos_lo, cos_hi] (scaled by S) for cos(x)
    given 0 <= x_lo <= x_hi <= pi (where cos is strictly decreasing!).
    So cos(x) in [cos(x_hi), cos(x_lo)].
    Uses alternating Taylor series sum_{m=0}^{M} (-1)^m x^{2m} / (2m)!.
    """
    assert 0 <= x_lo <= x_hi

    def cos_point(x_int):
        # Compute [lo, hi] for cos(x_int / S), with 0 <= x_int <= 4*S.
        # Term m: x^{2m} / (2m)!, strictly decreasing once 2m > x (~3.2), guaranteed for m >= 4.
        # Compute with exact integer powers via running scaled term!
        lo = S
        hi = S
        # Maintain term_lo <= x^{2m}/((2m)! * S^{2m-1}) <= term_hi
        t_lo = S
        t_hi = S
        x2 = x_int * x_int
        for m in range(1, 22):
            den = (2 * m - 1) * (2 * m) * S * S
            t_lo = (t_lo * x2) // den
            t_hi = div_ceil(t_hi * x2, den)
            if m % 2 == 1:
                lo -= t_hi
                hi -= t_lo
            else:
                lo += t_lo
                hi += t_hi
            if t_hi == 0:
                break
        # At m=21 (odd), next term m=22 is positive and < 4^44 / 44! < 10^-27 < 1/S
        assert t_hi <= 1
        hi += 1
        return lo, hi

    c_at_hi_lo, _ = cos_point(x_hi)
    _, c_at_lo_hi = cos_point(x_lo)
    return c_at_hi_lo, c_at_lo_hi


def g_bracket_at_rat(s_num, s_den, pi_lo, pi_hi):
    """
    Outward pure-int bracket [g_lo, g_hi] (scaled by S) for
      g(s) = cos((pi/4)*(1 - 2*s)) - cos((3*pi/4)*(1 - 2*s))
    at exact rational s = s_num / s_den >= 0.
    Returns (0, 0) if s >= 1/2.
    """
    if 2 * s_num >= s_den:
        return 0, 0
    # u = 1 - 2*s = (s_den - 2*s_num) / s_den in (0, 1]
    u_num = s_den - 2 * s_num
    # t = (pi/4) * u in [0, pi/4]
    t_lo = (pi_lo * u_num) // (4 * s_den)
    t_hi = div_ceil(pi_hi * u_num, 4 * s_den)
    # 3*t in [0, 3*pi/4] <= pi (cos is strictly decreasing on [0, pi]!)
    t3_lo = (3 * pi_lo * u_num) // (4 * s_den)
    t3_hi = div_ceil(3 * pi_hi * u_num, 4 * s_den)
    c1_lo, c1_hi = cos_bracket(t_lo, t_hi)
    c3_lo, c3_hi = cos_bracket(t3_lo, t3_hi)
    return c1_lo - c3_hi, c1_hi - c3_lo


def verify_analytic_lemmas(pi_lo, pi_hi):
    """Pure-int verification of all analytic lemmas (no floats!)."""
    # 1. |g''(s)| <= 2*pi^2 < 20 on [0, 1/2]
    #    Check 2 * pi_hi^2 < 20 * S^2:
    assert 2 * pi_hi * pi_hi < 20 * S * S

    # 2. Balanced k=5 majorant: phi^(4)(r) <= -80*(pi/4)^4 + (1/2)*(3*pi/4)^6 * r^2 < 29*(-1 + 3*r^2)
    #    Need: 80 * (pi_lo / 4)^4 > 29  AND  (1/2) * (3 * pi_hi / 4)^6 < 87
    lhs_const = 80 * (pi_lo ** 4)
    rhs_const = 29 * (4 ** 4) * (S ** 4)
    assert lhs_const > rhs_const, "Constant term of phi^(4) majorant failed"
    lhs_quad = (3 ** 6) * (pi_hi ** 6)
    rhs_quad = 2 * 87 * (4 ** 6) * (S ** 6)
    assert lhs_quad < rhs_quad, "Quadratic term of phi^(4) majorant failed"

    # 3. Unbalanced k=5 on Rough-9 (1/2 < x_1 < 5/9, x_j < 1/6 for j=2..5):
    #    theta_j = (pi/4)*x_j < pi/24, so sin(3*theta)/sin(theta) = 3 - 4*sin(theta)^2 > 3 - 4*(pi/24)^2.
    #    Need: (3 - 4*(pi_hi/24)^2)^4 > cos(pi_lo/8) / cos(5*pi_hi/12)
    #    Check both in pure int!
    #    ratio_lb = 3*S - 4*(pi_hi^2)/(576*S)
    theta_max_hi = div_ceil(pi_hi, 24)
    sin_ratio_lb = 3 * S - div_ceil(4 * theta_max_hi * theta_max_hi, S)
    # sin_ratio_lb^4 / S^3 > 73*S
    sr2 = (sin_ratio_lb * sin_ratio_lb) // S
    sr4 = (sr2 * sr2) // S
    assert sr4 > 73 * S
    c_num_lo, c_num_hi = cos_bracket(pi_lo // 8, div_ceil(pi_hi, 8))
    c_den_lo, c_den_hi = cos_bracket((5 * pi_lo) // 12, div_ceil(5 * pi_hi, 12))
    assert c_den_lo > 0
    # Check sr4 * c_den_lo > c_num_hi * S (actually > 20x margin!)
    assert sr4 * c_den_lo > c_num_hi * S
    return {
        "two_pi_sq_lt_20": True,
        "phi4_majorant_C": 29,
        "unb5_rough9_sin_ratio4_lb_gt_73": True,
    }


def compute_k3_pure_int(t_rough, M3, pi_lo, pi_hi, g0_lo, g0_hi):
    """
    100% pure-int outward cell bracket for k=3 on {min part > 1/t_rough}:
      S_3 = (1/6) int_{x,y,z > 1/t, x+y+z=1} Q_3(x,y,z) / (x*y*z) dx dy
      C_3 = (1/6) int_{x,y,z > 1/t, x+y+z=1} max(Q_3(x,y,z), 0) / (x*y*z) dx dy
    Since g(s) is strictly decreasing on [0, 1/2], for cell x in [xl, xh], y in [yl, yh],
    z in [zlc, zh] (zlc = max(a, 1 - xh - yh), zh = 1 - xl - yl):
      Q_lo = g0_lo - g_hi(xl) - g_hi(yl) - g_hi(zlc) + g_lo(xh+yh) + g_lo(yh+zh) + g_lo(zh+xh)
      Q_hi = g0_hi - g_lo(xh) - g_lo(yh) - g_lo(zh)  + g_hi(xl+yl) + g_hi(yl+zlc) + g_hi(zlc+xl)
    Using exact integer grid s = (t_rough_num) / D with D = t_rough * M3 (wait: span is (t-3)/t):
    Actually simpler: grid step h = 1 / N with N = t_rough * M3!
    Then a = 1/t_rough = M3 / N is an EXACT grid point!
    Wait: x_i = i / N for i = M3 .. N - 2*M3!
    Then xl = i/N, xh = (i+1)/N, yl = j/N, yh = (j+1)/N,
         zl = (N - i - j - 2)/N, zh = (N - i - j)/N!
    ALL sums xl+yl = (i+j)/N, xh+yh = (i+j+2)/N, yh+zh = (N - i + 1)/N, etc. are EXACT fractions k/N!
    So we precompute ONE table g_lo[k], g_hi[k] for k = 0..N in < 0.01s!
    """
    N = t_rough * M3
    i_min = M3  # a = i_min / N = 1 / t_rough EXACT!
    # Precompute g_lo[k], g_hi[k] for k = 0 .. N
    glo = [0] * (N + 1)
    ghi = [0] * (N + 1)
    for k in range(N + 1):
        if 2 * k < N:
            glo[k], ghi[k] = g_bracket_at_rat(k, N, pi_lo, pi_hi)

    # Symmetry exploit: by S_3 symmetry on (x, y, z) -> wait, 2D (x, y) triangle has
    # symmetry x <-> y, so we can loop i <= j and double off-diagonal!
    # Wait: even full loop over i_min <= i <= N - 2*i_min, i <= j <= N - i - i_min
    # At M3 = 60, t_rough = 9: N = 540, i_min = 60, max i = 420 -> ~65,000 (i, j) pairs -> < 0.15s in pure Python!
    # Even at M3 = 120, t_rough = 9: N = 1080 -> ~260,000 pairs -> ~0.6s!
    # Keep scaling exact: cell area dx*dy = 1/N^2, divided by 6*x*y*z = 6*(i*j*k)/N^3 => factor is N / (6 * i * j * k)!
    # So we sum exact integers scaled by S_ACC = 10^15 (or accumulate scaled integers and divide by S)!
    # Wait: let's scale each cell contribution by Q_scaled / (i*j*k) using floor/ceil!
    # Since Q is scaled by S = 10^24, Q // (i*j*k) has precision 10^-24 * 10^9 = 10^-15 per cell,
    # total error over 260k cells < 10^-9!
    s3_lo_acc = 0
    c3_hi_acc = 0
    # Upper limit: z_hi = N - i - j > i_min  <=>  i + j < N - i_min
    i_lim = N - 2 * i_min
    for i in range(i_min, i_lim):
        # j from i to N - i - i_min - 1 (since z_hi = N - i - j > i_min => j <= N - i - i_min - 1)
        j_max = N - i - i_min - 1
        if j_max < i:
            break
        gi_lo = glo[i]
        gi_hi = ghi[i]
        gi1_lo = glo[i + 1]
        gi1_hi = ghi[i + 1]
        for j in range(i, j_max + 1):
            mult = 1 if i == j else 2
            zh = N - i - j
            zl = zh - 2
            inside = zl >= i_min
            zlc = zl if inside else i_min

            # Sums for Q_lo: xh+yh = i+j+2, yh+zh = N-i+1, zh+xh = N-j+1
            s_xy_h = i + j + 2
            s_yz_h = N - i + 1
            s_zx_h = N - j + 1
            q_lo = (
                g0_lo - gi_hi - ghi[j] - ghi[zlc]
                + (glo[s_xy_h] if s_xy_h <= N else 0)
                + (glo[s_yz_h] if s_yz_h <= N else 0)
                + (glo[s_zx_h] if s_zx_h <= N else 0)
            )
            # Sums for Q_hi: xl+yl = i+j, yl+zlc = j+zlc, zlc+xl = i+zlc
            s_xy_l = i + j
            s_yz_l = j + zlc
            s_zx_l = i + zlc
            q_hi = (
                g0_hi - gi1_lo - glo[j + 1] - glo[zh]
                + (ghi[s_xy_l] if s_xy_l <= N else 0)
                + (ghi[s_yz_l] if s_yz_l <= N else 0)
                + (ghi[s_zx_l] if s_zx_l <= N else 0)
            )

            den_lo = i * j * zlc
            den_hi = (i + 1) * (j + 1) * zh

            # S_3 lower bound:
            # - If cell is fully inside: if q_lo >= 0 use q_lo / den_hi (floor), else q_lo / den_lo (floor)
            # - If cell straddles boundary: integral over sub-region >= min(0, q_lo) / den_lo (floor)
            if inside:
                if q_lo >= 0:
                    s3_lo_acc += mult * (q_lo // den_hi)
                else:
                    s3_lo_acc += mult * (q_lo // den_lo)
            else:
                if q_lo < 0:
                    s3_lo_acc += mult * (q_lo // den_lo)

            # C_3 upper bound (all touching cells): max(0, q_hi) / den_lo (ceil)
            if q_hi > 0:
                c3_hi_acc += mult * div_ceil(q_hi, den_lo)

    # Exact factor is N / (6 * S)
    S3_lo = Fraction(s3_lo_acc * N, 6 * S)
    C3_hi = Fraction(c3_hi_acc * N, 6 * S)
    return S3_lo, C3_hi


def compute_k5_lower_pure_int(t_rough, M5, pi_lo, pi_hi, g0_lo):
    """
    100% pure-int outward LOWER bound on S_{5, t} (numerator only, since Q_5 <= 0 everywhere!).
    Uses ordered 5-tuples 1/t < x_1 <= x_2 <= x_3 <= x_4 <= x_5 with sum = 1:
      S_{5, t} = int_{a < x_1 <= x_2 <= x_3 <= x_4 <= x_5, sum=1} Q_5(x) / (x_1*x_2*x_3*x_4*x_5) dx_1 dx_2 dx_3 dx_4.
    Grid step h = 1 / N with N = t_rough * M5, a = M5 / N = 1/t_rough EXACT!
    Cell: x_r in [i_r/N, (i_r+1)/N] for r=1..4 with i_min <= i_1 <= i_2 <= i_3 <= i_4,
          x_5 in [zlc/N, zh/N] where zl = N - i_1 - i_2 - i_3 - i_4 - 4, zh = N - i_1 - i_2 - i_3 - i_4.
    Cell touches ordered simplex iff zh > i_4 (so x_5 >= x_4 is possible) and zlc >= i_min.
    Since Q_5 <= 0 EVERYWHERE on Rough-7 and Rough-9, on ANY touching cell:
      Q_5(x) >= min(0, Q_5_lo(cell)), and 1/(x_1..x_5) <= N^5 / (i_1*i_2*i_3*i_4*zlc),
    with dx_1..dx_4 = 1/N^4 => net factor N / (i_1*i_2*i_3*i_4*zlc)!
    Note: for ordered 5-tuples, cell volume over unordered simplex is ALREADY multiplied by 5! (no 1/120!).
    Wait: check! (1/5!) int_{unordered} = int_{ordered x_1 <= ... <= x_5} ! EXACT!
    """
    N = t_rough * M5
    i_min = M5
    glo = [0] * (N + 1)
    ghi = [0] * (N + 1)
    for k in range(N + 1):
        if 2 * k < N:
            glo[k], ghi[k] = g_bracket_at_rat(k, N, pi_lo, pi_hi)

    # Precompute 32 masks for Q_5:
    # Even-size subset (sign +1): use g_lo(sum_hi)
    # Odd-size subset  (sign -1): use -g_hi(sum_lo)
    # Wait: for S=empty (sign +1), sum_hi = 0 -> g0_lo!
    # Also note: if sum_lo >= N/2 (2*sum_lo >= N), g = 0!
    # For even subset with >= 4 elements: sum_hi > 4/t, usually >= 1/2 (g_lo = 0).
    # Unroll or loop clean over touching cells!
    even_masks = []
    odd_masks = []
    for mask in range(1, 32):
        bits = [b for b in range(5) if (mask >> b) & 1]
        if len(bits) % 2 == 0:
            even_masks.append(bits)
        else:
            odd_masks.append(bits)

    acc = 0
    cells = 0
    # Need i_1 + i_2 + i_3 + 2*i_4 < N (since x_5_hi = N - i_1 - i_2 - i_3 - i_4 > i_4)
    # Actually cell touches x_4 <= x_5 iff i_4 < N - i_1 - i_2 - i_3 - i_4 <=> i_1 + i_2 + i_3 + 2*i_4 < N!
    i1_max = N // 5
    for i1 in range(i_min, i1_max + 1):
        for i2 in range(i1, (N - i1) // 4 + 1):
            for i3 in range(i2, (N - i1 - i2) // 3 + 1):
                i4_lim = (N - i1 - i2 - i3 - 1) // 2
                for i4 in range(i3, i4_lim + 1):
                    zh = N - i1 - i2 - i3 - i4
                    if zh <= i4:
                        continue
                    zl = zh - 4
                    zlc = zl if zl >= i4 else i4
                    if zlc < i_min:
                        zlc = i_min
                    cells += 1
                    lo_v = (i1, i2, i3, i4, zlc)
                    hi_v = (i1 + 1, i2 + 1, i3 + 1, i4 + 1, zh)
                    q_lo = g0_lo
                    for bits in even_masks:
                        sh = 0
                        for b in bits:
                            sh += hi_v[b]
                        if sh <= N:
                            q_lo += glo[sh]
                    for bits in odd_masks:
                        sl = 0
                        for b in bits:
                            sl += lo_v[b]
                        if sl <= N:
                            q_lo -= ghi[sl]
                    if q_lo < 0:
                        den_lo = i1 * i2 * i3 * i4 * zlc
                        # floor division of negative number rounds toward -inf (strictly outward lower bound!)
                        acc += q_lo // den_lo
    S5_lo = Fraction(acc * N, S)
    return S5_lo, cells


def round_outward_lo(fr, den=10 ** 6):
    return Fraction((fr.numerator * den) // fr.denominator, den)


def round_outward_hi(fr, den=10 ** 6):
    return Fraction(div_ceil(fr.numerator * den, fr.denominator), den)


def fp(fr):
    return {"num": fr.numerator, "den": fr.denominator, "str": f"{fr.numerator}/{fr.denominator}"}


def dec_str(fr, digits=6):
    scale = 10 ** digits
    neg = fr < 0
    a = -fr if neg else fr
    v = (a.numerator * scale) // a.denominator
    s = f"{v // scale}.{v % scale:0{digits}d}"
    return ("-" + s) if neg else s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", dest="json_out", default="")
    ap.add_argument("--red", action="store_true")
    ap.add_argument("--M3", type=int, default=500)
    ap.add_argument("--M5", type=int, default=50)
    args = ap.parse_args()

    t0 = time.time()
    pi_lo, pi_hi = compute_pi_bracket()
    g0_lo, g0_hi = sqrt2_bracket()
    lemmas = verify_analytic_lemmas(pi_lo, pi_hi)

    # Exact k=1 lower bound from pure-int sqrt(2)
    k1_lo = round_outward_lo(Fraction(g0_lo, S), 10 ** 6)

    # Exact k=7 upper bound on Rough-9:
    # |g''(s)| <= 2*pi^2 < 20, 31 subsets of {1..5} with sum < 1/2 => |Q_7| <= 620*x_6*x_7
    # |k_7| <= (620 / 5040) * 9^5 * ((2/9)^6 / 720) = 31 / 25515 exact!
    k7_ub_9 = Fraction(620, 5040) * (9 ** 5) * (Fraction(2, 9) ** 6) / 720
    assert k7_ub_9 == Fraction(31, 25515)

    # --- ROUGH-5 (min part > 1/5): ONLY k=1, k=3! ---
    S3_5_lo, C3_5_hi = compute_k3_pure_int(5, args.M3, pi_lo, pi_hi, g0_lo, g0_hi)
    S3_5_lo_r = round_outward_lo(S3_5_lo)
    C3_5_hi_r = round_outward_hi(C3_5_hi)
    E5_lo = k1_lo + S3_5_lo_r
    C5_hi = C3_5_hi_r
    M5_lb = E5_lo / C5_hi

    # --- ROUGH-7 (min part > 1/7): ONLY k=1, k=3, k=5 (C_{5,7} = 0!) ---
    S3_7_lo, C3_7_hi = compute_k3_pure_int(7, args.M3, pi_lo, pi_hi, g0_lo, g0_hi)
    S5_7_lo, cells_7 = compute_k5_lower_pure_int(7, args.M5, pi_lo, pi_hi, g0_lo)
    S3_7_lo_r = round_outward_lo(S3_7_lo)
    C3_7_hi_r = round_outward_hi(C3_7_hi)
    S5_7_lo_r = round_outward_lo(S5_7_lo)
    E7_lo = k1_lo + S3_7_lo_r + S5_7_lo_r
    C7_hi = C3_7_hi_r
    M7_lb = E7_lo / C7_hi

    # --- ROUGH-9 (min part > 1/9): ONLY k=1, k=3, k=5 (C_{5,9}=0!), k=7 (|k_7|<=31/25515) ---
    S3_9_lo, C3_9_hi = compute_k3_pure_int(9, args.M3, pi_lo, pi_hi, g0_lo, g0_hi)
    S5_9_lo, cells_9 = compute_k5_lower_pure_int(9, args.M5, pi_lo, pi_hi, g0_lo)
    S3_9_lo_r = round_outward_lo(S3_9_lo)
    C3_9_hi_r = round_outward_hi(C3_9_hi)
    S5_9_lo_r = round_outward_lo(S5_9_lo)
    E9_lo = k1_lo + S3_9_lo_r + S5_9_lo_r - k7_ub_9
    C9_hi = C3_9_hi_r + k7_ub_9
    M9_lb = E9_lo / C9_hi

    if args.red:
        traps_caught = 0
        # Red trap 1: claim Rough-9 ratio >= 53/10 (above true point estimate ~5.1589)
        if M9_lb < Fraction(53, 10):
            traps_caught += 1
        # Red trap 2: test invalid phi^(4) majorant C = 31 (fails 80*(pi/4)^4 > 31 since 30.44 < 31!)
        if not (80 * (pi_lo ** 4) > 31 * (4 ** 4) * (S ** 4)):
            traps_caught += 1
        # Red trap 3: dropping R_3 leaves nonzero k=2 semiprime charge at (1/4, 3/4):
        # Q_g(1/4, 3/4) - (1/2) R_1(1/4, 3/4) = -cos(3*pi/8) != 0!
        c38_lo, c38_hi = cos_bracket((3 * pi_lo) // 8, div_ceil(3 * pi_hi, 8))
        if c38_lo > 0:
            traps_caught += 1
        print(f"[RED] Caught {traps_caught}/3 traps (M9_lb={dec_str(M9_lb)} < 5.3, C=31 fails, R_3 drop nonzero)")
        assert traps_caught == 3
        sys.exit(1)

    elapsed = int(time.time() - t0)
    assert M9_lb > Fraction(5, 1), f"Rough-9 missed claim > 5.0: {dec_str(M9_lb)}"
    assert M7_lb > Fraction(58, 10), f"Rough-7 missed claim > 5.8: {dec_str(M7_lb)}"
    assert M5_lb > Fraction(85, 10), f"Rough-5 missed claim > 8.5: {dec_str(M5_lb)}"

    res = {
        "schema": "r27_rough9_pouly2_prime_cert_v1",
        "method": "100% stdlib-only pure-int directed-rounding certificate (ZERO float/numpy/scipy/mpmath)",
        "dual": "F(x) = Q_g(x) - (1/2)*(R_1(x) - R_3(x)), g(s) = (cos((pi/4)*(1-2*s)) - cos((3*pi/4)*(1-2*s)))*1_{[0,1/2]}(s)",
        "target_observable": "DIRECT primes a_1 > 0 (ZERO semiprime V, ZERO E[lambda]=0, ZERO 1/3-cut)",
        "elapsed_s": elapsed,
        "params": {"M3": args.M3, "M5": args.M5, "S": "10^24"},
        "analytic_lemmas": lemmas,
        "rough_5": {
            "sector": "min part > 1/5 (only k=1,3; k=2,4 vanish identically; k>=5 empty)",
            "k1_lo": fp(k1_lo),
            "S3_lo": fp(S3_5_lo_r),
            "C3_hi": fp(C3_5_hi_r),
            "E_lo": fp(E5_lo),
            "C_comp_hi": fp(C5_hi),
            "M_crit_lb": fp(M5_lb),
            "M_crit_lb_dec": dec_str(M5_lb),
        },
        "rough_7": {
            "sector": "min part > 1/7 (only k=1,3,5; k=2,4,6 vanish identically; C_{5,7}=0; k>=7 empty)",
            "k1_lo": fp(k1_lo),
            "S3_lo": fp(S3_7_lo_r),
            "C3_hi": fp(C3_7_hi_r),
            "S5_lo_num_only": fp(S5_7_lo_r),
            "C5_exact": fp(Fraction(0, 1)),
            "k5_cells": cells_7,
            "E_lo": fp(E7_lo),
            "C_comp_hi": fp(C7_hi),
            "M_crit_lb": fp(M7_lb),
            "M_crit_lb_dec": dec_str(M7_lb),
        },
        "rough_9": {
            "sector": "min part > 1/9 (only k=1,3,5,7; k=2,4,6,8 vanish identically; C_{5,9}=0; k>=9 empty)",
            "k1_lo": fp(k1_lo),
            "S3_lo": fp(S3_9_lo_r),
            "C3_hi": fp(C3_9_hi_r),
            "S5_lo_num_only": fp(S5_9_lo_r),
            "C5_exact": fp(Fraction(0, 1)),
            "k7_abs_ub_exact": fp(k7_ub_9),
            "k5_cells": cells_9,
            "E_lo": fp(E9_lo),
            "C_comp_hi": fp(C9_hi),
            "M_crit_lb": fp(M9_lb),
            "M_crit_lb_dec": dec_str(M9_lb),
            "beats_claim_5": bool(M9_lb > Fraction(5, 1)),
            "beats_lichtman_33645": bool(M9_lb > Fraction(33645, 10000)),
        },
    }

    print(f"=== ZERO-FLOAT POULY 2-MODE (R_1, R_3) DIRECT PRIME-FORCING (a_1 > 0) CERT ({elapsed}s) ===")
    print(f"  Rough-5 (min>1/5): E>={dec_str(E5_lo)}, C<={dec_str(C5_hi)} ==> M_crit,5(a_1>0) >= {M5_lb} = {dec_str(M5_lb)}")
    print(f"  Rough-7 (min>1/7): E>={dec_str(E7_lo)}, C<={dec_str(C7_hi)} (S5>={dec_str(S5_7_lo_r)}, {cells_7} cells) ==> M_crit,7(a_1>0) >= {M7_lb} = {dec_str(M7_lb)}")
    print(f"  Rough-9 (min>1/9): E>={dec_str(E9_lo)}, C<={dec_str(C9_hi)} (S5>={dec_str(S5_9_lo_r)}, |k7|<=31/25515, {cells_9} cells) ==> M_crit,9(a_1>0) >= {M9_lb} = {dec_str(M9_lb)}")

    if args.json_out:
        with open(args.json_out, "w", encoding="utf-8") as f:
            json.dump(res, f, indent=2, sort_keys=True)
        print(f"Wrote {args.json_out}")


if __name__ == "__main__":
    main()
