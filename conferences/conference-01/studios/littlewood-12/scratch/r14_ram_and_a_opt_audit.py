#!/usr/bin/env python3
"""
Round 14, Island 4 Turn 2 Audit (Sheaf-Transom):
1. Audit hidden L'_0 = O(a B^2) scalar-sphere period inside base/arithmetic.tex
   and exact savings from Theorems A1-A3 (O(a^3 B^5) -> O(a^2 B^2 log B), -3 sqrt(n) bits).
2. Exact a-rebalancing optimization for Tier 1 (45 a vs 2 n / a) and Tier 2/3 (5 a vs 2 n / a).
3. Exact RAM vs Time Pareto frontier at n = 64, 128, 256, 512, 2048, 16384
   (both bare K = 4 Y^2 floor and exact base/tate.tex K = 128 s^2 e_0).
4. Watt-year physical floor using Landauer limit (3e-21 J/op at 300 K) and modern 3nm ASIC (~1e-12 J/op).
"""
import math


def log2_ball_vol(d, R):
    return (0.5 * d * math.log(math.pi) + d * math.log(R) - math.lgamma(0.5 * d + 1.0)) / math.log(2.0)


def audit_a_rebalancing():
    print("=== 1. Exact a-Rebalancing Law (Tier 1: 45*a vs 2*n/a; Tier 2/3: 5*a vs 2*n/a) ===")
    for n in [256, 2048, 16384, 200000]:
        sq = math.sqrt(n)
        d_t1 = math.ceil(math.sqrt(12.0 * n / math.ceil(math.log2(n))))
        a_std = math.ceil(sq)
        a_opt_t1 = max(d_t1, round(math.sqrt(2.0 * n / 45.0)))
        c_std_t1 = 45.0 * a_std + 2.0 * (n / a_std)
        c_opt_t1 = 45.0 * a_opt_t1 + 2.0 * (n / a_opt_t1)

        a_opt_t3 = max(2, round(math.sqrt(2.0 * n / 5.0)))
        c_std_t3 = 5.0 * a_std + 2.0 * (n / a_std)
        c_opt_t3 = 5.0 * a_opt_t3 + 2.0 * (n / a_opt_t3)
        print(f"  n={n:6d}: Tier1 a={a_std:3d}->{a_opt_t1:3d} ({c_std_t1:6.0f}->{c_opt_t1:6.0f} b, save {c_std_t1-c_opt_t1:5.0f} b) | "
              f"Tier3 a={a_std:3d}->{a_opt_t3:3d} ({c_std_t3:5.0f}->{c_opt_t3:5.0f} b, save {c_std_t3-c_opt_t3:4.0f} b)")


def audit_little_bird_pareto():
    # Exact bit-ops AND RAM bytes across n = 64, 128, 256, 512, 2048, 16384
    # Compare:
    # (1) Honest Base Preprint (with hidden L'_0 = J_*+1 = a B^2/4 included -> 5*log2(B)!)
    # (2) Papers 01-08 + Theorems A1-A3 (Tier 3 physical m-ball, alpha=12, Sphere DFT hoisted: 2*log2(B))
    # (3) Papers 01-08 + Theorems A1-A3 (Tier 3, LOW-RAM M_batch=1: 4*log2(B))
    # (4) Ultimate Steelman Floor (hypothetical 4^s + c=sqrt(12) + s=a + zero lemma:short + zero outer B!)
    print("\n=== 2. Honest Little Bird vs Reality Table (Ops = 2^X, RAM in bytes, ASIC Watt-Years) ===")
    # 1 watt-year = 3.15576e7 J. Modern ASIC ~ 1e-12 J/op -> 3.15576e19 ops / watt-year ~ 2^{64.77} ops/W-yr.
    # Landauer 300K limit ~ 2.87e-21 J/bit-erasure -> 1.10e28 ops / watt-year ~ 2^{93.15} ops/W-yr.
    LOG2_OPS_PER_WYR_ASIC = math.log2(3.15576e7 / 1e-12)      # 64.77
    LOG2_OPS_PER_WYR_LANDAUER = math.log2(3.15576e7 / 2.87e-21)  # 93.15

    for n in [64, 128, 256, 512, 2048, 16384]:
        rho = 0.5 * n
        print(f"\n--- n = {n} bits (Pollard rho = 2^{rho:.0f} ops, < 1 MB RAM) ---")
        for mode in ["base_honest", "t3_p08_hoist", "t3_p08_lowram", "steelman_dream"]:
            best = (1e99, None)
            a_min = max(2, int(0.3 * math.sqrt(n)))
            a_max = max(a_min + 2, int(1.5 * math.sqrt(n)))
            for a in range(a_min, a_max + 1):
                log2_B = n / a
                d_min = max(2, int(0.3 * math.sqrt(n / math.log2(n))))
                d_max = max(d_min + 4, int(10.0 * math.sqrt(n / math.log2(n))))
                d_step = max(1, (d_max - d_min) // 40)
                for d in range(d_min, d_max + 1, d_step):
                    g = max(1, math.ceil(a / d))
                    log2_Y = g * log2_B
                    branches = float(a + d - 1)  # -1 for global negation symmetry
                    slopes = d * math.log2(2.0 * g + 3.0)
                    ng = d * math.log2(2.0 * log2_Y + 2.0 * math.log2(n))
                    # Bare K = 4 Y^2 RAM in bytes: s_net * K * (n/8) bytes
                    log2_K_bare = 2.0 + 2.0 * log2_Y
                    log2_K_tate = math.log2(128.0 * (a + d) ** 2 * d * 4.0) + 2.0 * log2_Y
                    log2_ram_bare = math.log2(a + d) + log2_K_bare + math.log2(max(1.0, n / 8.0))
                    log2_ram_tate = math.log2(a + d) + log2_K_tate + math.log2(max(1.0, n / 8.0))

                    if mode == "base_honest":
                        # 5 * log2_B from (A: B, J: B^2, b_0: B^2), 2304^s, 2d-box
                        q_bits = 5.0 * log2_B + 3.0 * math.log2(a)
                        B0_bits = max(4.0, 2.0 * math.log2(n) + 12.0)
                        ell = max(1, math.ceil(math.log(B0_bits) / math.log(5.0 / 3.0)))
                        s_tot = 11.0 * a + 4.0 * d * ell
                        tot = 6.0 * log2_Y + ng + q_bits + branches + slopes + 2.0 * d + 2.0 * d * ell * math.log2(3.0) + 11.17 * s_tot
                        ram_b = log2_ram_tate
                    elif mode == "t3_p08_hoist":
                        # Papers 01-08 + Thm A1-A3 (Sphere DFT hoisted: 2*log2_B in time, +2*log2_B in RAM!)
                        q_bits = 2.0 * log2_B + 2.0 * math.log2(a) + math.log2(max(2.0, log2_B))
                        m_ball = log2_ball_vol(d, 4.0 * n)
                        s_tot = a + 5.0 * d
                        tot = 12.0 * log2_Y + ng + m_ball + q_bits + branches + slopes + d + 4.0 * s_tot
                        ram_b = log2_ram_bare + 2.0 * log2_B + math.log2(a)  # hoisted J_* spheres!
                    elif mode == "t3_p08_lowram":
                        # Papers 01-08 + Thm A1-A2 (M_batch = 1: 4*log2_B in time, bare RAM!)
                        q_bits = 4.0 * log2_B + 3.0 * math.log2(a) + math.log2(max(2.0, log2_B))
                        m_ball = log2_ball_vol(d, 4.0 * n)
                        s_tot = a + 5.0 * d
                        tot = 12.0 * log2_Y + ng + m_ball + q_bits + branches + slopes + d + 4.0 * s_tot
                        ram_b = log2_ram_bare
                    elif mode == "steelman_dream":
                        # Hypothetical: ALL 4 miracles at once (star-decoupled s=a, 4^a, zero short, zero B loop, alpha=6, beta=1/2)
                        tot = 6.0 * log2_Y + ng + branches + 2.0 * a
                        ram_b = log2_ram_bare
                    if tot < best[0]:
                        best = (tot, {"a": a, "d": d, "g": g, "tot": tot, "ram_bare": ram_b, "ram_tate": log2_ram_tate})
            info = best[1]
            wyr_asic = info["tot"] - LOG2_OPS_PER_WYR_ASIC
            wyr_land = info["tot"] - LOG2_OPS_PER_WYR_LANDAUER
            gap_rho = info["tot"] - rho
            print(f"  {mode:15s}: 2^{info['tot']:6.0f} ops (vs rho: {gap_rho:+6.0f} b) | "
                  f"RAM >= 2^{info['ram_bare']:4.0f} B (Tate 2^{info['ram_tate']:4.0f} B) | "
                  f"ASIC 2^{wyr_asic:+6.0f} W-yr | Landauer 2^{wyr_land:+6.0f} W-yr  [a={info['a']},d={info['d']}]")


if __name__ == "__main__":
    audit_a_rebalancing()
    audit_little_bird_pareto()
