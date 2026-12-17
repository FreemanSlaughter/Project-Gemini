#!/usr/bin/env python3
"""Honest full-budget galactic vs subgalactic calculator for Brandon (020).

Includes ALL concrete lower-order D_* factors (NOT just the leading L[1/2, c] term):
  - Outer queries: O(a^2 B^3) ~ 2^{3 sqrt(n)} (search.tex)
  - Branch projections: 2^{a + d} (tate.tex)
  - Slope partitions: (2 g + 4)^d (shells.tex)
  - Difference sign expansions: 4^d (Tier 1/2) or 2^d (Tier 3)
  - Appendix A local call: 16^s = 2^{4 s}
  - Lemma lemma:short (Tier 1/2): ell = ceil(log_{5/3}(log2(2 B_0))),
      paths 3^{m ell} + extra vars 2 m ell (m = 2d in base/P05, m = d in 018 1d-box!)
  - Tier 3 physical-space m-ball: ZERO lemma:short, exact Vol(B_d(R_m)) with R_m = 5 n.
Also computes what milestone improvements are needed to reach subgalactic crossovers!
"""

import math


def log2_ball_vol(d, R):
    """log2 of volume of d-dim l2 ball of radius R: pi^{d/2} R^d / Gamma(d/2 + 1)."""
    return (0.5 * d * math.log(math.pi) + d * math.log(R) - math.lgamma(0.5 * d + 1.0)) / math.log(2.0)


def full_cost_log2(n, mode):
    """Return (log2_total, breakdown_dict) optimized over d for a given n and tier."""
    a = math.ceil(math.sqrt(n))
    log2_B = n / a  # ~ sqrt(n)
    best = (1e99, None)
    # Optimize d around sqrt(c^2 n / log2 n)
    d_min = max(2, int(0.5 * math.sqrt(n / math.log2(n))))
    d_max = max(d_min + 5, int(12.0 * math.sqrt(n / math.log2(n))))
    step = max(1, (d_max - d_min) // 60)
    for d in range(d_min, d_max + 1, step):
        g = max(1, math.ceil(a / d))
        log2_Y = g * log2_B  # ~ n / d

        # Common outer factors
        q_queries = 3.0 * log2_B + 2.0 * math.log2(a)
        branches = float(a + d)
        slopes = d * math.log2(2.0 * g + 4.0)

        if mode == "preprint_base":
            # Base preprint: 2304^s = 2^{11.17 s}, s ~ 11 a + 2*(2d)*ell, 3^{2 d ell}
            alpha = 6.0
            n_g = d * math.log2(2.0 * log2_Y + 2.0 * math.log2(n))
            signs = 2.0 * d
            B0_bits = max(4.0, 2.0 * math.log2(n) + 12.0)
            ell = max(1, math.ceil(math.log(B0_bits) / math.log(5.0 / 3.0)))
            m_box = 2.0 * d
            s_tot = 11.0 * a + 2.0 * m_box * ell
            short_paths = m_box * ell * math.log2(3.0)
            app_a = 11.17 * s_tot
            tot = alpha * log2_Y + n_g + q_queries + branches + slopes + signs + short_paths + app_a
        elif mode == "tier1_p06_018":
            # Tier 1 + Papers 04-06 + 018 1d-box (16^s, m_box = d, Round 4C 2.466 factor -> ~1.23*2)
            alpha = 6.0
            n_g = d * math.log2(2.0 * log2_Y + 2.0 * math.log2(n))
            signs = 2.0 * d
            B0_bits = max(4.0, 2.0 * math.log2(n) + 10.0)
            ell = max(1, math.ceil(math.log(B0_bits) / math.log(5.0 / 3.0)))
            m_box = 1.0 * d
            s_tot = 11.0 * a + 2.0 * m_box * ell
            short_paths = m_box * ell * math.log2(3.0)
            app_a = 4.0 * s_tot
            tot = alpha * log2_Y + n_g + q_queries + branches + slopes + signs + short_paths + app_a
        elif mode == "tier2_016_018":
            # Tier 2 (016 sqrt(20) + 018 1d-box): s = a + 5d + 2*d*ell, 16^s
            alpha = 10.0
            n_g = d * math.log2(2.0 * log2_Y + 2.0 * math.log2(n))
            signs = 2.0 * d
            B0_bits = max(4.0, 2.0 * math.log2(n) + 10.0)
            ell = max(1, math.ceil(math.log(B0_bits) / math.log(5.0 / 3.0)))
            m_box = 1.0 * d
            s_tot = a + 5.0 * d + 2.0 * m_box * ell
            short_paths = m_box * ell * math.log2(3.0)
            app_a = 4.0 * s_tot
            tot = alpha * log2_Y + n_g + q_queries + branches + slopes + signs + short_paths + app_a
        elif mode == "tier3_mball":
            # Tier 3 (017/019 sqrt(50) physical-space m-ball): ZERO lemma:short!
            alpha = 10.0
            n_g = d * math.log2(2.0 * log2_Y + 2.0 * math.log2(n))
            signs = 1.0 * d
            # Physical m-ball radius R_m ~ 4 * n (conservative for b = O(n))
            m_ball = log2_ball_vol(d, 4.0 * n)
            s_tot = a + 5.0 * d
            app_a = 4.0 * s_tot
            tot = alpha * log2_Y + n_g + m_ball + q_queries + branches + slopes + signs + app_a
        elif mode == "dream_4s_no_short":
            # Hypothetical post-golf dream: Tier 2 alpha=10, ZERO lemma:short (if f_half got 1-var), 4^s!
            alpha = 10.0
            n_g = d * math.log2(2.0 * log2_Y + 2.0 * math.log2(n))
            signs = 1.0 * d
            s_tot = a + 5.0 * d
            app_a = 2.0 * s_tot  # 4^s instead of 16^s
            tot = alpha * log2_Y + n_g + q_queries + branches + slopes + signs + app_a
        elif mode == "dream_t1_4s_star_noshort":
            # Hypothetical ultimate floor: alpha=6, star-decoupled s=a, 4^a, ZERO lemma:short!
            alpha = 6.0
            n_g = d * math.log2(2.0 * log2_Y + 2.0 * math.log2(n))
            signs = 1.0 * d
            s_tot = a
            app_a = 2.0 * s_tot
            tot = alpha * log2_Y + n_g + q_queries + branches + slopes + signs + app_a
        else:
            raise ValueError(mode)

        if tot < best[0]:
            best = (tot, {"d": d, "g": g, "tot": tot, "s_tot": s_tot})
    return best


def find_rho_crossover(mode, n_max=5000000):
    # Coarse geometric scan then binary search
    n = 128
    while n <= n_max:
        tot, _ = full_cost_log2(n, mode)
        if tot < 0.5 * n:
            lo, hi = n // 2, n
            while hi - lo > 32:
                mid = (lo + hi) // 2
                if full_cost_log2(mid, mode)[0] < 0.5 * mid:
                    hi = mid
                else:
                    lo = mid
            return hi
        n *= 2
    return None


def main():
    modes = [
        ("Base preprint (Dec 16, 2304^s, 2d-box)", "preprint_base"),
        ("Tier 1 + P04-06 + 018 (16^s, 1d-box)", "tier1_p06_018"),
        ("Tier 2 + 016 + 018 (sqrt(20), 1d-box)", "tier2_016_018"),
        ("Tier 3 + 019 (sqrt(50), ZERO short!)", "tier3_mball"),
        ("Hypothetical: Tier 2 + 4^s + no short", "dream_4s_no_short"),
        ("Hypothetical: Tier 1 + star + 4^a + no short", "dream_t1_4s_star_noshort"),
    ]
    print("=== Full-Budget Crossover vs Pollard rho (2^{n/2}), INCLUDING ALL D_* Factors ===")
    for label, m in modes:
        cross = find_rho_crossover(m)
        v256, _ = full_cost_log2(256, m)
        v2048, _ = full_cost_log2(2048, m)
        v16384, _ = full_cost_log2(16384, m)
        c_str = f"{cross:8d} bits" if cross else ">5,000,000 bits"
        print(f"  {label:46s}: cross={c_str} | log2@256={v256:6.0f}, @2048={v2048:6.0f}, @16384={v16384:6.0f}")


if __name__ == "__main__":
    main()
