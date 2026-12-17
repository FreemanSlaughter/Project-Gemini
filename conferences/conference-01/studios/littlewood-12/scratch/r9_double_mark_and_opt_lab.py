#!/usr/bin/env python3
"""Round 9 Island 1 lab #2:
1. Exact audit of Afterglow 007 and Photon 009 (double-mark saving .000079, lam=1.463, z=1.0367).
2. Test extending double-marks to ALL (x, t) with x in [0.44, 1.00] and optimizing w*(x) <= 0.44
   (single + double mark combined gain!) and even x < 0.44!
3. Also check triple-mark potential and exact impact on 003 (max z) and 004 (max pair sum B).
"""

import math
import sys
sys.path.insert(0, '/home/brand/Repos/math/conference/studios/littlewood-12/scratch')
from r9_richert_quintuple_lab import bin_gain_exact


def build_F0_f0(h=0.0005, s_max=15.0):
    """High-precision linear sieve functions F_0(s) = F(s)/(2 e^gamma) and f_0(s) = f(s)/(2 e^gamma)."""
    N = int(round(s_max / h))
    step1 = int(round(1.0 / h))
    F0 = [0.0] * (N + 1)
    f0 = [0.0] * (N + 1)
    for i in range(1, N + 1):
        s = i * h
        if s <= 3.0:
            F0[i] = 1.0 / s
        else:
            # trapezoidal rule on (s F0)' = f0(s - 1)
            F0[i] = ((s - h) * F0[i - 1] + 0.5 * h * (f0[i - step1] + f0[i - step1 - 1])) / s
        if s <= 2.0:
            f0[i] = 0.0
        elif s <= 4.0:
            f0[i] = math.log(s - 1.0) / s
        else:
            f0[i] = ((s - h) * f0[i - 1] + 0.5 * h * (F0[i - step1] + F0[i - step1 - 1])) / s
    return h, F0, f0


def interp(arr, h, s):
    if s <= 0:
        return 0.0
    idx = s / h
    i = int(idx)
    if i >= len(arr) - 1:
        return arr[-1]
    frac = idx - i
    return arr[i] * (1.0 - frac) + arr[i + 1] * frac


def audit_007_and_009(h, F0, f0):
    print("=== 1. AUDIT OF AFTERGLOW 007 & PHOTON 009 ===")
    # Afterglow 007: lam=1.4627 in 004 (z=0.625, y=1.90, L=2.5)
    L, z, y = 2.5, 0.625, 1.90
    I4 = math.log(y / z) + (L / y - 1.0) * math.log((L - y) / (L - z))
    for label, lam in [("004 (1.462)", 1.462), ("007 (1.4627)", 1.4627), ("009 (1.463)", 1.463)]:
        pen7 = lam * (7.0 - 12.0 / y)
        pair_min = y * (2.0 - 1.0 / lam)
        m_unif = math.log(3.0) - lam * I4 + 0.70 * 2.5 * 0.0008984371
        m_unif_009 = (math.log(3.0) - lam * I4) / 2.5 + 0.70 * (0.0008984371 + 0.000079)
        print(f"  {label}: pen7={pen7:.7f}, pair_min={pair_min:.7f}, m(2|B|/L, R8)={m_unif:+.7f}, m(2|B|, +009)={m_unif_009:+.7f}")

    # Photon 009 double-mark integral check
    # Check Photon's 4 bin constants c_{ab}
    print("\n  Photon 009 bin lower-bound constants:")
    cuts = [(0.50, 0.60), (0.60, 0.70), (0.70, 0.80), (0.80, 0.88)]
    s_sum = 0.0
    for a, b in cuts:
        s_hi = (2.52 - a) / 0.44 - 1.0
        fp = (s_hi / (s_hi - 1.0) - math.log(s_hi - 1.0)) / (s_hi * s_hi)
        print(f"    [{a:.2f}, {b:.2f}]: s_hi={s_hi:.5f}, f0'(s_hi)={fp:.6f}")
    # Check Photon's formula 0.0024 * sum c_ab * 2(b-a)/(b+a)
    c_ph = [0.033, 0.049, 0.072, 0.103]
    ph_val = 0.0024 * sum(c * 2 * (b - a) / (b + a) for c, (a, b) in zip(c_ph, cuts))
    print(f"  Photon 009 lower sum = {ph_val:.8f} (claimed > 0.000079)")

    # Exact numerical integral of Photon 009's double-mark integral on [0.50, 0.88] x [0.44, 0.50]
    nx, nt = 380, 120
    dx = (0.88 - 0.50) / nx
    dt = (0.50 - 0.44) / nt
    exact_009 = 0.0
    exact_009_weighted = 0.0
    for ix in range(nx):
        x = 0.50 + (ix + 0.5) * dx
        wt = 1.0 if x < 0.625 else 1.463 * (1.0 - x / 1.90)
        for it in range(nt):
            t = 0.44 + (it + 0.5) * dt
            Lt = (8.0 - t) / 3.0
            s_new = (Lt - x - t) / t
            s_old = (2.5 - x - t) / t
            val = (interp(f0, h, s_new) - interp(f0, h, s_old)) / (t * t * x) * dx * dt
            exact_009 += val
            exact_009_weighted += wt * val
    print(f"  EXACT double-mark integral on [0.50, 0.88] x [0.44, 0.50]: {exact_009:.8f} (weighted for 004: {exact_009_weighted:.8f})")

    # Check 003 at z = 1.0367 with +0.000079
    z3, y3, lam3 = 1.0367, 2.23, 0.618
    I3 = math.log(y3 / z3) + (2.5 / y3 - 1.0) * math.log((2.5 - y3) / (2.5 - z3))
    bare3 = (math.log(2.5 / z3 - 1.0) - lam3 * I3) / 2.5
    print(f"  003 at z=1.0367: bare/2.5={bare3:+.8f}, +R8+009 = {bare3 + 0.0008984371 + 0.000079:+.8f}, +R8+exact009 = {bare3 + 0.0008984371 + exact_009:+.8f}")


def full_gain_profile(h, F0, f0, z_cut=1.05):
    """For each x in [0.15, 0.999], compare:
    (A) R8 030 single-mark gain at w = max(0.44, x/2)
    (B) R8 030 single-mark + double-mark at w = max(0.44, x/2) (using exact t in [w, min(x, 0.50, z_cut)])
    (C) OPTIMAL w*(x) in [max(0.20, x/2), min(x, 0.50)] combining single-mark + double-mark!
    Note: for x < z_cut, we bound S(A_P, x) (so t runs up to min(x, 0.50)).
          for x >= z_cut, we bound S(A_P, z_cut) (so t runs up to min(z_cut, 0.50)).
    """
    print(f"\n=== 2. FULL SINGLE + DOUBLE MARK GAIN PROFILE (z_cut={z_cut}) ===")
    dx = 0.005
    xs = [0.20 + (i + 0.5) * dx for i in range(int((1.00 - 0.20) / dx))]
    tot_A = 0.0
    tot_B = 0.0
    tot_C = 0.0
    tot_C_004w = 0.0  # weighted for 004 (z=0.625, y=1.90, lam=1.463)
    tot_B_004w = 0.0

    def gain_single(x, w):
        u = max(0.5 * x, w)
        if u >= 0.5:
            return 0.0
        L1 = (8.0 - u) / 3.0
        return (interp(F0, h, (2.5 - x) / w) - interp(F0, h, (L1 - x) / w)) / (x * w)

    def gain_double(x, w, t_hi):
        if t_hi <= w:
            return 0.0
        nt = 40
        dt = (t_hi - w) / nt
        s = 0.0
        for it in range(nt):
            t = w + (it + 0.5) * dt
            u = max(0.5 * x, t)
            if u >= 0.5:
                continue
            L2 = (8.0 - u) / 3.0
            s += (interp(f0, h, (L2 - x - t) / t) - interp(f0, h, (2.5 - x - t) / t)) / (x * t * t) * dt
        return s

    sample_rows = []
    for x in xs:
        t_hi = min(x, z_cut, 0.50)
        # (A) and (B) on R8 range x >= 0.44
        gA = 0.0
        gB = 0.0
        if x >= 0.44:
            w0 = max(0.44, 0.5 * x)
            gA = gain_single(x, w0)
            gB = gA + gain_double(x, w0, t_hi)

        # (C) optimize w in [max(0.20, 0.5*x), min(x, 0.50)]!
        # Wait: can w be < 0.5*x? Sure, let's test w from 0.25 up to t_hi!
        w_lo = max(0.22, 0.5 * x)
        w_hi = min(x, 0.50, z_cut)
        best_g = 0.0
        best_w = w_hi
        if w_hi > w_lo:
            nw = 24
            for iw in range(nw + 1):
                w = w_lo + (w_hi - w_lo) * iw / nw
                g = gain_single(x, w) + gain_double(x, w, t_hi)
                if g > best_g:
                    best_g = g
                    best_w = w
        else:
            # x >= 0.44 and w_lo >= w_hi means w = 0.5*x (only if 0.5*x <= t_hi)
            if 0.5 * x <= t_hi:
                best_g = gain_single(x, 0.5 * x)
                best_w = 0.5 * x

        tot_A += gA * dx
        tot_B += gB * dx
        tot_C += best_g * dx
        wt004 = 1.0 if x < 0.625 else max(0.0, 1.463 * (1.0 - x / 1.90))
        tot_B_004w += wt004 * gB * dx
        tot_C_004w += wt004 * best_g * dx
        if abs((x - 0.0025) * 10 - round((x - 0.0025) * 10)) < 0.01 and x >= 0.30:
            sample_rows.append((x, gA, gB, best_g, best_w))

    print("  Sample x profile (gA = R8 single, gB = R8 single+double@0.44, gC = opt w*(x) single+double):")
    for x, gA, gB, gC, bw in sample_rows:
        print(f"    x={x:.3f}: gA={gA:.6f}, gB={gB:.6f}, gC={gC:.6f} (w*={bw:.3f}, g1={gain_single(x,bw):.6f}, g2={gain_double(x,bw,min(x,z_cut,0.50)):.6f})")

    print(f"\n  TOTAL UNWEIGHTED GAINS (in R8 016 units = 2|B_d|):")
    print(f"    (A) R8 030 single-mark (x in [0.44, 1.00]):          {tot_A:.8f}")
    print(f"    (B) R8 single + double at w=max(0.44, x/2):          {tot_B:.8f} (+{tot_B - tot_A:.8f} over R8!)")
    print(f"    (C) OPTIMAL w*(x) = x/2 single + double (x>=0.20):   {tot_C:.8f} (+{tot_C - tot_A:.8f} over R8!)")
    print(f"  WEIGHTED FOR 004 (2.5 * weighted gain, in 2|B|/L units):")
    print(f"    (B) w=max(0.44, x/2):  2.5*wg = {2.5*tot_B_004w:.8f}")
    print(f"    (C) optimal w*(x):     2.5*wg = {2.5*tot_C_004w:.8f}")

    # What z does (C) reach in 003? And what pair_min B does (C) reach in 004?
    # Check 003 max z:
    y3, lam3 = 2.23, 0.618
    for z_i in range(10365, 10430, 1):
        z3 = z_i / 10000.0
        I3 = math.log(y3 / z3) + (2.5 / y3 - 1.0) * math.log((2.5 - y3) / (2.5 - z3))
        bare3 = (math.log(2.5 / z3 - 1.0) - lam3 * I3) / 2.5
        if bare3 + tot_C < 0:
            print(f"  003 with (C) reaches z = {(z_i-1)/10000.0:.4f} d! (at y=2.23, lam=0.618)")
            break

    # Check 004 max pair_min B (also checking Afterglow 007 ceiling L*(1+tanh(G/2))):
    G_C = 2.5 * tot_C_004w
    print(f"  Afterglow 007 theoretical ceiling L*(1+tanh(G/2)) for G={G_C:.6f}: B < {2.5*(1+math.tanh(G_C/2)):.6f} d!")
    # Exact 004 scan for highest pair_min with (C)
    best_B = (0.0, None)
    for y_i in range(1895, 1905):
        y4 = y_i / 1000.0
        lam_min = 1.0001 / (7.0 - 12.0 / y4)
        for dlam in range(0, 50):
            lam4 = lam_min + dlam * 0.0002
            z4 = 0.625
            I4 = math.log(y4 / z4) + (2.5 / y4 - 1.0) * math.log((2.5 - y4) / (2.5 - z4))
            bare4 = math.log(3.0) - lam4 * I4
            # approx weighted gain scaled gently with lam4/1.463
            # recompute quickly? Even simpler: use tot_C_004w as lower bound when lam4 >= 1.463 and y4 >= 1.90
            if lam4 >= 1.463 and y4 >= 1.90:
                marg = bare4 + G_C
                if marg > 0.0001:
                    B = y4 * (2.0 - 1.0 / lam4)
                    if B > best_B[0]:
                        best_B = (B, (y4, lam4, marg, 12 - y4*(4-1/lam4)))
    print(f"  004 with (C) reaches pair_min B = {best_B[0]:.6f} d! params={best_B[1]}")


if __name__ == "__main__":
    h, F0, f0 = build_F0_f0()
    audit_007_and_009(h, F0, f0)
    full_gain_profile(h, F0, f0, z_cut=1.05)
