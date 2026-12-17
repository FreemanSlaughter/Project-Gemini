"""Check:
1. Exact 4th moment at m=2, beta=4 (exact 4/9) for j=2, 3 (e=(1,2,3)!) and m=3, beta=6, j=5!
2. Decompose sum_{(a,B)=1} |C_char|^4 by syzygy type e and compare to the torus integral minus B_0!
3. Check the 13-line Hamming-weight distribution of L_top on e=(2,4,4), (2,3,3), (3,3,4), (1,2,3)."""

from collections import Counter
import random
from signed_bundle_and_genus1_probe import (
    monic_polys, p_mul, p_divmod, p_gcd, p_deg, int_to_poly,
    reduced_syzygy_basis, ltop_subspace, in_span, is_perp, p_sub
)

def check_49_exact(m, beta, j, max_B=None, seed=11):
    print(f"\n=== Exact 4th moment + stratum decomposition: m={m}, beta={beta}, j={j} (2j={2*j}, 3m={3*m}) ===")
    all_B = monic_polys(beta)
    if max_B is not None and len(all_B) > max_B:
        rng = random.Random(seed)
        sample_B = rng.sample(all_B, max_B)
    else:
        sample_B = all_B
    gs = monic_polys(j)
    gs_sq = [p_mul(g, g) for g in gs]
    tot_u4 = 0
    tot_cm4 = 0
    tot_cm14 = 0
    n_a_tot = 0
    for B in sample_B:
        g2_mod = [p_divmod(p, B)[1] for p in gs_sq]
        for a_int in range(1, 3 ** beta):
            a = int_to_poly(a_int)
            if len(p_gcd(a, B)) != 1:
                continue
            n_a_tot += 1
            cnt_u = 0
            c_m_re, c_m_im = 0, 0
            c_m1_re, c_m1_im = 0, 0
            for p in g2_mod:
                rem = p_divmod(p_mul(a, p), B)[1]
                dr = p_deg(rem)
                if dr <= beta - m:
                    dig_m = rem[beta - m] if dr == beta - m else 0
                    if dig_m == 0:
                        c_m_re += 1
                    elif dig_m == 1:
                        c_m_re -= 1
                        c_m_im -= 1
                    else:
                        c_m_im += 1
                if dr <= beta - m - 1:
                    cnt_u += 1
                    dig_m1 = rem[beta - m - 1] if dr == beta - m - 1 else 0
                    if dig_m1 == 0:
                        c_m1_re += 1
                    elif dig_m1 == 1:
                        c_m1_re -= 1
                        c_m1_im -= 1
                    else:
                        c_m1_im += 1
            n_m = c_m_re * c_m_re - c_m_re * c_m_im + c_m_im * c_m_im
            n_m1 = c_m1_re * c_m1_re - c_m1_re * c_m1_im + c_m1_im * c_m1_im
            tot_u4 += cnt_u ** 4
            tot_cm4 += n_m ** 2
            tot_cm14 += n_m1 ** 2
    print(
        f"  |g|=3^{j}={len(gs)}, n_a={n_a_tot} over {len(sample_B)}/{len(all_B)} B's:\n"
        f"    avg|C_u|^4          = {tot_u4/n_a_tot:9.2f}  (naive_mean^4={(3**(j-m))**4:.2f})\n"
        f"    avg|C_char(dig m+1)|^4 = {tot_cm14/n_a_tot:9.2f}  (2*var^2(m)  ={2*(3**(2*j-2*m)):.2f}, ratio={tot_cm14/(n_a_tot*2*(3**(2*j-2*m))):.3f})\n"
        f"    avg|C_char(dig m)|^4   = {tot_cm4/n_a_tot:9.2f}  (2*var^2(m-1)={2*(3**(2*j-2*(m-1))):.2f}, ratio={tot_cm4/(n_a_tot*2*(3**(2*j-2*(m-1)))):.3f})"
    )

def check_e_m1_m_mp1_cancellation(m, j, n_samples=4000, seed=99):
    """Test the exact torus integral minus B_0 for C_char(dig m+1) across ALL e-types!"""
    print(f"\n=== Torus integral minus B_0 for C_char(dig m+1) at m={m}, j={j} (2j={2*j}, 3m={3*m}) ===")
    rng = random.Random(seed)
    polys = monic_polys(j)
    sigma = (1, 1, 2, 2)
    # Wait: for C_char(dig m+1), I_full(g) / meas(B_0) = 3^{-4m} |ker_m(g)| 1[sig in W_{m+1}] / 3^{-m - 2j}
    # = 3^{2j - 3m + dim(ker_m)} * 1[sig in W_{m+1}]
    # And I_{B_0}(g) / meas(B_0) = 1 (since all deg g_i = j and sum sigma_i = 0)!
    # Wait: let's also check what I_{G_g \ B_0} averages to PER stratum AND SUMMED over ALL strata!
    stats = {}
    tot_full_norm = 0.0
    tot_b0_norm = 0.0
    tot_off_norm = 0.0
    # Also track Hamming weight of generator of 1D W_m on e=(m-1, m, m+1) or (2, 4, 4)
    w_hist = Counter()
    prim = 0
    while prim < n_samples:
        g = tuple(rng.choice(polys) for _ in range(4))
        d = g[0]
        for p in g[1:]:
            d = p_gcd(d, p)
            if len(d) == 1:
                break
        if len(d) != 1:
            continue
        prim += 1
        g_sq = tuple(p_mul(p, p) for p in g)
        gens, edegs = reduced_syzygy_basis(g_sq)
        Rm, pivm, dim_m = ltop_subspace(g_sq, m)
        Rm1, pivm1, dim_m1 = ltop_subspace(g_sq, m + 1)
        hit = 1 if in_span(sigma, Rm1, pivm1) else 0
        # Full integral / meas(B_0):
        # Wait! meas(B_0) = 3^{-m - 2j}.
        # Check: I_full = 3^{-4m} |ker_m| 1[sig in W_{m+1}]!
        # Let's check ratio: 3^{-4m + dim_m} / 3^{-m - 2j} = 3^{2j - 3m + dim_m}!
        full_ratio = (3 ** (2 * j - 3 * m + dim_m)) * hit
        off_ratio = full_ratio - 1.0
        tot_full_norm += full_ratio
        tot_b0_norm += 1.0
        tot_off_norm += off_ratio
        if edegs not in stats:
            stats[edegs] = [0, 0, 0.0, 0.0]  # n, hits, sum_full, sum_off
        stats[edegs][0] += 1
        stats[edegs][1] += hit
        stats[edegs][2] += full_ratio
        stats[edegs][3] += off_ratio
        if len(Rm) == 1:
            wt = sum(1 for x in Rm[0] if x != 0)
            w_hist[(edegs, wt)] += 1

    print(f"Overall over {prim} primitive tuples:")
    print(f"  avg(I_full / meas(B_0)) = {tot_full_norm / prim:.4f}")
    print(f"  avg(I_off  / meas(B_0)) = {tot_off_norm / prim:.4f}   (NOTE: 0 means exact cancellation of off-origin!)")
    for edegs, (n, hits, sf, so) in sorted(stats.items()):
        if n < 5:
            continue
        print(
            f"  e={str(edegs):10s} n={n:4d} ({100*n/prim:5.1f}%) | hit={hits/n:.3f} | "
            f"avg_full={sf/n:7.3f} | avg_off={so/n:+7.3f} | contrib_to_off={so/prim:+.4f}"
        )
    print("  1D W_m Hamming-weight distribution (expected uniform in H: wt2=6/13=0.462, wt3=4/13=0.308, wt4=3/13=0.231):")
    by_e = {}
    for (edegs, wt), c in w_hist.items():
        by_e.setdefault(edegs, Counter())[wt] += c
    for edegs, wc in sorted(by_e.items()):
        tot = sum(wc.values())
        if tot >= 30:
            print(f"    e={str(edegs):10s} (n={tot:4d}): wt2={wc[2]/tot:.3f}, wt3={wc[3]/tot:.3f}, wt4={wc[4]/tot:.3f}")

if __name__ == "__main__":
    # Exact 4/9 cases:
    # m=2, beta=4 -> 2m=4, j=3 has 2j=6=3m (EXACTLY at (m-1, m, m+1) = (1, 2, 3)!)
    check_e_m1_m_mp1_cancellation(m=2, j=3, n_samples=5000, seed=1)
    check_e_m1_m_mp1_cancellation(m=4, j=6, n_samples=1500, seed=2)
    check_e_m1_m_mp1_cancellation(m=3, j=4, n_samples=3000, seed=3)
    check_49_exact(m=2, beta=4, j=2)
    check_49_exact(m=2, beta=4, j=3)
    check_49_exact(m=3, beta=6, j=5, max_B=2, seed=8)
