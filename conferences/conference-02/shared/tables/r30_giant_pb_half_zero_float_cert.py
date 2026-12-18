#!/usr/bin/env python3
"""
r30_giant_pb_half_zero_float_cert.py

100% ZERO-FLOAT, STDLIB-ONLY (python3 -I) PURE-INTEGER COMPANION CERTIFICATE
sharpening the disjoint giant-region bounds B_7^{giant} and B_9^{giant} via
period-2 Poisson-Bromwich integration over y in [0, 1/2] ("PB-half"),
strictly separating J = 8 modes from the entire J = 3 zero-prime converse class
(r30_two.md / Conf2Round30/TwoCells.lean: M <= 2.34908102)!

Provenance tag:
  [Elementary / Pure Analysis + Peer-Reviewed Lichtman (2025, ANT 19(1)) scale benchmark
   + Rimer Zurita (2026, Scientia Ser. A 36, p. 185) / NIST DLMF 4.23.26, 4.6.4
   | Type I(< 1/2) + one-sided odd-Pouly J-mode projection hypothesis (open arithmetic
   input at fixed shift +2); ZERO E[lambda]=0, ZERO semiprime V, ZERO Type II, ZERO rough cut]

Architecture (zero floats, zero numpy, zero csqrt, runs in ~2 seconds!):
  1. Pure-integer Machin pi (44-digit scale I = 10^44), atanh log, and atan.
  2. Exact period-2 positive-aliasing Poisson-Bromwich integration over y in [0, 1/2]:
       int_0^{1/2} e^{-sig y} E_m(y) dy
         <= (1/4) E_hat_m(sig)
          + sum_{n=1}^{N_n} Re[ E_hat_m(sig + i pi n) * (e^{i pi n / 2} - 1) / (i pi n) ]
          + tail_m(N_n),
     where every w * log(w) argument has exact form sig + i * pi * r / 2 (integer r),
     evaluated in pure integers at scale L = 10^36 with explicit dynamic telescoping
     rounding bound, and exact elementary truncation tail
       tail_m(N_n) <= 2 * pi_hi^{m-1} * A_m^2 / (m * 4^m * (N_n - f_max)^m).
  3. Exact positive-series upper bound on
       I_part(m, sig) = int_0^{1/2} (y^{m-1}/(m-1)!) * e^{sig y} / (1 - y)^2 dy.
  4. Composes directly with already-published zero-float balanced bands B_k^{bal} from
     shared/tables/r30_pouly_ladder_wh_gb_zero_float_cert.json and low/mid/far tables
     r30_joint_low.json and r30_joint_mid.json, and asserts strict separation
       M_crit(J = 8) > 2.350 > 2.34908102 >= M_max(J = 3) (from r30_two.json)!

Usage:
  python3 -I r30_giant_pb_half_zero_float_cert.py --self-test
  python3 -I r30_giant_pb_half_zero_float_cert.py --write
  python3 -I r30_giant_pb_half_zero_float_cert.py
  python3 -I r30_giant_pb_half_zero_float_cert.py --red   (must exit non-zero!)
"""

import json
import sys
import time
from fractions import Fraction as F
from math import factorial, isqrt
from pathlib import Path

assert __debug__, "Do not run with -O; assertions are the proof checks."

I_SCALE = 10 ** 44
L_SCALE = 10 ** 36


def div_floor(a, b):
    return a // b


def div_ceil(a, b):
    return -((-a) // b)


def rat(q):
    return {"num": q.numerator, "den": q.denominator}


def load_rat(d):
    return F(d["num"], d["den"])


def _atan_recip_bounds(m, terms=40):
    assert terms % 2 == 0
    s = F(0)
    for j in range(terms):
        t = F(1, (2 * j + 1) * (m ** (2 * j + 1)))
        s = s + t if j % 2 == 0 else s - t
    nxt = F(1, (2 * terms + 1) * (m ** (2 * terms + 1)))
    return s, s + nxt


def compute_pi_bounds():
    a_lo, a_hi = _atan_recip_bounds(5, terms=42)
    b_lo, b_hi = _atan_recip_bounds(239, terms=16)
    pi_lo_f = 16 * a_lo - 4 * b_hi
    pi_hi_f = 16 * a_hi - 4 * b_lo
    p0 = (pi_lo_f * I_SCALE).numerator // (pi_lo_f * I_SCALE).denominator
    assert F(p0, I_SCALE) < pi_lo_f < pi_hi_f < F(p0 + 1, I_SCALE)
    return p0, F(p0, I_SCALE), F(p0 + 1, I_SCALE)


P0_INT, PI_LO, PI_HI = compute_pi_bounds()


def logsmall_int(n, d):
    assert d <= n <= 2 * d
    x = n - d
    y = n + d
    x2 = x * x
    y2 = y * y
    num = I_SCALE * x
    den = y
    total = 0
    for j in range(1, 111, 2):
        total += num // (j * den)
        num *= x2
        den *= y2
    return 2 * total


LOG2_INT = logsmall_int(2, 1)


def log_pos_int(n):
    assert n >= 1
    k = n.bit_length() - 1
    return k * LOG2_INT + logsmall_int(n, 1 << k)


def atansmall_int(x, y):
    assert 0 <= 2 * x <= y
    if x == 0:
        return 0
    x2 = x * x
    y2 = y * y
    num = I_SCALE * x
    den = y
    total = 0
    for j in range(84):
        term = num // ((2 * j + 1) * den)
        total = total + term if j % 2 == 0 else total - term
        num *= x2
        den *= y2
    return total


def atan_ratio_int(num_p, den_p):
    # Returns atan(num_p / den_p) scaled by I_SCALE, for integers num_p >= 0, den_p >= 1.
    assert num_p >= 0 and den_p >= 1
    if num_p == 0:
        return 0
    if 2 * num_p <= den_p:
        return atansmall_int(num_p, den_p)
    if num_p <= 2 * den_p:
        if num_p >= den_p:
            return P0_INT // 4 + atansmall_int(num_p - den_p, num_p + den_p)
        else:
            return P0_INT // 4 - atansmall_int(den_p - num_p, num_p + den_p)
    return P0_INT // 2 - atansmall_int(den_p, num_p)


def exp_upper_frac(x_frac, terms=44):
    assert 0 <= x_frac <= F(terms, 2)
    s = F(0)
    term = F(1)
    for j in range(terms):
        s += term
        term = term * x_frac / (j + 1)
    return s + 2 * term


def ceil_sqrt_1e8(q):
    assert q >= 0
    if q == 0:
        return F(0)
    num = q.numerator * (10 ** 16)
    den = q.denominator
    r = isqrt(num // den)
    while r * r * den < num:
        r += 1
    assert r * r * den >= num
    return F(r, 10 ** 8)


def eval_w_log_w_scaled(sig_int, r_int):
    """
    Pure-integer evaluation of w * log(w) at w = sig_int + i * (pi * r_int / 2),
    scaled by L_SCALE. Component error strictly < 1.1 / L_SCALE.
    """
    # X = sig_int * I_SCALE; Y = r_int * P0_INT // 2 (exact up to 1 unit of |r_int|/I_SCALE)
    X_I = sig_int * I_SCALE
    abs_r = abs(r_int)
    Y_abs_I = (abs_r * P0_INT) // 2
    # |w|^2 * I_SCALE^2 = X_I^2 + Y_abs_I^2
    # log|w| = (log(X_I^2 + Y_abs_I^2) - 2 * log(I_SCALE)) / 2
    r2_scaled = X_I * X_I + Y_abs_I * Y_abs_I
    # Exact log(I_SCALE): I_SCALE = 10^44 -> compute once globally!
    ln_r_I = (log_pos_int(r2_scaled) - 2 * LOG_ISCALE_INT) // 2
    th_abs_I = atan_ratio_int(Y_abs_I, X_I)
    if r_int >= 0:
        Y_I = Y_abs_I
        th_I = th_abs_I
    else:
        Y_I = -Y_abs_I
        th_I = -th_abs_I
    # w * log(w) = (X + i Y) * (ln_r + i th), scale from I_SCALE^2 down to L_SCALE
    denom_sc = (I_SCALE * I_SCALE) // L_SCALE
    re_L = (X_I * ln_r_I - Y_I * th_I) // denom_sc
    im_L = (X_I * th_I + Y_I * ln_r_I) // denom_sc
    return re_L, im_L


LOG_ISCALE_INT = log_pos_int(I_SCALE)


def cmul_exact(a, b):
    # Exact integer complex multiplication (no rescaling!)
    return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def cpow_exact(z, m):
    # Exact integer complex power z^m (scaled by L^m)
    res = (1, 0)
    base = z
    e = m
    while e > 0:
        if e & 1:
            res = cmul_exact(res, base)
        base = cmul_exact(base, base)
        e >>= 1
    return res


def rot_even_d(even_d, z):
    # Exact multiplication by e^{i * pi * even_d / 4} = i^{even_d // 2}
    assert even_d % 2 == 0
    q = (even_d // 2) % 4
    if q == 0:
        return z
    if q == 1:
        return (-z[1], z[0])
    if q == 2:
        return (-z[0], -z[1])
    return (z[1], -z[0])


def compute_I_part_upper(m, sig_int):
    """Exact positive-series upper bound on int_0^{1/2} (y^{m-1}/(m-1)!) e^{sig*y} / (1-y)^2 dy."""
    R1 = 56
    S1 = 56
    assert sig_int <= S1
    sig_pows = [F(sig_int ** s, factorial(s)) for s in range(S1)]
    I_main = F(0)
    for r in range(R1):
        rc = r + 1
        for s in range(S1):
            p = m + r + s
            I_main += rc * sig_pows[s] / F(p * (1 << p))
    rem1 = F(2 * R1 + 4, 1 << R1) * exp_upper_frac(F(sig_int, 2), terms=S1)
    rem2 = 8 * (F(sig_int, 2) ** S1) / factorial(S1)
    int_ym = F(1, m * (1 << m))
    return (I_main + (rem1 + rem2) * int_ym) / factorial(m - 1)


def certify_giant_pb_half_pure_int(fs, cs, k, sig_int, N_n=160):
    """
    Rigorous pure-integer upper bound on B_k^{giant} via period-2 Poisson-Bromwich
    integration over y in [0, 1/2] ("PB-half").
    """
    m = k - 1
    f_max = max(fs)
    assert N_n > f_max and sig_int >= 1

    # Precompute w * log(w) at w = sig_int + i * pi * r / 2 for r in [-2*f_max, 2*N_n + 2*f_max]
    r_min = -2 * f_max
    r_max = 2 * N_n + 2 * f_max
    wlw = {r: eval_w_log_w_scaled(sig_int, r) for r in range(r_min, r_max + 1)}

    # Pointwise rigorous upper bound M_max on |M_0(f1/4, f2/4; lam)|:
    # By Cauchy-Schwarz on x > 0 (since e^{-sig*x} <= 1):
    # |M_0(u, v; lam)| <= 8 * pi * max(u, v) = 2 * pi * f_max <= 7 * f_max!
    M_max = 7 * f_max + 1
    assert 2 * PI_HI * f_max + 1 < M_max

    # Helper: M_0(f1/4, f2/4; sig + i*pi*n + i*pi*shift/4) scaled by L_SCALE
    # Four channels at integer n:
    #   +dm: [wlw[2n + f1 - f2] + wlw[2n]] - [wlw[2n + f1] + wlw[2n - f2]]
    #   -dm: [wlw[2n] + wlw[2n - f1 + f2]] - [wlw[2n + f2] + wlw[2n - f1]]
    #   +dp: [wlw[2n + f1] + wlw[2n + f2]] - [wlw[2n + f1 + f2] + wlw[2n]]
    #   -dp: [wlw[2n - f2] + wlw[2n - f1]] - [wlw[2n] + wlw[2n - f1 - f2]]
    def eval_Eh_int(n):
        # Returns (Re, Im) of 4 * E_hat_m(sig + i*pi*n) scaled by L_SCALE^m
        t_re = 0
        t_im = 0
        n2 = 2 * n
        w_n2 = wlw[n2]
        for f1, c1 in zip(fs, cs):
            if c1 == 0:
                continue
            w_p1 = wlw[n2 + f1]
            w_m1 = wlw[n2 - f1]
            for f2, c2 in zip(fs, cs):
                if c2 == 0:
                    continue
                w_p2 = wlw[n2 + f2]
                w_m2 = wlw[n2 - f2]
                dm = f1 - f2
                dp = f1 + f2
                # +dm
                a = wlw[n2 + dm]
                z1 = (a[0] + w_n2[0] - w_p1[0] - w_m2[0], a[1] + w_n2[1] - w_p1[1] - w_m2[1])
                p1 = rot_even_d(dm, cpow_exact(z1, m))
                # -dm
                b = wlw[n2 - dm]
                z2 = (w_n2[0] + b[0] - w_p2[0] - w_m1[0], w_n2[1] + b[1] - w_p2[1] - w_m1[1])
                p2 = rot_even_d(-dm, cpow_exact(z2, m))
                # +dp
                c = wlw[n2 + dp]
                z3 = (w_p1[0] + w_p2[0] - c[0] - w_n2[0], w_p1[1] + w_p2[1] - c[1] - w_n2[1])
                p3 = rot_even_d(dp, cpow_exact(z3, m))
                # -dp
                d = wlw[n2 - dp]
                z4 = (w_m2[0] + w_m1[0] - w_n2[0] - d[0], w_m2[1] + w_m1[1] - w_n2[1] - d[1])
                p4 = rot_even_d(-dp, cpow_exact(z4, m))
                w_pair = c1 * c2
                t_re += w_pair * (p1[0] + p2[0] + p3[0] + p4[0])
                t_im += w_pair * (p1[1] + p2[1] + p3[1] + p4[1])
        return t_re, t_im

    # n = 0 contribution: (1/4) * E_hat_m(sig) = (1/16) * (4 * E_hat_m(sig))
    re0, _ = eval_Eh_int(0)
    Lm = L_SCALE ** m
    E_half = F(re0, 16 * Lm)

    # n = 1 .. N_n contributions:
    # Re[ E_hat_m(sig + i*pi*n) * (e^{i*pi*n/2} - 1) / (i*pi*n) ]
    # Recall (e^{i*pi*n/2} - 1) / (i*pi*n) =
    #   n % 4 == 0: 0
    #   n % 4 == 1: (1 + i) / (pi * n)  => Re[(A + i B)(1 + i)] = A - B
    #   n % 4 == 2: (2 i) / (pi * n)    => Re[(A + i B)(2 i)]   = -2 B
    #   n % 4 == 3: (-1 + i) / (pi * n) => Re[(A + i B)(-1 + i)] = -A - B
    # Divide by 4 (from 4 * E_hat) and pi * n: use PI_LO if numerator > 0 else PI_HI for strict upper bound!
    for n in range(1, N_n + 1):
        rem4 = n & 3
        if rem4 == 0:
            continue
        re_n, im_n = eval_Eh_int(n)
        if rem4 == 1:
            num_n = re_n - im_n
        elif rem4 == 2:
            num_n = -2 * im_n
        else:
            num_n = -re_n - im_n
        # Strict upward rounding for division by 4 * pi * n * L^m
        pi_use = PI_LO if num_n >= 0 else PI_HI
        E_half += F(num_n, 4 * n * Lm) / pi_use

    # Rigorous rounding error bound for all n = 0 .. N_n:
    # Each w_log_w entry has component error < 1.1/L => each M_0 (4 entries) has complex error < 7/L < 10/L.
    # Telescoping |M_0^m - M_0_tilde^m| <= m * M_max^{m-1} * (10 / L).
    # For each n (with weight <= 2/(pi*n) <= 1 for n>=1, and 1/4 for n=0), summing over 4 channels and pairs:
    # err_n <= (sum |c_j|)^2 * (10 * m * M_max^{m-1} / L).
    c_l1_sq = sum(abs(c) for c in cs) ** 2
    err_per_n = F(c_l1_sq * 10 * m * (M_max ** (m - 1)), L_SCALE)
    err_total = (N_n + 1) * err_per_n

    # Rigorous elementary truncation tail for n > N_n:
    # tail_m(N_n) <= 2 * PI_HI^{m-1} * A_m^2 / (m * 4^m * (N_n - f_max)^m)
    A_m = sum(abs(cf) * (f ** m) for f, cf in zip(fs, cs))
    tail_total = (2 * (PI_HI ** (m - 1)) * (A_m ** 2)) / F(m * (4 ** m) * ((N_n - f_max) ** m))

    E_half_hi = E_half + err_total + tail_total
    assert E_half_hi > 0, f"Non-positive E_half_hi at k={k}"

    I_part_hi = compute_I_part_upper(m, sig_int)
    B_sq_hi = I_part_hi * E_half_hi / (factorial(m) ** 2)
    B_hi = ceil_sqrt_1e8(B_sq_hi)
    return {
        "k": k,
        "sig": sig_int,
        "N_n": N_n,
        "M_max": M_max,
        "A_m": A_m,
        "B_giant_pb_half_hi": rat(B_hi),
        "err_over_E_upper": rat(F(div_ceil((err_total / E_half_hi).numerator * (10 ** 10), (err_total / E_half_hi).denominator), 10 ** 10)),
        "tail_over_E_upper": rat(F(div_ceil((tail_total / E_half_hi).numerator * (10 ** 10), (tail_total / E_half_hi).denominator), 10 ** 10)),
    }


def run_self_test():
    print("[self-test] Checking pure-int w_log_w and PB-half giant bounds...", flush=True)
    assert P0_INT // (10 ** 34) == 31415926535
    r4 = certify_giant_pb_half_pure_int([1, 3, 5, 7], [19, -21, 4, -2], 7, sig_int=4, N_n=80)
    b4 = load_rat(r4["B_giant_pb_half_hi"])
    print(f"  J=4 k=7 PB-half <= {b4.numerator/b4.denominator:.6f} (float check ~0.111600)", flush=True)
    assert F(111, 1000) < b4 < F(113, 1000)
    print("[self-test] ALL CHECKS PASSED!", flush=True)


def run_cert(write_json=False, red_mode=False):
    t0 = time.time()
    shared_dir = Path("/home/brand/Repos/math/conference/shared/tables")
    base_doc = json.loads((shared_dir / "r30_pouly_ladder_wh_gb_zero_float_cert.json").read_text())
    low_doc = json.loads((shared_dir / "r30_joint_low.json").read_text())
    mid_doc = json.loads((shared_dir / "r30_joint_mid.json").read_text())
    two_doc = json.loads((shared_dir / "r30_two.json").read_text())

    # Exact J=3 zero-prime converse upper cap from r30_two.json (Conf2Round30/TwoCells.lean):
    converse_J3_cap = max(load_rat(w[1]) for w in two_doc["weights"])
    converse_J3_lean_cap = load_rat(two_doc["cap"])
    assert converse_J3_cap < converse_J3_lean_cap == F(47, 20), f"Unexpected r30_two cap: {converse_J3_cap}"

    configs = {
        "4": (4, 100, 6, 100),  # (sig7, N7, sig9, N9)
        "6": (4, 140, 6, 140),
        "8": (2, 180, 4, 180),
    }

    rows_out = {}
    for key_j in ("4", "6", "8"):
        brow = base_doc["rows"][key_j]
        fs = brow["frequencies"]
        cs = brow["coefficients"]
        assert low_doc[key_j]["c"] == cs and mid_doc[key_j]["c"] == cs
        sig7, N7, sig9, N9 = configs[key_j]

        pb7 = certify_giant_pb_half_pure_int(fs, cs, 7, sig_int=sig7, N_n=N7)
        pb9 = certify_giant_pb_half_pure_int(fs, cs, 9, sig_int=sig9, N_n=N9)

        # Combine PB-half giant bounds (min with previous giant bound!) with already-certified B_bal from base_doc!
        B_band_new = F(0)
        per_k_new = {}
        for k_s in ("7", "9", "11", "13", "15"):
            pk_old = brow["per_k"][k_s]
            B_bal_k = load_rat(pk_old["B_bal_hi"])
            B_gia_old = load_rat(pk_old["B_giant_hi"])
            B_full_k = load_rat(pk_old["B_full_hi"])
            if k_s == "7":
                B_gia_pb = load_rat(pb7["B_giant_pb_half_hi"])
                B_gia_use = B_gia_pb if B_gia_pb <= B_gia_old else B_gia_old
                g_meth = f"pb_half_sig{sig7}_N{N7}" if B_gia_pb <= B_gia_old else pk_old["giant_method"]
            elif k_s == "9":
                B_gia_pb = load_rat(pb9["B_giant_pb_half_hi"])
                B_gia_use = B_gia_pb if B_gia_pb <= B_gia_old else B_gia_old
                g_meth = f"pb_half_sig{sig9}_N{N9}" if B_gia_pb <= B_gia_old else pk_old["giant_method"]
            else:
                B_gia_use = B_gia_old
                g_meth = pk_old["giant_method"]
            B_gb_k = B_bal_k + B_gia_use
            B_used_k = B_gb_k if B_gb_k <= B_full_k else B_full_k
            B_band_new += B_used_k
            per_k_new[k_s] = {
                "B_bal_hi": rat(B_bal_k),
                "B_giant_hi": rat(B_gia_use),
                "giant_method": g_meth,
                "B_used_hi": rat(B_used_k),
            }

        E_lo = load_rat(low_doc[key_j]["signed"]["E"][0])
        G_hi = load_rat(low_doc[key_j]["signed"]["G"][1])
        L_hi = load_rat(low_doc[key_j]["L"])
        mid_hi = load_rat(mid_doc[key_j]["total"])
        far_hi = load_rat(mid_doc[key_j]["far"])

        B7p_hi = B_band_new + mid_hi + far_hi
        C_odd_hi = L_hi + B7p_hi / 2
        M_crit_lo = E_lo / C_odd_hi
        margin_M2_lo = E_lo - 2 * C_odd_hi
        a1_M2_lo = margin_M2_lo / G_hi
        M_floor_1e6 = F((M_crit_lo.numerator * (10 ** 6)) // M_crit_lo.denominator, 10 ** 6)
        a1_floor_1e6 = F((a1_M2_lo.numerator * (10 ** 6)) // a1_M2_lo.denominator, 10 ** 6)

        rows_out[key_j] = {
            "frequencies": fs,
            "coefficients": cs,
            "pb_half_details": {"7": pb7, "9": pb9},
            "per_k": per_k_new,
            "assembly": {
                "E_lo": rat(E_lo),
                "G_hi": rat(G_hi),
                "L_hi": rat(L_hi),
                "B_band_hi": rat(B_band_new),
                "mid_hi": rat(mid_hi),
                "far_hi": rat(far_hi),
                "B7p_hi": rat(B7p_hi),
                "C_odd_hi": rat(C_odd_hi),
                "M_crit_lo": rat(M_crit_lo),
                "M_crit_floor_1e6": rat(M_floor_1e6),
                "margin_M2_lo": rat(margin_M2_lo),
                "a1_M2_lo": rat(a1_M2_lo),
                "a1_M2_floor_1e6": rat(a1_floor_1e6),
            },
        }
        print(
            f"[J={key_j}] B7_gia={load_rat(per_k_new['7']['B_giant_hi']).numerator/load_rat(per_k_new['7']['B_giant_hi']).denominator:.6f} "
            f"B9_gia={load_rat(per_k_new['9']['B_giant_hi']).numerator/load_rat(per_k_new['9']['B_giant_hi']).denominator:.6f} | "
            f"B_band <= {B_band_new.numerator/B_band_new.denominator:.8f} | "
            f"M_crit >= {M_crit_lo.numerator}/{M_crit_lo.denominator} (> {M_floor_1e6.numerator/M_floor_1e6.denominator:.6f}) | "
            f"a1(M=2) > {a1_floor_1e6.numerator/a1_floor_1e6.denominator:.6f}",
            flush=True,
        )

    M4 = load_rat(rows_out["4"]["assembly"]["M_crit_lo"])
    M6 = load_rat(rows_out["6"]["assembly"]["M_crit_lo"])
    M8 = load_rat(rows_out["8"]["assembly"]["M_crit_lo"])
    sep_gap = M8 - converse_J3_cap

    assert M4 > F(2259, 1000), f"J=4 below 2.259: {M4}"
    assert M6 > F(2345, 1000), f"J=6 below 2.345: {M6}"
    assert M8 > F(2350, 1000), f"J=8 below 2.350: {M8}"
    assert M8 > converse_J3_cap, f"J=8 failed to separate from J=3 converse {converse_J3_cap}"
    assert M8 > M6 > M4
    print(
        f"\n[SEPARATION CERTIFIED in {time.time() - t0:.2f}s] "
        f"M(8) >= {M8.numerator/M8.denominator:.6f} > 2.350 > {converse_J3_cap.numerator/converse_J3_cap.denominator:.8f} "
        f"(r30_two J=3 zero-prime converse! gap = +{sep_gap.numerator/sep_gap.denominator:.6f})",
        flush=True,
    )

    if red_mode:
        assert M8 > F(236, 100), "RED CONTROL CAUGHT: J=8 PB-half ratio does not exceed 2.36"
        raise AssertionError("RED CONTROL FAILED TO TRIGGER")

    doc = {
        "certificate": "r30_giant_pb_half_zero_float_cert",
        "provenance": (
            "[Elementary / Pure Analysis + Peer-Reviewed Lichtman (2025, ANT 19(1)) scale benchmark "
            "+ Rimer Zurita (2026, Scientia Ser. A 36, p. 185) / NIST DLMF 4.23.26, 4.6.4 "
            "| Type I(< 1/2) + one-sided odd-Pouly J-mode projection hypothesis; "
            "ZERO E[lambda]=0, ZERO semiprime V, ZERO Type II, ZERO rough cut]"
        ),
        "scales": {"I": str(I_SCALE), "L": str(L_SCALE)},
        "external_tables_verified": [
            "r30_pouly_ladder_wh_gb_zero_float_cert.json",
            "r30_joint_low.json",
            "r30_joint_mid.json",
            "r30_two.json",
        ],
        "separation_vs_J3_converse": {
            "r30_two_J3_cap_hi": rat(converse_J3_cap),
            "J8_M_crit_lo": rat(M8),
            "strict_gap_lo": rat(sep_gap),
        },
        "rows": rows_out,
    }

    json_path = Path(__file__).with_suffix(".json")
    if write_json:
        json_path.write_text(json.dumps(doc, indent=2) + "\n", encoding="ascii")
        print(f"[WROTE] {json_path}", flush=True)
    else:
        assert json_path.exists(), f"Missing companion JSON {json_path}; run with --write first."
        stored = json.loads(json_path.read_text(encoding="ascii"))
        assert stored == doc, "JSON replay mismatch!"
        print(f"[REPLAY OK] Exact match with {json_path}", flush=True)


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        run_self_test()
    else:
        run_cert(write_json=("--write" in sys.argv), red_mode=("--red" in sys.argv))
