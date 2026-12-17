#!/usr/bin/env python3
"""Exact N_4(d, m) moment computation for Afterglow 011 / Photon 012-013,
plus exact audit & continuous optimization of the Buchstab roughness gain in 016-019!
"""

import math
import time


def poly_mul_int(a, b):
    # Polynomials over F_3 represented as tuples of coeffs
    out = [0] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ca:
            for j, cb in enumerate(b):
                if cb:
                    out[i + j] = (out[i + j] + ca * cb) % 3
    while out and out[-1] == 0:
        out.pop()
    return tuple(out)


def poly_add_int(a, b):
    n = max(len(a), len(b))
    out = [0] * n
    for i in range(n):
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        out[i] = (va + vb) % 3
    while out and out[-1] == 0:
        out.pop()
    return tuple(out)


def exact_N4(d, m):
    """Exact count of (a1, a2, a3, a4 in V_m\\{0}, U1..U4 monic deg d) with
    a1 + a2 = a3 + a4 and a1 U1^2 + a2 U2^2 = a3 U3^2 + a4 U4^2.
    """
    t0 = time.time()
    # Generate nonzero a in V_m and monic U of deg d, precompute U^2
    as_list = []
    for x in range(1, 3 ** m):
        c = []
        v = x
        for _ in range(m):
            c.append(v % 3)
            v //= 3
        while c and c[-1] == 0:
            c.pop()
        as_list.append(tuple(c))
    u2_list = []
    for x in range(3 ** d):
        c = []
        v = x
        for _ in range(d):
            c.append(v % 3)
            v //= 3
        c.append(1)
        u2_list.append(poly_mul_int(c, c))

    # Pack polynomial tuple over F_3 into an int base 3 for super-fast hashing/addition!
    def to_int(p):
        val = 0
        pw = 1
        for c in p:
            val += c * pw
            pw *= 3
        return val

    # Precompute all pairs (a, a * U^2)
    # Better: group by a1, a2 -> S = a1 + a2!
    # Wait: even simpler, represent a*U^2 as tuple padded to length 2d+m (or int via F_3 coeffs).
    # Actually tuples of length 2d+m are fast in Python if we only have <= 531k pairs?
    # Let's precompute aU2 for all (a, U) -> only 3^{m+d} entries!
    aU2 = []
    for a in as_list:
        for u2 in u2_list:
            aU2.append((a, poly_mul_int(a, u2)))

    # Bucket (a1 + a2, a1 U1^2 + a2 U2^2)
    buckets = {}
    for a1, p1 in aU2:
        for a2, p2 in aU2:
            S = poly_add_int(a1, a2)
            P = poly_add_int(p1, p2)
            key = (S, P)
            buckets[key] = buckets.get(key, 0) + 1

    N4_all = 0
    N4_S0 = 0
    for (S, P), cnt in buckets.items():
        sq = cnt * cnt
        N4_all += sq
        if not S:
            N4_S0 += sq
    N4_Snz = N4_all - N4_S0
    t_scale = 3 ** (2 * d + 2 * m)
    b_scale = 3 ** (d + 4 * m)
    dt = time.time() - t0
    print(
        f"  (d={d}, m={m}): N4={N4_all:12d} (S=0: {N4_S0:10d}, S!=0: {N4_Snz:12d}) | "
        f"N4/3^(2d+2m)={N4_all/t_scale:7.3f} | N4/3^(d+4m)={N4_all/b_scale:7.4f} | log3(N4)-(2d+2m)={math.log(N4_all,3)-(2*d+2*m):+.3f} ({dt:.2f}s)"
    )


def audit_buchstab():
    """Exact high-precision F_0(s) = F_sieve(s) / (2 e^gamma) on [1, 7] via ODE,
    auditing 016, 017, 018, 019 and finding optimal y*(x) ceiling for 5L'+y=13 and 3L'+y=8!
    """
    # Standard kappa=1 linear sieve:
    # For 1 <= s <= 3: F_0(s) = 1/s
    # For 2 <= s <= 4: f_0(s) = log(s - 1) / s
    # For s >= 3: (s F_0(s))' = f_0(s - 1)
    # For s >= 4: (s f_0(s))' = F_0(s - 1)
    # Compute on fine grid h = 0.0005 from s = 0 to s = 10 using RK4!
    h = 0.0005
    N = int(10.0 / h)
    F0 = [0.0] * (N + 1)
    f0 = [0.0] * (N + 1)
    for i in range(1, N + 1):
        s = i * h
        if s <= 3.0 + 1e-12:
            F0[i] = 1.0 / s
        if 2.0 <= s <= 4.0 + 1e-12:
            f0[i] = math.log(s - 1.0) / s if s > 2.0 else 0.0
    # Integrate for s > 3: s*F0(s) = 1 + int_3^s f0(u - 1) du, and for s > 4: s*f0(s) = log(3) + int_4^s F0(u - 1) du
    sF = 1.0
    sf = math.log(3.0)
    step1 = int(round(1.0 / h))
    for i in range(int(round(3.0 / h)) + 1, N + 1):
        s = i * h
        # Trapezoid rule using f0 at (i-1-step1) and (i-step1)
        sF += 0.5 * h * (f0[i - 1 - step1] + f0[i - step1])
        F0[i] = sF / s
        if i > int(round(4.0 / h)):
            sf += 0.5 * h * (F0[i - 1 - step1] + F0[i - step1])
            f0[i] = sf / s

    def eval_F0(s):
        if s <= 3.0:
            return 1.0 / s
        idx = s / h
        i = int(idx)
        if i >= N:
            return F0[N]
        frac = idx - i
        return F0[i] * (1.0 - frac) + F0[i + 1] * frac

    def eval_neg_F0p(s):
        # -F0'(s) = (F0(s) - f0(s - 1)) / s
        if s <= 3.0:
            return 1.0 / (s * s)
        idx = s / h
        i = int(idx)
        f_prev = f0[i - step1] * (1.0 - (idx - i)) + f0[i + 1 - step1] * (idx - i)
        return (eval_F0(s) - f_prev) / s

    print("\n=== Exact Audit of 016, 017, 018, 019 Buchstab Roughness Gains ===")
    # Check Photon 018 table of -F0'(s) at upper endpoints s = (2.5059 - x) / 0.47
    for x in [0.86, 0.78, 0.70, 0.62, 0.54]:
        s = (2.5059 - x) / 0.47
        print(f"  018 check x={x:.2f}: s={s:.4f}, exact -F0'(s)={eval_neg_F0p(s):.6f}")
    for x in [0.94, 0.96]:
        y = 0.48 if x == 0.94 else 0.49
        Lp = 2.5039 if x == 0.94 else 2.5019
        s = (Lp - x) / y
        print(f"  019 check x={x:.2f} (y={y:.2f}): s={s:.4f}, exact -F0'(s)={eval_neg_F0p(s):.6f}")

    # Exact continuous integrals for:
    # (a) 017 moving cut y=x/2 on [5/6, 1], 5L'+y=13
    # (b) Optimal y*(x) >= x/2 on [0.25, 1.0] for 5L'+y=13 (014 proved!)
    # (c) Optimal y*(x) >= x/2 on [0.25, 1.0] for 3L'+y=8 (if N_4 = 3^{2d+2m}!)
    def opt_gain(L_func, x_lo=0.25, x_hi=1.0, nx=600):
        dx = (x_hi - x_lo) / nx
        tot = 0.0
        for i in range(nx):
            x = x_lo + (i + 0.5) * dx
            # Maximize [F0((2.5 - x)/y) - F0((L'(y) - x)/y)] / y over y in [max(x/2, 0.05), min(0.5, (2.5-x)/3.0)]
            y_min = x / 2.0
            y_max = min(0.50, (2.5 - x) / 2.0)  # allow s >= 2? Wait: F0(s) is 1/s for s<=3, so F0(s) decreases for ALL s>=1!
            # Wait: can we reopen at y where (2.5 - x)/y <= 3? NO! On (L - x)/y <= 3, F_0(s) = 1/s, so wait:
            # F_0(s) = 1/s IS STILL DECREASING for s in [1, 3]! Does Buchstab upper sieve F_0(s) = 1/s hold for s in [1, 3]?
            # YES! In linear sieve kappa=1, F(s) = 2 e^gamma / s for 1 <= s <= 3!
            # Wait: check y <= x (since we reopen at y <= x, as x is the LEAST prime, so the second mark has degree <= x, and we only need y <= x to avoid double-counting or keep y <= x)!
            # Actually in 016, we reopen at y with y <= x (so any prime in (y, x] is NOT in the first upper sieve? Wait: P of deg x is the LEAST prime, so F/P has NO prime < x! Wait: we want to exclude primes < x, and we reopen Buchstab at y < x so primes in [y, x) are subtracted by lower sieve while primes < y are sifted by upper sieve at level L' - x!).
            # YES! For the upper sieve on P(y) to have s = (L - x)/y >= 3 (or even >= 1!), we need y <= x AND y >= x/2 (so max(x/2, y) = y)!
            best = 0.0
            # Restrict strictly to s_old = (2.5 - x)/y >= 3.0 as in 016-019 first, AND also check s_old >= 1.0!
            for j in range(1, 100):
                y = y_min + (x - y_min) * (j / 100.0)
                if y >= 0.50:
                    continue
                Lp = L_func(y)
                if Lp <= 2.5:
                    continue
                s0 = (2.5 - x) / y
                s1 = (Lp - x) / y
                if s0 < 1.0:
                    continue
                val = (eval_F0(s0) - eval_F0(s1)) / y
                if val > best:
                    best = val
            tot += (best / x) * dx
        # Convert gain G into roughness delta: int_{1.25}^{1.25+delta} dx/(x(2.5-x)) = G -> delta ~ 1.5625 * G
        delta_z = 1.5625 * tot
        return tot, 1.25 + delta_z

    g_13, z_13 = opt_gain(lambda y: (13.0 - y) / 5.0, x_lo=0.20, x_hi=1.0)
    g_8, z_8 = opt_gain(lambda y: (8.0 - y) / 3.0, x_lo=0.20, x_hi=1.0)
    # Also check strictly s0 >= 3.0 only
    def opt_gain_s3(L_func, x_lo=0.20, x_hi=1.0, nx=600):
        dx = (x_hi - x_lo) / nx
        tot = 0.0
        for i in range(nx):
            x = x_lo + (i + 0.5) * dx
            y_min = x / 2.0
            best = 0.0
            for j in range(1, 100):
                y = y_min + (x - y_min) * (j / 100.0)
                if y >= 0.50:
                    continue
                Lp = L_func(y)
                if Lp <= 2.5:
                    continue
                s0 = (2.5 - x) / y
                s1 = (Lp - x) / y
                if s0 < 3.0:
                    continue
                val = (eval_F0(s0) - eval_F0(s1)) / y
                if val > best:
                    best = val
            tot += (best / x) * dx
        return tot, 1.25 + 1.5625 * tot

    g_13_s3, z_13_s3 = opt_gain_s3(lambda y: (13.0 - y) / 5.0)
    g_8_s3, z_8_s3 = opt_gain_s3(lambda y: (8.0 - y) / 3.0)
    print(f"  Continuous opt (s>=3, 5L'+y=13, 014): gain={g_13_s3:.6f} -> z = {z_13_s3:.5f} d")
    print(f"  Continuous opt (s>=1, 5L'+y=13, 014): gain={g_13:.6f} -> z = {z_13:.5f} d")
    print(f"  Continuous opt (s>=3, 3L'+y=8,  8/3): gain={g_8_s3:.6f} -> z = {z_8_s3:.5f} d")
    print(f"  Continuous opt (s>=1, 3L'+y=8,  8/3): gain={g_8:.6f} -> z = {z_8:.5f} d")


if __name__ == "__main__":
    print("=== Exact N_4(d, m) Moment Check for Afterglow 011 / Photon 012-013 ===")
    for d, m in [(1, 1), (2, 1), (2, 2), (3, 1), (3, 2)]:
        exact_N4(d, m)
    audit_buchstab()
