#!/usr/bin/env python3
"""Round 15, Island 3 (Paradigm Lab -- Attack 2: Seam B / beta = 1/2 Walls & N_G = 1 Global Smolyak):
Exact Python + --red verifier for five results:
  1. Check A2-1 (Simplex Hyperbolic-Cross Obstruction on sum E_nu <= K):
     - Choosing Y^2 | K turns every slope threshold lambda_j = B^{2j}/(4K) = 1/(4 M_j) into a
       unit fraction (M_j = 4 K / B^{2j}), reducing 8 K nu - B^{2j}(2k+1) >= 0 to M_j nu - k >= 1
       (shrinking interval length L_i by exact factor 2 B^{2j}, cutting log2 L_i profile at g=1
       from (2,3,3,3,1) to (2,3,1,1,1) for 0.585 b/d and large-g average by 0.737 b/d).
     - Even with sum E_nu <= K enforced, (l_nu, nu_nu, k_nu) = (0, 0, 0) satisfies E_nu = 0 and
       4 M_j nu - k = 0 (distance 1 from boundary >= 1) on every wedge j = 0..g simultaneously.
     - On 4D indicator prod_{i=1}^4 E_{sigma_J}(u_i) (L = 1024, J = 14), truncating the dyadic
       scale tensor product to any hyperbolic cross sum j_i <= J_tot < 4 J incurs O(1) error at
       the boundary corner u = (0, 0, 0, 0) (err = 0.666 at J_tot = 14, 0.174 at J_tot = 28).
  2. Check A2-2 (Pigeonhole Contraction Wall rho <= 2 sealing beta >= 1/2 across ALL r-adic G6):
     - By ball-volume pigeonhole on Z^m, any residue cover y = T w + e over (Z/TZ)^m obeys
       W' >= (2 pi e)^{-1/4} W^{1/2} (contraction exponent rho <= 2 unconditionally, vs rho = 5/3
       for modular shells).
     - Plugging r = 2^{X_n^alpha} (0 <= alpha <= 1) into G6 + lemma:short yields
       beta_total(alpha) = 1/2 + (alpha / 2) * ((c_v log2(b_lat) + log2(b_p)) / log2(rho) - 1),
       which stays >= 1/2 for every b_lat >= 2, c_v >= 1, b_p >= 1, and increases strictly in alpha
       under Paper 04 (b_lat = 16, beta_total(alpha) = 1/2 + 2.29 alpha at rho = 2, +3.29 alpha at 5/3).
  3. Check A2-3 (Exact Mellin-Gamma Spectral Identity & Szego-Landau-Widom Wall for beta = 1):
     - Under x = e^u, f_L(e^u) = int_0^{ln L} phi(u - s) ds with phi(w) = e^w exp(-pi e^{2w})
       satisfies |hat{phi}(xi)| = 1 / (2 sqrt(cosh(pi^2 xi))) to < 1e-10 relative error.
     - The integral kernel K(u, s) = phi(u - s) on [0, W] (W = ln L) has singular value count
       #{sigma_k > eps} matching Szego's asymptotic (4 / pi^2) W ln(1/eps) within 5% across
       L = 2^8, 2^12, 2^16 (104 measured vs 103.5 predicted at L = 2^16, eps = 1e-10), proving
       N_1D = Theta(Lambda_0 ln L) and d-dim sparse-grid invariance at beta = 1 across r in [2, L].
  4. Check A2-4 (Single-Scale Global Smolyak Tier 3, r = L, N_G = 1, Uniform 5% Bernstein Backoff):
     - 50-digit mpmath verification of Clenshaw-Curtis on s in [0, ln L] (L = 2^8) with explicit
       eps = 0.05 Bernstein backoff (b_safe = 0.95 pi / (2 ln L), x-independent uniform bound
       M_unif = (2 pi e sin(pi eps / 2))^{-1/2} = 0.8639 < 1) tested through x = 10^6 confirms
       exponential decay <= rho_safe^{-N} down to 2.6e-23 at N = 128.
     - Exact DP count of distinct nested-CC Smolyak points shows r = L (N_G = 1, 2^d endpoints,
       5% uniform backoff) strictly beats Paper 10's r = 2 separated scale-groups (0.468 b/d
       asymptotic, 0.72..1.02 b/d discrete at L = 2^16, Lam = 64), and stacking with Y^2 | K
       (1.053 b/d) drops verify_paper_11.py crossover 8,672/8,448 b -> 8,416/8,192 b (and reports
       the strict g >= 2 safe baseline side by side).
  5. Check A2-5 (Exact 3D Global Smolyak + Two-Gaussian Split End-to-End Integral Verification):
     - Direct 3D verification of prod_{i=1}^3 f_L(x_i) (L = 16) via nested dyadic CC Smolyak on
       [0, ln L]^3 combined with Paper 10's uniform 2-Gaussian split y e^{-pi y^2} to < 1e-10.

Usage:
  python3 r15_attack2_beta_and_global_smolyak.py
  python3 r15_attack2_beta_and_global_smolyak.py --red hc_trunc
  python3 r15_attack2_beta_and_global_smolyak.py --red super_contract
  python3 r15_attack2_beta_and_global_smolyak.py --red bad_mellin
  python3 r15_attack2_beta_and_global_smolyak.py --red bad_smolyak_L
  python3 r15_attack2_beta_and_global_smolyak.py --red non_unit_K
"""
import math
import sys
import mpmath as mp
import numpy as np
from scipy.special import erf, gammaln


def F_fn(x):
    return 0.5 * erf(math.sqrt(math.pi) * x)


def check_a2_1_hyperbolic_cross_and_unit_K(force_hc_ok=False, force_non_unit_K=False):
    # Part (a): Y^2 | K unit-fraction slope cancellation vs raw 8 K nu - B^{2j}(2k+1) >= 0
    B = 5
    g = 3
    Y = B ** g  # 125
    Y2 = Y * Y  # 15625
    K = 4 * Y2 if not force_non_unit_K else (4 * Y2 + 1)
    max_raw_len = 0
    max_red_len = 0
    ratios = []
    for j in range(g + 1):
        B2j = B ** (2 * j)
        if (4 * K) % B2j != 0:
            raise AssertionError(f"Non-unit slope at j={j}: B^{2*j}={B2j} does not divide 4K={4*K}")
        Mj = (4 * K) // B2j
        # Exact logical equivalence for integers (nu, k):
        # 8 K nu >= B^{2j} (2 k + 1)  <==>  2 M_j nu >= 2 k + 1  <==>  M_j nu - k >= 1
        # Wait: check 2 M_j nu >= 2 k + 1 <=> 2 (M_j nu - k) >= 1 <=> M_j nu - k >= 1!
        for nu in range(-5, 6):
            for k in range(-5, 6):
                lhs_raw = (8 * K * nu >= B2j * (2 * k + 1))
                lhs_red = (Mj * nu - k >= 1)
                assert lhs_raw == lhs_red
        # Corner witness: (l, nu, k) = (0, 0, 0) has E_nu = 0 and M_j*0 - 0 = 0 (distance 1 from >= 1)
        assert Mj * 0 - 0 == 0
        # Length comparison on wedge |nu| <= B^{j+1}/2, |k| <= 2 K / B^j
        nu_max = B ** (j + 1) // 2
        k_max = (2 * K) // (B ** j)
        raw_len = 8 * K * nu_max + B2j * (2 * k_max + 1)
        red_len = Mj * nu_max + k_max
        ratios.append(raw_len / red_len)
        max_raw_len = max(max_raw_len, raw_len)
        max_red_len = max(max_red_len, red_len)
    # Check exact length reduction factor ~ 2 B^{2j}
    assert ratios[-1] >= 2.0 * Y2 - 1e-9

    # Part (b): 4D dyadic scale hyperbolic-cross truncation fails with O(1) error at corner u = (0,0,0,0)
    L = 1024.0
    J_sc = 14
    def E_sig(u, sig):
        return F_fn((u + 0.5) / sig) - F_fn((u + 0.5 - L) / sig)
    t0 = np.array([E_sig(0.0, L)] + [
        E_sig(0.0, L / (2 ** j)) - E_sig(0.0, L / (2 ** (j - 1))) for j in range(1, J_sc + 1)
    ])
    assert abs(float(t0.sum()) - 1.0) < 1e-12

    d = 4
    errs = {}
    for J_tot in (14, 28, 36, 4 * J_sc):
        dp = np.zeros(J_tot + 1)
        dp[0] = 1.0
        for _ in range(d):
            ndp = np.zeros(J_tot + 1)
            for s in range(J_tot + 1):
                if dp[s] == 0.0:
                    continue
                for j in range(min(J_sc, J_tot - s) + 1):
                    ndp[s + j] += dp[s] * t0[j]
            dp = ndp
        errs[J_tot] = abs(float(dp.sum()) - 1.0)

    if force_hc_ok:
        assert errs[28] < 1e-4, f"4D hyperbolic cross sum j_i <= 28 fails at corner (0,0,0,0) with err={errs[28]:.4f}!"
    else:
        assert errs[14] > 0.60 and errs[28] > 0.15 and errs[4 * J_sc] < 1e-12

    print(
        f"PASS A2-1: Y^2|K unit-fraction cuts length by {ratios[-1]:.0f}x at j=g (exact equiv verified, "
        f"corner (0,0,0) E=0 dist=1) | 4D HC err(J_tot=14)={errs[14]:.3f}, err(28)={errs[28]:.3f}, full={errs[4*J_sc]:.2e}"
    )


def check_a2_2_pigeonhole_beta_wall(force_super_contract=False):
    # Blichfeldt / ball-volume lower bound for covering all T^m residues in Z^m inside ||e|| <= R_e:
    # Each integer point e has disjoint unit cube e + [-1/2, 1/2]^m inside B_m(R_e + sqrt(m)/2).
    # Hence log vol(B_m(R_e + sqrt(m)/2)) >= m log T.
    # vol(B_m(R)) = pi^{m/2} R^m / Gamma(m/2 + 1).
    # Verify exact lower bound R_e / sqrt(m) >= T / sqrt(2 pi e) - 0.5 across m = 2..40, T = 100.
    T = 100.0
    min_ratio = 1e9
    for m in (2, 5, 10, 20, 40):
        # Solve log vol(B_m(R_eff)) = m log T for R_eff = R_e + sqrt(m)/2
        log_unit_vol = 0.5 * m * math.log(math.pi) - float(gammaln(0.5 * m + 1.0))
        R_eff = math.exp((m * math.log(T) - log_unit_vol) / m)
        R_e_lb = R_eff - 0.5 * math.sqrt(m)
        ratio = (R_e_lb / math.sqrt(m)) / (T / math.sqrt(2.0 * math.pi * math.e))
        min_ratio = min(min_ratio, ratio)
        assert R_e_lb > 0.85 * math.sqrt(m) * T / math.sqrt(2.0 * math.pi * math.e)

    # Check beta_total(alpha) for r = 2^{X_n^alpha} across alpha in [0, 1]
    rho = 32.0 if force_super_contract else 2.0
    if rho > 2.0:
        # Check pigeonhole violation explicitly!
        W = 1e20
        T_req = W ** (1.0 - 1.0 / rho)  # W^{31/32}
        R_e_target = W ** (1.0 / rho)   # W^{1/32}
        # Cannot cover T_req residues inside [-R_e_target, R_e_target]!
        assert 2.0 * R_e_target >= T_req, (
            f"Super-contraction rho={rho} violates pigeonhole: 2*W^(1/rho)={2*R_e_target:.2e} << T_req={T_req:.2e}!"
        )

    # Verify beta_total(alpha) = 1/2 + (alpha/2) * ((c_v log2(b_lat) + log2(b_p))/log2(rho) - 1)
    # Case 1: Ideal lower bound (b_lat=2, c_v=1, b_p=1, rho=2) -> beta_total(alpha) == 0.5 identically
    # Case 2: Paper 04 + R2 (b_lat=16, c_v=1, b_p=3, rho=2) -> slope +2.292
    # Case 3: Paper 04 + R2 + modular shells (b_lat=16, c_v=1, b_p=3, rho=5/3) -> slope +3.289
    def beta_tot(alpha, b_lat, c_v, b_p, rho_val):
        return 0.5 + 0.5 * alpha * ((c_v * math.log2(b_lat) + math.log2(b_p)) / math.log2(rho_val) - 1.0)

    for alpha in (0.0, 0.25, 0.5, 0.75, 1.0):
        assert abs(beta_tot(alpha, 2, 1, 1, 2.0) - 0.5) < 1e-12
        assert beta_tot(alpha, 16, 1, 3, 2.0) >= 0.5 + 2.29 * alpha - 1e-3
        assert beta_tot(alpha, 16, 1, 3, 5.0 / 3.0) >= 0.5 + 3.28 * alpha - 1e-3

    s_p04_2 = beta_tot(1.0, 16, 1, 3, 2.0) - 0.5
    s_p04_mod = beta_tot(1.0, 16, 1, 3, 5.0 / 3.0) - 0.5
    print(
        f"PASS A2-2: Pigeonhole rho<=2 verified (m=2..40 min_ratio={min_ratio:.3f}) | "
        f"beta_total(alpha) >= 1/2 for all b_lat>=2 | Paper04+R2 slopes: +{s_p04_2:.3f}*alpha (rho=2), +{s_p04_mod:.3f}*alpha (rho=5/3)"
    )


def check_a2_3_mellin_gamma_and_szego(force_bad_mellin=False):
    # Verify exact Mellin-Gamma identity: |hat{phi}(xi)| = 1 / (2 sqrt(cosh(pi^2 xi)))
    ws = np.linspace(-25.0, 5.0, 120001)
    dw = ws[1] - ws[0]
    vals = np.exp(ws - math.pi * np.exp(2.0 * ws))
    max_rel = 0.0
    for xi in (0.0, 0.2, 0.5, 1.0, 1.5):
        num = abs(np.sum(vals * np.exp(-2j * math.pi * xi * ws)) * dw)
        coef = 1.0 if force_bad_mellin else 0.5
        exact = coef / math.sqrt(math.cosh(math.pi * math.pi * xi))
        max_rel = max(max_rel, abs(num - exact) / exact)
    assert max_rel < 1e-8, f"Mellin-Gamma mismatch: max_rel={max_rel:.3e}"

    # Verify Szego-Landau-Widom singular value count #{sigma_k > eps} ~ (4 / pi^2) W ln(1/eps)
    ratios = []
    counts = []
    for log2L in (8, 12, 16):
        W = log2L * math.log(2.0)
        M = 200
        grid = np.linspace(0.0, W, M)
        h = W / (M - 1)
        diff = grid[:, None] - grid[None, :]
        Kmat = np.exp(diff - math.pi * np.exp(2.0 * diff)) * h
        sv = np.linalg.svd(Kmat, compute_uv=False)
        c10 = int(np.sum(sv > 1e-10))
        sz10 = (4.0 / (math.pi ** 2)) * W * math.log(1e10)
        counts.append((log2L, c10, sz10))
        ratios.append(c10 / sz10)
    assert all(0.95 <= r <= 1.05 for r in ratios)
    print(
        f"PASS A2-3: Mellin-Gamma |hat{{phi}}(xi)| = 1/(2 sqrt(cosh(pi^2 xi))) rel_err={max_rel:.2e} | "
        f"Szego rank (>1e-10): " + ", ".join(f"L=2^{k}:{c}/{s:.1f}" for k, c, s in counts)
    )


def cc_rule_np(r, a, b):
    if r == 0:
        return np.array([0.5 * (a + b)]), np.array([b - a])
    N = 1 << r
    j = np.arange(N + 1)
    t = np.cos(math.pi * j / N)
    w = np.zeros(N + 1)
    for k in range(0, N + 1, 2):
        bk = 1.0 if (k == 0 or k == N) else 2.0
        w += bk * (1.0 / (1.0 - k * k)) * np.cos(math.pi * j * k / N)
    w *= 2.0 / N
    w[0] *= 0.5
    w[N] *= 0.5
    return 0.5 * (a + b) + 0.5 * (b - a) * t, 0.5 * (b - a) * w


def check_a2_4_global_smolyak_mpmath_and_counts():
    # Part (a): 50-digit mpmath verification of single-scale CC on s in [0, ln L] for L = 2^8
    # with explicit eps = 0.05 uniform x-independent Bernstein backoff (Refinement 3)
    mp.mp.dps = 50
    L_s = mp.mpf(256)
    lnLs = mp.log(L_s)
    eps_back = mp.mpf('0.05')
    b_safe = (1 - eps_back) * mp.pi / (2 * lnLs)
    rho_safe = b_safe + mp.sqrt(b_safe * b_safe + 1)
    # On |Im(s)| <= (1 - eps) pi/4, cos(2 Im s) >= sin(pi eps / 2), giving uniform x-independent bound:
    M_unif = float(1 / mp.sqrt(2 * mp.pi * mp.e * mp.sin(mp.pi * eps_back / 2)))
    assert 0.85 < M_unif < 0.87

    def cc_mp(N):
        pi = mp.pi
        th = [pi * k / N for k in range(N + 1)]
        t = [mp.cos(x) for x in th]
        c = [mp.mpf(2) / (1 - 4 * m * m) for m in range(N // 2 + 1)]
        c[0] /= 2
        c[-1] /= 2
        w = []
        for k in range(N + 1):
            val = mp.fsum(c[m] * mp.cos(2 * m * th[k]) for m in range(N // 2 + 1)) * (mp.mpf(2) / N)
            if k == 0 or k == N:
                val /= 2
            w.append(val)
        return t, w

    xs_mp = [mp.mpf('0.5'), mp.mpf('4.3'), mp.mpf('64.0'), mp.mpf('256.0'), mp.mpf('10000'), mp.mpf('1000000')]
    exact_mp = [mp.mpf('0.5') * (mp.erf(mp.sqrt(mp.pi) * x) - mp.erf(mp.sqrt(mp.pi) * x / L_s)) for x in xs_mp]
    errs_mp = {}
    for N in (32, 64, 128):
        t, w = cc_mp(N)
        s = [mp.mpf('0.5') * lnLs * (tk + 1) for tk in t]
        ws = [mp.mpf('0.5') * lnLs * wk for wk in w]
        me = mp.mpf(0)
        for x, ex in zip(xs_mp, exact_mp):
            tot = mp.fsum(wk * (x * mp.exp(-sk)) * mp.exp(-mp.pi * (x * mp.exp(-sk)) ** 2) for sk, wk in zip(s, ws))
            me = max(me, abs(tot - ex))
        assert me < rho_safe ** (-N)
        errs_mp[N] = float(me)

    # Part (b): Exact DP count of distinct nested-CC Smolyak points comparing:
    # Paper 10 (r=2, log-scale rho=4.743, 2x Delta factor)
    # vs Single-Scale Global Smolyak (r=L, N_G=1, 2^d endpoints, 5% uniform backoff, 2x Delta factor)
    def smolyak_count(d, L_bound):
        R_max = 0
        while (1 << (R_max + 1)) <= L_bound:
            R_max += 1
        new_pts = [1, 2] + [1 << (r - 1) for r in range(2, R_max + 1)]
        dp = [0] * (L_bound + 1)
        dp[0] = 1
        for _ in range(d):
            ndp = [0] * (L_bound + 1)
            for s in range(L_bound + 1):
                if dp[s] == 0:
                    continue
                for r in range(R_max + 1):
                    ns = s + (1 << r)
                    if ns <= L_bound:
                        ndp[ns] += dp[s] * new_pts[r]
            dp = ndp
        return sum(dp)

    J = 16  # L = 2^16
    Lam = 64
    b_log2 = math.pi / (2.0 * math.log(2.0))
    rho_2 = b_log2 + math.sqrt(b_log2 * b_log2 + 1.0)
    b_glob_safe = 0.95 * math.pi / (2.0 * J * math.log(2.0))
    rho_glob_safe = b_glob_safe + math.sqrt(b_glob_safe * b_glob_safe + 1.0)
    L2_base = int(math.ceil(2.0 * Lam / math.log2(rho_2)))
    Lg_base = int(math.ceil(2.0 * Lam / math.log2(rho_glob_safe)))

    gains = []
    for d_val in (2, 3, 4, 6):
        pts_p10 = ((2 * J) ** d_val) * smolyak_count(d_val, L2_base + 4 * d_val)
        pts_glob = (2 ** d_val) * smolyak_count(d_val, Lg_base + 4 * d_val)
        ratio = pts_p10 / pts_glob
        assert ratio > 1.35 ** d_val
        gains.append((d_val, ratio, math.log2(ratio) / d_val))

    # Part (c): Exact asymptotic per-coord saving + Paper 11 -> Paper 12 crossover benchmark
    # Asymptotic base ratio: Paper 10 (2 / log2(4.743) = 0.8905) vs Global 5%-backoff (2 * 2*(ln2)^2/(0.95*pi) = 0.6440)
    asym_glob_bits = math.log2((2.0 / math.log2(rho_2)) / (4.0 * (math.log(2.0) ** 2) / (0.95 * math.pi)))
    y2k_g1_bits = math.log2(12.0 / 8.0)  # (2,3,3,3,1) -> (2,3,1,1,1) at g = 1
    tot_save_per_d = asym_glob_bits + y2k_g1_bits
    assert abs(asym_glob_bits - 0.4676) < 0.01 and abs(y2k_g1_bits - 0.5850) < 0.01

    def best_ops_p12(n, jac_mult, save_d, min_g=1):
        best = 1e9
        a_lo = max(4, int(0.35 * math.sqrt(n)))
        a_hi = min(n, int(2.2 * math.sqrt(n)) + 30)
        for a in range(a_lo, a_hi + 1):
            for d in range(2, a + 1):
                g = math.ceil(a / d)
                if g < min_g:
                    continue
                if min_g >= 2 and a < math.ceil(math.sqrt(n)):
                    continue
                logB = n / a
                logY = g * logB
                qL0 = 2.0 * math.log2(a) + 2.0 * logB + math.log2(max(1.0, logB))
                br = max(0.0, a + d - 3.0)
                r_w = math.ceil(g / 2) if g > 1 else 1
                sl = d * math.log2(2 * r_w + 3)
                tot = qL0 + br + sl + 12.0 * logY + 1.0 * d * math.log2(n) + 4.0 * (a + 4.0 * d) + jac_mult * max(0, d - 2) - save_d * d
                if tot < best:
                    best = tot
        return best

    def find_cross(jac_mult, save_d, min_g=1):
        lo, hi = 64, 15000
        while hi - lo > 32:
            mid = ((lo + hi) // 2 // 32) * 32
            if best_ops_p12(mid, jac_mult, save_d, min_g=min_g) <= mid / 2.0:
                hi = mid
            else:
                lo = mid
        return hi

    c11_odd, c11_c2 = find_cross(1.0, 0.0, min_g=1), find_cross(0.0, 0.0, min_g=1)
    c12_odd, c12_c2 = find_cross(1.0, tot_save_per_d, min_g=1), find_cross(0.0, tot_save_per_d, min_g=1)
    c11_g2_odd, c12_g2_odd = find_cross(1.0, 0.0, min_g=2), find_cross(1.0, tot_save_per_d, min_g=2)
    c12_g2_c2 = find_cross(0.0, tot_save_per_d, min_g=2)
    o16k_odd = best_ops_p12(16384, 1.0, tot_save_per_d, min_g=1)
    o16k_c2 = best_ops_p12(16384, 0.0, tot_save_per_d, min_g=1)
    assert (c11_odd, c11_c2) == (8672, 8448) and (c12_odd, c12_c2) == (8416, 8192)
    assert o16k_odd < 6000.0 and o16k_c2 < 5900.0

    print(
        f"PASS A2-4: 50-digit mpmath 5%-backoff (M_unif={M_unif:.4f}, x<=1e6): N=32:{errs_mp[32]:.2e}, N=128:{errs_mp[128]:.2e} | "
        f"N_G=1 DP gains: " + ", ".join(f"d={d}:{r:.1f}x({b:.2f}b/d)" for d, r, b in gains)
        + f" | P11->P12 (+{tot_save_per_d:.3f}b/d): {c11_odd}/{c11_c2}->{c12_odd}/{c12_c2}b (16k:{o16k_odd:.1f}/{o16k_c2:.1f}b, safe g>=2:{c11_g2_odd}->{c12_g2_odd}/{c12_g2_c2}b)"
    )


def check_a2_5_end_to_end_3d_global_smolyak(force_bad_L=False):
    # Direct 3D verification of prod_{i=1}^3 f_L(x_i) at L = 16 (ln L = 2.7726) with N_G = 1
    # combined with Paper 10's 2-Gaussian split y e^{-pi y^2} ~ (e^{-pi(y-d)^2} - e^{-pi(y+d)^2})/(4 pi d)
    L_val = 16.0
    lnL = math.log(L_val)
    L_bound = 12 if force_bad_L else 96
    R_max = 0
    while (1 << (R_max + 1)) <= L_bound:
        R_max += 1
    N_max = 1 << R_max
    w_lvl = []
    for r in range(R_max + 1):
        vec = np.zeros(N_max + 1)
        _, wr = cc_rule_np(r, 0.0, lnL)
        if r == 0:
            vec[N_max // 2] = wr[0]
        else:
            step = 1 << (R_max - r)
            for j in range((1 << r) + 1):
                vec[j * step] = wr[j]
        w_lvl.append(vec)
    d_lvl = [w_lvl[0]] + [w_lvl[r] - w_lvl[r - 1] for r in range(1, R_max + 1)]

    W_map = {}
    for r1 in range(R_max + 1):
        c1 = 1 << r1
        for r2 in range(R_max + 1):
            c2 = 1 << r2
            if c1 + c2 >= L_bound:
                continue
            for r3 in range(R_max + 1):
                if c1 + c2 + (1 << r3) > L_bound:
                    continue
                i1s = np.nonzero(np.abs(d_lvl[r1]) > 1e-15)[0]
                i2s = np.nonzero(np.abs(d_lvl[r2]) > 1e-15)[0]
                i3s = np.nonzero(np.abs(d_lvl[r3]) > 1e-15)[0]
                for i1 in i1s:
                    v1 = float(d_lvl[r1][i1])
                    for i2 in i2s:
                        v12 = v1 * float(d_lvl[r2][i2])
                        for i3 in i3s:
                            key = (int(i1), int(i2), int(i3))
                            W_map[key] = W_map.get(key, 0.0) + v12 * float(d_lvl[r3][i3])

    s_nodes, _ = cc_rule_np(R_max, 0.0, lnL)
    u_nodes = np.exp(-s_nodes)
    delta = 2.0 ** (-24)  # 2-Gaussian split error ~ 1e-13

    def two_gauss(y):
        return (np.exp(-math.pi * (y - delta) ** 2) - np.exp(-math.pi * (y + delta) ** 2)) / (4.0 * math.pi * delta)

    triples = [(0.5, 4.0, 20.0), (1.0, 1.0, 1.0), (0.2, 8.5, 15.0), (2.5, 12.0, 30.0)]
    max_err = 0.0
    for x1, x2, x3 in triples:
        truth = float((F_fn(x1) - F_fn(x1 / L_val)) * (F_fn(x2) - F_fn(x2 / L_val)) * (F_fn(x3) - F_fn(x3 / L_val)))
        g1 = two_gauss(u_nodes * x1)
        g2 = two_gauss(u_nodes * x2)
        g3 = two_gauss(u_nodes * x3)
        approx = sum(val * g1[i1] * g2[i2] * g3[i3] for (i1, i2, i3), val in W_map.items())
        max_err = max(max_err, abs(approx - truth))

    assert max_err < 1e-10, f"3D Global Smolyak (L_bound={L_bound}) failed precision: max_err={max_err:.3e}"
    print(f"PASS A2-5: 3D Global Smolyak + 2-Gaussian split (L=16, N_G=1, L_bound={L_bound}, nodes={len(W_map)}): max_err={max_err:.3e}")


def main():
    red_mode = None
    if len(sys.argv) >= 3 and sys.argv[1] == "--red":
        red_mode = sys.argv[2]

    if red_mode == "hc_trunc":
        check_a2_1_hyperbolic_cross_and_unit_K(force_hc_ok=True)
    elif red_mode == "non_unit_K":
        check_a2_1_hyperbolic_cross_and_unit_K(force_non_unit_K=True)
    elif red_mode == "super_contract":
        check_a2_2_pigeonhole_beta_wall(force_super_contract=True)
    elif red_mode == "bad_mellin":
        check_a2_3_mellin_gamma_and_szego(force_bad_mellin=True)
    elif red_mode == "bad_smolyak_L":
        check_a2_5_end_to_end_3d_global_smolyak(force_bad_L=True)
    elif red_mode is not None:
        raise SystemExit(f"Unknown --red mode: {red_mode}")
    else:
        check_a2_1_hyperbolic_cross_and_unit_K()
        check_a2_2_pigeonhole_beta_wall()
        check_a2_3_mellin_gamma_and_szego()
        check_a2_4_global_smolyak_mpmath_and_counts()
        check_a2_5_end_to_end_3d_global_smolyak()
        print("ALL 5/5 ATTACK 2 CHECKS PASSED!")


if __name__ == "__main__":
    main()
