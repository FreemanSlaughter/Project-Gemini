#!/usr/bin/env python3
"""Probe: Nested Leja / Smolyak Sparse-Grid Quadrature for Tier 3 Affine Windows.

Tests whether replacing Paper 07's physical-space l2-ball B_d(R_m) (size n^{3d/4},
giving Tier 3 beta = 5/4, c = sqrt(60)) by nested Leja Smolyak quadrature on
  f_half(x) = F(x) - F(x/2) = int_{1/2}^1 x exp(-pi u^2 x^2) du
(with finite-difference Gaussian split y exp(-pi y^2) ~ (exp(-pi(y-d)^2)-exp(-pi(y+d)^2))/(4 pi d))
and/or single-integral log-scale s in [0, ln M] cuts Tier 3 from beta = 5/4 (sqrt(60))
down to beta = 1 (sqrt(48)), and measures exact finite-n operation savings!
"""
import math
import numpy as np
from decimal import Decimal, getcontext


def leja_points_on_interval(n_pts: int, a: float = -1.0, b: float = 1.0, grid_n: int = 20001) -> np.ndarray:
    """Deterministic nested Leja sequence on [a, b] using Chebyshev-grid candidate search."""
    # Use Chebyshev points of a fine grid so endpoints and boundary density are well-resolved.
    k = np.arange(grid_n)
    grid = 0.5 * (a + b) + 0.5 * (b - a) * np.cos(math.pi * k / (grid_n - 1))
    pts = [b, a, 0.5 * (a + b)]
    if n_pts <= 3:
        return np.array(pts[:n_pts], dtype=float)
    log_prod = np.zeros_like(grid)
    for p in pts:
        diff = np.abs(grid - p)
        log_prod += np.where(diff > 0, np.log(np.maximum(diff, 1e-300)), -1e9)
    while len(pts) < n_pts:
        idx = int(np.argmax(log_prod))
        p = float(grid[idx])
        pts.append(p)
        diff = np.abs(grid - p)
        log_prod += np.where(diff > 0, np.log(np.maximum(diff, 1e-300)), -1e9)
    return np.array(pts, dtype=float)


def interpolatory_weights(nodes: np.ndarray, a: float, b: float) -> np.ndarray:
    """Compute exact-in-float64 interpolatory quadrature weights for nodes on [a, b]
    via Chebyshev-basis Vandermonde (well-conditioned on [a, b])."""
    k = len(nodes)
    t = (2.0 * nodes - (a + b)) / (b - a)
    # V[m, j] = T_m(t_j)
    V = np.zeros((k, k), dtype=float)
    V[0, :] = 1.0
    if k > 1:
        V[1, :] = t
    for m in range(2, k):
        V[m, :] = 2.0 * t * V[m - 1, :] - V[m - 2, :]
    # Exact integrals of T_m(t) on [-1, 1] scaled by (b - a) / 2
    rhs = np.zeros(k, dtype=float)
    for m in range(k):
        if m % 2 == 0:
            rhs[m] = (b - a) / (1.0 - m * m)
    return np.linalg.solve(V, rhs)


def exact_f_half(x: float) -> float:
    return 0.5 * (math.erf(math.sqrt(math.pi) * x) - math.erf(math.sqrt(math.pi) * x / 2.0))


def exact_f_scale(x: float, M: float) -> float:
    return 0.5 * (math.erf(math.sqrt(math.pi) * x) - math.erf(math.sqrt(math.pi) * x / M))


def exact_f_shift(x: float) -> float:
    return 0.5 * (math.erf(math.sqrt(math.pi) * x) - math.erf(math.sqrt(math.pi) * (x - 1.0)))


def main():
    print("=== 1. Uniform Finite-Difference Gaussian Split for y * exp(-pi y^2) ===")
    getcontext().prec = 60
    pi = Decimal("3.14159265358979323846264338327950288419716939937510582097494")
    for lam in [20, 40]:
        delta = Decimal(2) ** (-(lam // 2 + 6))
        max_err = Decimal(0)
        for y_val in [0, 1e-6, 0.1, 0.3, 0.5, 1.0, 2.0, 5.0, 10.0, 50.0, 1e4]:
            y = Decimal(str(y_val))
            truth = y * (-pi * y * y).exp()
            approx = ((-pi * (y - delta) ** 2).exp() - (-pi * (y + delta) ** 2).exp()) / (4 * pi * delta)
            err = abs(truth - approx)
            if err > max_err:
                max_err = err
        print(f"  lam={lam:2d}, delta=2^-{lam//2+6:2d}: max_err={float(max_err):.3e} vs 2^-{lam}={2.0**(-lam):.3e}")

    print("\n=== 2. Max Bernstein Ellipse rho for f_half on u in [1/2, 1] ===")
    best_rho = 1.0
    for rho in np.linspace(1.5, 5.8, 431):
        th = np.linspace(0, 2 * math.pi, 2000)
        a_r = 0.5 * (rho + 1.0 / rho)
        b_r = 0.5 * (rho - 1.0 / rho)
        re_u = 0.75 + 0.25 * a_r * np.cos(th)
        im_u = 0.25 * b_r * np.sin(th)
        min_re_u2 = float(np.min(re_u ** 2 - im_u ** 2))
        if min_re_u2 > 0.01:
            best_rho = rho
    print(f"  Max rho with min Re(u^2) > 0.01: rho = {best_rho:.3f} (log2(rho) = {math.log2(best_rho):.3f} bits/node)")

    print("\n=== 3. Nested Leja Quadrature Convergence on f_half(x), u in [1/2, 1] ===")
    nodes_half = leja_points_on_interval(40, 0.5, 1.0)
    xs = [0.01, 0.25, 0.7, 1.0, 1.5, 2.5, 5.0, 10.0, 25.0, 100.0, 1e5]
    for k in [4, 8, 12, 16, 20, 24, 28, 32]:
        w = interpolatory_weights(nodes_half[:k], 0.5, 1.0)
        u = nodes_half[:k]
        max_e = 0.0
        for x in xs:
            val = float(np.sum(w * (x * np.exp(-math.pi * (u * x) ** 2))))
            max_e = max(max_e, abs(val - exact_f_half(x)))
        print(f"  k={k:2d}: max_err over x in [0.01..1e5] = {max_e:.3e}, sum|w|={np.sum(np.abs(w)):.3f}")

    print("\n=== 4. Nested Leja Quadrature on f_shift(x), u in [0, 1] (Super-exponential!) ===")
    nodes_shift = leja_points_on_interval(28, 0.0, 1.0)
    for k in [4, 8, 12, 16, 20, 24]:
        w = interpolatory_weights(nodes_shift[:k], 0.0, 1.0)
        u = nodes_shift[:k]
        max_e = 0.0
        for x in [-10.0, -1.0, 0.0, 0.3, 0.5, 1.0, 2.0, 5.0, 20.0]:
            val = float(np.sum(w * np.exp(-math.pi * (x - u) ** 2)))
            max_e = max(max_e, abs(val - exact_f_shift(x)))
        print(f"  k={k:2d}: max_err = {max_e:.3e}, sum|w|={np.sum(np.abs(w)):.3f}")

    print("\n=== 5. 3D Smolyak Sparse Grid Test on prod_{i=1}^3 f_half(x_i) ===")
    # Precompute Delta^(k) weights on nested nodes_half[0..L-1]
    L_max = 30
    w_lvl = [np.zeros(L_max)]
    for k in range(1, L_max + 1):
        wk = np.zeros(L_max)
        wk[:k] = interpolatory_weights(nodes_half[:k], 0.5, 1.0)
        w_lvl.append(wk)
    d_lvl = [w_lvl[k] - w_lvl[k - 1] for k in range(1, L_max + 1)]

    test_triples = [
        (1.0, 1.5, 2.2),
        (0.3, 3.0, 0.8),
        (0.05, 1.2, 4.0),
        (2.0, 2.0, 2.0),
    ]
    for L in [12, 18, 24, 30]:
        # Build combined 3D Smolyak weights W[j1, j2, j3] for j1+j2+j3 <= L-3 (0-indexed)
        # Wait: k1+k2+k3 <= L with k_i >= 1 => 0-indexed j_i < k_i => j1+j2+j3 <= L - 3
        W = {}
        for k1 in range(1, L - 1):
            for k2 in range(1, L - k1):
                for k3 in range(1, L - k1 - k2 + 1):
                    dw1 = d_lvl[k1 - 1][:k1]
                    dw2 = d_lvl[k2 - 1][:k2]
                    dw3 = d_lvl[k3 - 1][:k3]
                    for j1 in range(k1):
                        if dw1[j1] == 0.0:
                            continue
                        for j2 in range(k2):
                            p12 = dw1[j1] * dw2[j2]
                            if p12 == 0.0:
                                continue
                            for j3 in range(k3):
                                key = (j1, j2, j3)
                                W[key] = W.get(key, 0.0) + p12 * dw3[j3]
        max_e = 0.0
        for (x1, x2, x3) in test_triples:
            truth = exact_f_half(x1) * exact_f_half(x2) * exact_f_half(x3)
            g1 = x1 * np.exp(-math.pi * (nodes_half[:L] * x1) ** 2)
            g2 = x2 * np.exp(-math.pi * (nodes_half[:L] * x2) ** 2)
            g3 = x3 * np.exp(-math.pi * (nodes_half[:L] * x3) ** 2)
            approx = sum(val * g1[j1] * g2[j2] * g3[j3] for (j1, j2, j3), val in W.items())
            max_e = max(max_e, abs(approx - truth))
        n_nodes = len(W)
        binom_ref = math.comb(L, 3)
        sum_abs_w = sum(abs(v) for v in W.values())
        print(f"  d=3, L={L:2d}: distinct_nodes={n_nodes:4d} (C(L,3)={binom_ref:4d}), max_err={max_e:.3e}, sum|W|={sum_abs_w:.2e}")

    print("\n=== 6. Finite-n Scorecard Comparison: Tier 3 B_d(R_m) (sqrt(60)) vs Smolyak Tier 3 (sqrt(48)) ===")
    # Compare exact beta=5/4 vs beta=1.0 in R4_R14_HOIST model
    for n in [64, 128, 256, 512, 2048, 16384]:
        # Quick check of optimal (a, d) for alpha=12, beta=1.25 vs beta=1.0
        def best_ops(beta_d):
            best = 1e9
            best_ad = None
            for a in range(4, min(2 * int(math.sqrt(n)) + 40, n)):
                for d in range(2, a + 1):
                    g = math.ceil(a / d)
                    logB = n / a + 1.0
                    logY = g * logB
                    # Match R4_R14_HOIST formula from r14_little_bird_scorecard.py
                    # q+L0 = 2 log2(a) + 2 logB + log2(logB)
                    qL0 = 2 * math.log2(a) + 2 * logB + math.log2(max(2.0, logB))
                    br = max(0.0, a + d - 3)
                    r_w = math.ceil(g / max(2, int(logB // 4))) if g > 1 else 1
                    sl = d * math.log2(2 * r_w + 4)
                    Y_term = 12.0 * logY
                    n_term = beta_d * d * math.log2(n)
                    appA = 4.0 * (a + 5 * d)
                    tot = qL0 + br + sl + Y_term + n_term + appA
                    if tot < best:
                        best = tot
                        best_ad = (a, d, g)
            return best, best_ad
        b_old, ad_old = best_ops(1.25)
        b_new, ad_new = best_ops(1.00)
        print(f"  n={n:5d}: old(beta=5/4) 2^{b_old:7.1f} {ad_old} -> Smolyak(beta=1) 2^{b_new:7.1f} {ad_new} (SAVE {b_old-b_new:6.1f} b!)")


if __name__ == "__main__":
    main()
