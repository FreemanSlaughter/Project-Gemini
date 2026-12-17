#!/usr/bin/env python3
"""
Round 13 Island 4 critical cold-read audit (Sheaf-Transom):
1. Verify that in Tier 2 (no Sec 6 base-B digits), raising degree-K truncated
   series U(t) (K ~ Y^2) to power w (|w| ~ Y^2) produces deg_t(H_hat) = K * W ~ Y^4,
   so N_0 = K + 1 nodes FAILS by high-degree aliasing while N_0 = K * W + 1 succeeds.
2. Verify streaming mod-t^{K+1} Lagrange reconstruction in O(K) space from N_0 = K*W+1
   nodes via P(t) = prod (t - lambda_j) mod t^{K+1}.
3. Compute exact corrected Tier 2 and Tier 3 exponents (unsplit vs k-split vs r-split).
"""
import math


def poly_mul_trunc(a, b, mod_p, K):
    res = [0] * (K + 1)
    for i, ai in enumerate(a[: K + 1]):
        if not ai:
            continue
        for j in range(min(len(b), K + 1 - i)):
            res[i + j] = (res[i + j] + ai * b[j]) % mod_p
    return res


def poly_eval(a, x, mod_p):
    val = 0
    for c in reversed(a):
        val = (val * x + c) % mod_p
    return val


def test_degree_kw_aliasing():
    # Toy over F_p with p = 1009, K = 4, W = 5 -> deg(U^W) = 20
    p = 1009
    K = 4
    W = 5
    U = [1, 2, 3, 5, 7]  # degree K = 4 truncated power series

    # Ground truth: H(t) = sum_{w=0}^W U(t)^w mod t^{K+1}
    truth = [0] * (K + 1)
    cur = [1] + [0] * K
    for _ in range(W + 1):
        for i in range(K + 1):
            truth[i] = (truth[i] + cur[i]) % p
        cur = poly_mul_trunc(cur, U, p, K)

    def eval_H_hat(lam):
        u_val = poly_eval(U, lam, p)
        s = 0
        pw = 1
        for _ in range(W + 1):
            s = (s + pw) % p
            pw = (pw * u_val) % p
        return s

    def lagrange_trunc(nodes):
        # Streaming mod-t^{K+1} Lagrange using P(t) = prod (t - x_j) mod t^{K+1}
        N = len(nodes)
        P = [1] + [0] * K
        for x in nodes:
            P = poly_mul_trunc(P, [(-x) % p, 1], p, K)
        # Note: dividing P(t) by (t - x) in k[[t]] when x != 0:
        # 1 / (t - x) = -x^{-1} / (1 - t/x) = -x^{-1} sum_{m>=0} (t/x)^m
        acc = [0] * (K + 1)
        for i, xi in enumerate(nodes):
            # Denominator w_i = prod_{j != i} (xi - xj)
            den = 1
            for j, xj in enumerate(nodes):
                if j != i:
                    den = (den * (xi - xj)) % p
            inv_den = pow(den, p - 2, p)
            yi = eval_H_hat(xi)
            scale = (yi * inv_den) % p
            # L_i(t) mod t^{K+1} = P(t) * (-xi^{-1} sum (t/xi)^m) mod t^{K+1}
            inv_x = pow(xi, p - 2, p)
            geom = [0] * (K + 1)
            pw = (-inv_x) % p
            for m in range(K + 1):
                geom[m] = pw
                pw = (pw * inv_x) % p
            Li = poly_mul_trunc(P, geom, p, K)
            for m in range(K + 1):
                acc[m] = (acc[m] + scale * Li[m]) % p
        return acc

    # 1. Try naive N = K + 1 = 5 nodes (nonzero nodes 1..5)
    rec_naive = lagrange_trunc(list(range(1, K + 2)))
    # 2. Try intermediate N = K * 2 + 1 = 9 nodes
    rec_mid = lagrange_trunc(list(range(1, 2 * K + 2)))
    # 3. Exact required N = K * W + 1 = 21 nodes
    rec_exact = lagrange_trunc(list(range(1, K * W + 2)))

    print(f"Ground truth H(t) mod t^{K+1}:        {truth}")
    print(f"Naive N=K+1={K+1:2d} nodes (WRONG):       {rec_naive}  match={rec_naive == truth}")
    print(f"Mid   N=2K+1={2*K+1:2d} nodes (WRONG):      {rec_mid}  match={rec_mid == truth}")
    print(f"Exact N=KW+1={K*W+1:2d} nodes (EXACT):      {rec_exact}  match={rec_exact == truth}")

    assert rec_naive != truth
    assert rec_mid != truth
    assert rec_exact == truth


def check_corrected_exponents():
    print("\n=== Corrected Tier 2 & Tier 3 Asymptotic Exponents (with exact N_0 = K * W) ===")
    # Compare:
    # (A) Unsplit Tier 2 (016 AM-GM + right-zone CRT + char-p F_{p^r}), exact N_0 = K*W = Y^4
    #     L'_ball = Y^4, CRT/F_{p^r} = Y^4 (F_p / p<=D_*) or Y^6 (large-p F_{p^m})
    #     beta = 1/2 (Tier 2), beta = 5/4 (Tier 3)
    cases = [
        ("Old golf-ledger Tier 2 (F_p) [if N_0=Y^4 fixed]", 4 + 6 + 4, 0.5),
        ("Old golf-ledger Tier 2 (F_{p^m}) [if N_0=Y^4 fixed]", 4 + 6 + 6, 0.5),
        ("Corrected 016 Tier 2 unsplit (F_p, p<=D_*)", 4 + 4 + 4, 0.5),
        ("Corrected 016 Tier 2 unsplit (large-p F_{p^m})", 4 + 4 + 6, 0.5),
        ("Corrected Tier 2 k-split k=k0+Y*k1 (F_p, p<=D_*)", 3 + 2 + 2, 1.0),
        ("Corrected Tier 2 k-split k=k0+Y*k1 (large-p F_{p^m})", 3 + 2 + 3, 1.0),
        ("Corrected 019 Tier 3 unsplit (F_p, p<=D_*)", 4 + 4 + 4, 1.25),
        ("Corrected 019 Tier 3 unsplit (large-p F_{p^m})", 4 + 4 + 6, 1.25),
        ("Corrected Tier 3 k-split (F_p, p<=D_*, 2d intervals)", 3 + 2 + 2, 2.5),
    ]
    for name, alpha, beta in cases:
        c2 = 4.0 * alpha * beta
        print(f"  {name:55s}: alpha={alpha:2d}, beta={beta:.2f} -> c = sqrt({c2:5.1f}) = {math.sqrt(c2):.4f}")

    print("\n=== Can fractional split of k AND l (base M = Y^theta, 0 < theta <= 1) beat sqrt(24)? ===")
    # If we split each variable of size Y into r digits (r >= 1) and k (size Y^2) into s_k digits (s_k >= 1):
    # Actually max exponent W = max(Y^{1/r}, Y^{2/s_k}). Set W = Y^theta (theta in (0, 2]).
    # Ordinary nets (2d vars of size Y): each needs ceil(1/theta) digits -> 2d*(ceil(1/theta)-1) intervals.
    # Quotients (d triples of sizes Y, Y, Y^2): each needs (ceil(1/theta)-1) + (ceil(1/theta)-1) + (ceil(2/theta)-1) intervals.
    # Plus d slope intervals!
    for theta in [2.0, 1.0, 2/3, 0.5, 1/3, 0.25]:
        r1 = math.ceil(1.0 / theta - 1e-12)
        r2 = math.ceil(2.0 / theta - 1e-12)
        n_int_ratio = 1 + 2 * (r1 - 1) + 2 * (r1 - 1) + (r2 - 1)  # multiples of d
        beta_t2 = 0.5 * n_int_ratio
        # alpha (F_p / p<=D_*): N_0 = 2 + theta, L'_ball = 2*theta, CRT/F_{p^r} = 2*theta -> 2 + 5*theta
        alpha_fp = 2.0 + 5.0 * theta
        c_fp = 2.0 * math.sqrt(alpha_fp * beta_t2)
        alpha_ext = 2.0 + 6.0 * theta
        c_ext = 2.0 * math.sqrt(alpha_ext * beta_t2)
        print(f"  theta={theta:.4f} (r1={r1}, r2={r2}): intervals={n_int_ratio:2d}*d (beta={beta_t2:4.1f}), "
              f"alpha_Fp={alpha_fp:5.2f} -> c_Fp={c_fp:.4f} (c^2={c_fp**2:5.1f}) | c_ext={c_ext:.4f} (c^2={c_ext**2:5.1f})")


if __name__ == "__main__":
    test_degree_kw_aliasing()
    check_corrected_exponents()
