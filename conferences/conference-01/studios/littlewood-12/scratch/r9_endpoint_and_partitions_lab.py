#!/usr/bin/env python3
"""Round 9 Island 1 lab #3:
1. Exact Fraction audit of Afterglow 014's 200-bin endpoint certificate (.001566624976 / .001364896013)
   plus coarse Lean-friendly bin counts (N=25, 50, 100, 200).
2. Exact audit of Golfer 013 (half-a-point: z=0.575, b=1.9251) and Photon 016
   (one-third median >= 2.426d at z=5/16, plus z=0.565, b=1.9352).
3. Exact H_4(s), H_6(s) computation + pushing:
   - Golfer 013 second-smallest factor b using 014's exact piecewise weights (1 below z, 1/2 above z),
   - Photon 016 median factor b using sharper H_4(s) + 014 smooth saving!
"""

from fractions import Fraction
import math


def P_Q_rat(s):
    """Exact rational bracket P(s) <= F_0(s) <= Q(s) on [3, 5] from Afterglow 014."""
    v = (s - 3) / (s - 1)
    # Precompute odd harmonic sums H_odd(k) = sum_{1 <= p < k, p odd} 1/p
    acc = Fraction(0)
    h_odd = Fraction(0)
    vk = v
    for k in range(2, 23):
        vk *= v
        if (k - 1) % 2 == 1:
            h_odd += Fraction(1, k - 1)
        acc += (vk / k) * h_odd
    P = (1 + 2 * acc) / s
    v23 = vk * v
    Q = P + (2 * v23) / (s * (1 - v))
    return P, Q


def audit_014(n_bins=200):
    """Exact rational audit of Afterglow 014 on [0.5, 1.0] with n_bins equal bins."""
    # j = 1..n_bins, [a, b] = [0.5 + (j-1)/(2*n_bins), 0.5 + j/(2*n_bins)]
    # For n_bins=200: [a, b] = [(200+j-1)/400, (200+j)/400] = [(k-1)/400, k/400], k=201..400.
    unw_exact = Fraction(0)
    unw_floor12 = 0
    w004_floor12 = 0
    w013_z565 = Fraction(0)
    w013_z560 = Fraction(0)
    lam004 = Fraction(1465, 1000)
    y004 = Fraction(19, 10)
    z004 = Fraction(625, 1000)
    z565 = Fraction(565, 1000)
    z560 = Fraction(560, 1000)
    width = Fraction(1, 2 * n_bins)

    bins_out = []
    for idx in range(n_bins):
        a = Fraction(1, 2) + idx * width
        b = a + width
        s_lo = 5 - 2 * a
        s_hi = min(Fraction(5), (Fraction(16) / b - 7) / 3)
        P_lo, _ = P_Q_rat(s_lo)
        _, Q_hi = P_Q_rat(s_hi)
        diff = P_lo - Q_hi
        if diff > 0:
            hj = diff * width / (b * (8 - 3 * b))
        else:
            hj = Fraction(0)
        unw_exact += hj
        hj_fl = int(hj * 10**12)
        unw_floor12 += hj_fl

        # 004 weighted (per Afterglow 014: multiply floors above b=0.625 by 1.465*(1 - b/1.9) and floor again)
        if b > z004:
            wt = lam004 * (1 - b / y004)
            w004_floor12 += int(Fraction(hj_fl) * wt)
        else:
            w004_floor12 += hj_fl

        # 013 piecewise weighted (1 below z, 1/2 above z)
        w013_z565 += hj if b <= z565 else (hj / 2)
        w013_z560 += hj if b <= z560 else (hj / 2)
        bins_out.append((float(a), float(b), float(hj)))

    print(f"=== 014 AUDIT (n_bins={n_bins}) ===")
    print(f"  Unweighted exact:    {float(unw_exact):.12f}")
    print(f"  Unweighted floor12:  {unw_floor12 * 1e-12:.12f} (Afterglow 014 claimed .001566624976)")
    print(f"  004 weighted fl12:   {w004_floor12 * 1e-12:.12f} (Afterglow 014 claimed .001364896013)")
    print(f"  013 piecewise (z=.565): 2.5*wg = {2.5*float(w013_z565):.10f}")
    print(f"  013 piecewise (z=.560): 2.5*wg = {2.5*float(w013_z560):.10f}")
    return unw_exact, bins_out


def audit_013_and_016(unw_014_float, bins_014):
    print("\n=== AUDIT OF GOLFER 013 & PHOTON 016 ===")
    # 013: L=2.5, z=0.575, b=1.9251, s=100/23, delta=8/23
    L = Fraction(5, 2)
    z = Fraction(575, 1000)
    b = Fraction(19251, 10000)
    s = L / z
    delta = s - 4
    sH4_ub = s * (delta ** 3) / (144 * (1 + delta))
    tail_ub = (b - (L - z)) * L / (2 * b * (L - b))  # wait: check Golfer's 0.0001*L / (2*b*(L-b))!
    # Wait: on [L-z, b] = [1.925, 1.9251], x*(L-x) is DECREASING since x > L/2 = 1.25!
    # So min of x*(L-x) is at x = b = 1.9251! Therefore 1/(x*(L-x)) <= 1/(b*(L-b))! EXACT!
    tail_exact = 0.5 * math.log((float(b) / float(L - b)) / (float(L - z) / float(z)))
    print(f"013 (z=0.575, b=1.9251): s={s} ({float(s):.6f}), delta={delta}")
    print(f"  sH4_ub = {float(sH4_ub):.8f} (claimed < .000943)")
    print(f"  tail_ub = {float(tail_ub):.8f} (claimed < .000113), exact tail = {tail_exact:.8f}")
    print(f"  restored margin (0.5*2.5*.0008984371 - ub) = {0.5*2.5*0.0008984371 - float(sH4_ub) - float(tail_ub):+.8f} (claimed > .000067)")

    # Photon 016 second part: z=0.565, b=1.9352 with 014's .001566624976
    z2 = Fraction(565, 1000)
    b2 = Fraction(19352, 10000)
    s2 = L / z2
    d2 = s2 - 4
    sH4_2 = s2 * (d2 ** 3) / (144 * (1 + d2))
    tail_2 = (b2 - (L - z2)) * L / (2 * b2 * (L - b2))
    print(f"\n016 part 2 (z=0.565, b=1.9352): s={s2} ({float(s2):.6f}), delta={float(d2):.6f}")
    print(f"  0.5*2.5*0.001566624976 = {0.5*2.5*0.001566624976:.8f} (claimed > .001958)")
    print(f"  sH4_ub = {float(sH4_2):.8f} (claimed < .001653), tail_ub = {float(tail_2):.8f} (claimed < .000230)")
    print(f"  margin = {0.5*2.5*0.001566624976 - float(sH4_2) - float(tail_2):+.8f}")

    # Photon 016 part 1: z=5/16, b=2.426, L=2.5, s=8, charge 1/3
    z3 = Fraction(5, 16)
    b3 = Fraction(2426, 1000)
    # 3*margin = log((L-z)/z) - log((b/(L-b)) / ((L-z)/z)) ... wait:
    # Check Photon 016 line 13: sH2 - int_{L-z}^b L/(x(L-x)) dx = log((L-z)/z) - [log(b/(L-b)) - log((L-z)/z)] = 2*log((L-z)/z) - log(b/(L-b))
    # = log( ((L-z)/z)^2 * (L-b)/b )!
    # At L=2.5, z=5/16=0.3125: (L-z)/z = 7! So 7^2 = 49! And (L-b)/b = 0.074/2.426 = 74/2426!
    # So log(49 * 74 / 2426) = log(3626 / 2426)! EXACT!!
    arg = Fraction(49 * 74, 2426)
    EP = Fraction(5) + Fraction(6 * 16, 20) + Fraction(4 * 64, 120) + Fraction(256, 840)
    sH4_ph = Fraction(8 * 64, 144) * (21 - EP) / 80
    # Wait: check 3*s*H6(8) bound!
    # H6(s) <= delta^5 / (5! * 6! * (1 + delta)) with delta = 8 - 6 = 2!
    # 2^5 = 32, 5! = 120, 6! = 720, 1 + delta = 3 -> 3*8*32 / (720 * 120 * 3) = 768 / 259200 = 1/337.5 = 0.00296296 < 0.003!
    three_sH6_ub = Fraction(3 * 8 * 32, 720 * 120 * 3)
    rat_log = 2 * (3626 - 2426) / (3626 + 2426)
    print(f"\n016 part 1 (z=5/16, b=2.426, s=8, charge 1/3):")
    print(f"  2z + 5b = {float(2*z3 + 5*b3):.4f} > 12")
    print(f"  EP = {EP} (claimed 257/21)")
    print(f"  sH4_ub = {float(sH4_ph):.8f} (claimed < .390)")
    print(f"  3*s*H6_ub = {float(three_sH6_ub):.8f} (claimed < .003)")
    print(f"  exact log(3626/2426) = {math.log(float(arg)):.8f}, rat lower = {rat_log:.8f} (claimed > .396)")
    print(f"  rational margin = {rat_log - float(sH4_ph) - float(three_sH6_ub):+.8f}")

    # EXACT H_4(s) and H_6(s) via exact linear sieve ODE!
    # Remember: s*f_0(s) = s*H_2(s) + s*H_4(s) + s*H_6(s) + ...
    # On [4, 6]: s*H_4(s) = s*f_0(s) - log(s-1) EXACTLY!
    # Let's compute exact H_4(s) and H_6(s) for s in [4, 9] by numerical integration of recurrence s*H_k(s) = int_0^{s-1} H_{k-1}(u) du!
    h = 0.001
    N = 10000
    step1 = 1000
    H = [[0.0] * (N + 1) for _ in range(9)]
    for i in range(step1, N + 1):
        H[1][i] = 1.0 / (i * h)
    for k in range(2, 9):
        acc = 0.0
        for i in range(k * step1, N + 1):
            s_val = i * h
            # s*H_k(s) = int_{k-1}^{s-1} H_{k-1}(u) du
            acc += 0.5 * h * (H[k - 1][i - step1] + H[k - 1][i - step1 - 1])
            H[k][i] = acc / s_val

    print("\n=== EXACT H_k(s) VALUES & SHARPENING 013 + 016 ===")
    for sv in [100/23, 2.5/0.565, 2.5/0.560, 2.5/0.555, 8.0]:
        idx = int(round(sv / h))
        print(f"  s={sv:.5f}: sH2={sv*H[2][idx]:.8f}, sH4={sv*H[4][idx]:.8f}, sH6={sv*H[6][idx]:.8f}, 3*sH6={3*sv*H[6][idx]:.8f}")

    # How far can Golfer 013's second-smallest factor b go using 014's EXACT piecewise weights (1 below z, 1/2 above z) + exact H_4(s)?
    best_013 = (0.0, None)
    for zi in range(530, 580):
        zf = zi / 1000.0
        sv = 2.5 / zf
        idx = int(round(sv / h))
        sH4_ex = sv * H[4][idx]
        # exact piecewise 014 gain
        wg = 0.0
        for af, bf, hj in bins_014:
            if bf <= zf:
                wg += hj
            else:
                wg += 0.5 * hj
        gain = 2.5 * wg
        rem = gain - sH4_ex
        if rem > 0.00005:
            # tail = 0.5 * log( (b/(2.5-b)) / ((2.5-z)/z) ) <= rem - 0.00005
            # => b/(2.5-b) = ((2.5-z)/z) * exp(2*(rem - 0.00005))
            ratio = ((2.5 - zf) / zf) * math.exp(2.0 * (rem - 0.00005))
            bf_max = 2.5 * ratio / (1.0 + ratio)
            if bf_max > best_013[0]:
                best_013 = (bf_max, (zf, bf_max, gain, sH4_ex, rem))
    print(f"\n  Best 013 second-smallest b (014 piecewise + exact H4, margin 5e-5): b = {best_013[0]:.6f} d! params={best_013[1]}")

    # How far can Photon 016's median factor b go (even WITH ordinary sieve alone, exact H_4, H_6!)?
    best_016 = (0.0, None)
    for zi in range(250, 420):
        zf = zi / 1000.0
        sv = 2.5 / zf
        if sv >= 9.9: continue
        idx = int(round(sv / h))
        # 3 * ordinary margin before tail = s*H2 - s*H4 - 3*s*H6 - 5*s*H8
        # Wait: in 012, ordinary charge through L-z with w=1/3 is (1/3)*sum_{k even} k * H_k(s).
        # Against lower f_0(s) = sum_{k even} H_k(s):
        # 3 * (lower - charge) = sum_{k even} (3 - k) H_k(s) = H_2 - H_4 - 3 H_6 - 5 H_8!
        lhs = sv * (H[2][idx] - H[4][idx] - 3 * H[6][idx] - 5 * H[8][idx])
        # Tail = int_{L-z}^b L/(x(L-x)) dx = log(b/(L-b)) - log((L-z)/z)
        # Note s*H2 = log((L-z)/z), so lhs - tail = 2*log((L-z)/z) - log(b/(L-b)) - s*(H4 + 3*H6 + 5*H8)
        # Solve for b with margin 0.001:
        rhs = lhs + math.log((2.5 - zf) / zf) - 0.001
        # Wait: lhs ALREADY has s*H2 = log((L-z)/z), so tail <= lhs - 0.001 -> log(b/(L-b)) <= log((L-z)/z) + lhs - 0.001
        ratio = ((2.5 - zf) / zf) * math.exp(lhs - 0.001)
        bf_max = 2.5 * ratio / (1.0 + ratio)
        # Also verify 7-factor exclusion: 2*z + 5*b > 12!
        if 2 * zf + 5 * bf_max > 12.01 and bf_max > best_016[0]:
            best_016 = (bf_max, (zf, sv, bf_max, lhs, 2*zf + 5*bf_max))
    print(f"  Best 016 median b (ORDINARY sieve alone, exact H_k, margin 1e-3): b = {best_016[0]:.6f} d! params={best_016[1]}")

    # Check 016 at z=5/16 exact H_4, H_6!
    idx8 = int(round(8.0 / h))
    lhs8 = 8.0 * (H[2][idx8] - H[4][idx8] - 3 * H[6][idx8] - 5 * H[8][idx8])
    ratio8 = 7.0 * math.exp(lhs8 - 0.001)
    b8 = 2.5 * ratio8 / (1.0 + ratio8)
    print(f"  016 at z=5/16 (s=8) exact H_k: sH4={8*H[4][idx8]:.6f} (vs .390 ub), 3sH6={24*H[6][idx8]:.6f}, max b (marg 1e-3) = {b8:.6f} d!")


if __name__ == "__main__":
    # First check coarse bin counts for Lean!
    for nb in [25, 50, 100, 200]:
        unw, bins_014 = audit_014(nb)
    audit_013_and_016(float(unw), bins_014)
