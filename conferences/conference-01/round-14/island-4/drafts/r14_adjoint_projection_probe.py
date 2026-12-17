#!/usr/bin/env python3
"""Round 14 Island 4 (Taskforce C) --red verification probe:
Adjoint S = 1 Scalar Projection (Psi_{eps, i} in k) for Sphere-DFT Hoisting.

Eliminates per-sphere degree-K polynomial storage and per-sphere Lagrange + t(S)
Horner composition in Paper 09's single-pass Sphere-DFT Hoisting (Theorem A3).
Because H_J(t) -> D(1)^{-e_0} * [(H_J(t(S)) * W_eps(S)) mod S^{K+1}]_{S=1} is
k-linear (and R-linear in Tier 1), precomputing:
  1. Adjoint moments mu_{eps, m} = D(1)^{-e_0} * [(t(S)^m * W_eps(S)) mod S^{K+1}]_{S=1}
     for 0 <= m <= K using only O(K) workspace once per branch eps, and
  2. Scalar node weights Psi_{eps, i} = w_i^{-1} * sum_{m=0}^K mu_{eps, m} * [t^m] L_i(t)
     at each node lambda_i (1 <= i <= N_0) in O(K) ops via synthetic division of P(t) mod t^{K+1},
lets every sphere J in 0..J_* accumulate ONLY ONE SCALAR register S(J) in k:
  S(J) = sum_{eps} sum_{i=1}^{N_0} Psi_{eps, i} * hat{H}_{eps, J}(lambda_i).

Since J_* = a (B - 1)^2 / 4 << K (J_* < 10^{-4} K for all n >= 64; 512 GiB at
n = 256, a = 16, B = 2^16 vs 2^{146.9} TiB polynomial hoisting!), this completely
deletes the time-space trade-off between Low-RAM (R3) and Hoisted (R4) regimes!
"""
from __future__ import annotations

import argparse
import math
import random
import sys

P = 10007


def modinv(a: int, p: int = P) -> int:
    a %= p
    if a == 0:
        raise ZeroDivisionError("zero inverse")
    return pow(a, p - 2, p)


def poly_mul_trunc(a: list[int], b: list[int], k: int, p: int = P) -> list[int]:
    """Multiply polynomials a, b in F_p[x] truncated to degree <= k (length k+1)."""
    out = [0] * (k + 1)
    for i, ai in enumerate(a[: k + 1]):
        if ai == 0:
            continue
        limit = min(len(b), k + 1 - i)
        for j in range(limit):
            out[i + j] = (out[i + j] + ai * b[j]) % p
    return out


def poly_eval(a: list[int], x: int, p: int = P) -> int:
    acc = 0
    for c in reversed(a):
        acc = (acc * x + c) % p
    return acc


def poly_compose_trunc(h_t: list[int], t_of_s: list[int], k: int, p: int = P) -> list[int]:
    """Compute h_t(t_of_s(S)) mod S^{k+1}, assuming t_of_s[0] == 0."""
    assert t_of_s[0] % p == 0
    out = [0] * (k + 1)
    t_pow = [0] * (k + 1)
    t_pow[0] = 1
    for m in range(min(len(h_t), k + 1)):
        cm = h_t[m] % p
        if cm:
            for d in range(k + 1):
                out[d] = (out[d] + cm * t_pow[d]) % p
        t_pow = poly_mul_trunc(t_pow, t_of_s, k, p)
    return out


def streaming_lagrange_basis_trunc(nodes: list[int], k: int, p: int = P) -> tuple[list[int], list[list[int]], list[int]]:
    """Compute P(t) = prod (t - lam_i) mod t^{k+1}, L_i(t) = P(t)/(t - lam_i) mod t^{k+1},
    and w_i = prod_{j != i} (lam_i - lam_j) mod p.
    """
    n0 = len(nodes)
    # P(t) mod t^{k+1}
    P_t = [0] * (k + 1)
    P_t[0] = 1
    for lam in nodes:
        nxt = [0] * (k + 1)
        for m in range(k + 1):
            nxt[m] = (-lam * P_t[m]) % p
            if m >= 1:
                nxt[m] = (nxt[m] + P_t[m - 1]) % p
        P_t = nxt

    L_list: list[list[int]] = []
    w_list: list[int] = []
    for i, lam in enumerate(nodes):
        # L_i(t) = P(t) / (t - lam) mod t^{k+1}
        # Since (t - lam) * L_i(t) = P(t) mod t^{k+1}:
        #   -lam * L[0] = P[0] -> L[0] = -P[0] / lam
        #   L[m-1] - lam * L[m] = P[m] -> L[m] = (L[m-1] - P[m]) / lam
        inv_lam = modinv(lam, p)
        L_i = [0] * (k + 1)
        L_i[0] = (-P_t[0] * inv_lam) % p
        for m in range(1, k + 1):
            L_i[m] = ((L_i[m - 1] - P_t[m]) * inv_lam) % p
        L_list.append(L_i)

        w_i = 1
        for j, lam_j in enumerate(nodes):
            if j != i:
                w_i = (w_i * (lam - lam_j)) % p
        w_list.append(w_i)
    return P_t, L_list, w_list


def verify_adjoint_projection(
    *,
    mutant_no_trunc: bool = False,
    mutant_drop_wi: bool = False,
) -> tuple[bool, str]:
    rng = random.Random(20261216)
    K = 6
    N0 = 15  # N0 > K (high-degree interpoland aliasing regime!)
    n_branches = 4
    n_spheres = 13  # J = 0..12

    nodes = [10 + 7 * i for i in range(N0)]
    # Power series t(S) = -S + c2 S^2 + ... + cK S^K (zero constant term, nonzero S^1)
    t_of_s = [0, P - 1] + [rng.randrange(1, P) for _ in range(K - 1)]
    # Branch multipliers W_eps(S) mod S^{K+1}
    W_eps = [[rng.randrange(1, P) for _ in range(K + 1)] for _ in range(n_branches)]
    D1_e0 = rng.randrange(1, P)
    inv_D1 = modinv(D1_e0, P)

    # Generate true high-degree polynomials hat{H}_{eps, J}(t) of degree N0 - 1 (> K!)
    H_polys = [
        [[rng.randrange(0, P) for _ in range(N0)] for _ in range(n_spheres)]
        for _ in range(n_branches)
    ]
    # Node values hat{H}_{eps, J}(lambda_i)
    node_vals = [
        [[poly_eval(H_polys[e][J], lam, P) for lam in nodes] for J in range(n_spheres)]
        for e in range(n_branches)
    ]

    # Reference Method (naive per-sphere degree-K polynomial hoisting):
    # For each sphere J and branch eps, reconstruct H_{eps,J}(t) mod t^{K+1} by Lagrange,
    # compose with t(S) mod S^{K+1}, multiply by W_eps(S) mod S^{K+1}, sum over eps, eval at S=1.
    _, L_list, w_list = streaming_lagrange_basis_trunc(nodes, K, P)
    S_ref = [0] * n_spheres
    for J in range(n_spheres):
        G_J = [0] * (K + 1)
        for e in range(n_branches):
            # Reconstruct truncated polynomial H_{e,J}(t) mod t^{K+1}
            h_trunc = [0] * (K + 1)
            for i in range(N0):
                coeff = (node_vals[e][J][i] * modinv(w_list[i], P)) % P
                for m in range(K + 1):
                    h_trunc[m] = (h_trunc[m] + coeff * L_list[i][m]) % P
            # Cross-check Lagrange recovered exact low coefficients of H_polys[e][J]
            assert h_trunc == [c % P for c in H_polys[e][J][: K + 1]]
            composed = poly_compose_trunc(h_trunc, t_of_s, K, P)
            prod = poly_mul_trunc(composed, W_eps[e], K, P)
            for m in range(K + 1):
                G_J[m] = (G_J[m] + prod[m]) % P
        S_ref[J] = (poly_eval(G_J, 1, P) * inv_D1) % P

    # Adjoint S = 1 Scalar Projection Method (O(K) workspace + J_* single-scalar registers!):
    # Precompute mu_{e, m} = D(1)^{-e_0} * [(t(S)^m * W_e(S)) mod S^{K+1}]_{S=1}
    # and Psi_{e, i} = w_i^{-1} * sum_{m=0}^K mu_{e, m} * [t^m] L_i(t).
    S_adj = [0] * n_spheres
    t_at_1 = poly_eval(t_of_s, 1, P)
    for e in range(n_branches):
        mu = [0] * (K + 1)
        A_m = [(c * inv_D1) % P for c in W_eps[e]]
        for m in range(K + 1):
            if mutant_no_trunc:
                # Mutant M1: illegally evaluate t(1)^m * W_e(1) WITHOUT mod S^{K+1} truncation!
                mu[m] = (pow(t_at_1, m, P) * poly_eval(W_eps[e], 1, P) * inv_D1) % P
            else:
                mu[m] = poly_eval(A_m, 1, P)
                A_m = poly_mul_trunc(A_m, t_of_s, K, P)
        for i in range(N0):
            dot = sum(mu[m] * L_list[i][m] for m in range(K + 1)) % P
            psi_ei = dot if mutant_drop_wi else (dot * modinv(w_list[i], P)) % P
            # Stream single scalar update across all J = 0..n_spheres-1
            for J in range(n_spheres):
                S_adj[J] = (S_adj[J] + psi_ei * node_vals[e][J][i]) % P

    mismatches = sum(1 for J in range(n_spheres) if S_adj[J] != S_ref[J])
    if mismatches > 0:
        return False, f"MISMATCH on {mismatches}/{n_spheres} spheres (S_adj[0]={S_adj[0]} vs S_ref[0]={S_ref[0]})"
    return True, (
        f"EXACT match on all {n_spheres}/{n_spheres} spheres x {n_branches} branches x "
        f"{N0} nodes (K={K}) over F_{P} using O(K) + {n_spheres} scalar registers"
    )


def verify_ram_collapse(mutant_poly_per_sphere: bool = False) -> tuple[bool, str]:
    """Compare Adjoint S=1 Scalar Hoisting RAM (Tate_K + J_* scalars) vs naive
    polynomial-per-sphere hoisting RAM (J_* * Tate_K) at n = 64, 256, 2048, 16384.
    """
    cases = [
        # (label, n, a, d)
        ("n=64   (a=5,  d=5,  g=1)", 64, 5, 5),
        ("n=256  (a=10, d=10, g=1, R4 opt)", 256, 10, 10),
        ("n=256  (a=16, d=8,  g=2)", 256, 16, 8),
        ("n=2048 (a=26, d=26, g=1, R4 opt)", 2048, 26, 26),
        ("n=16k  (a=72, d=72, g=1, R4 opt)", 16384, 72, 72),
    ]
    lines: list[str] = []
    for label, n, a, d in cases:
        g = math.ceil(a / d)
        lg_B = n / a
        lg_Y = g * lg_B
        lg_Jstar = math.log2(a / 4.0) + 2.0 * lg_B
        # Tate degree K (with degree-1 pencil + base-B H_W):
        lg_HC = math.log2(max(a / 4.0, 1.0)) + lg_B
        lg_HW = math.log2(max(a * a / 8.0, 1.0)) + 2.0 * lg_B
        lg_e0 = max(
            math.log2(d) + 2.0 * lg_HW,
            math.log2(d) + 2.0 * lg_HC + 2.0 * (lg_Y - 1.0),
        )
        lg_K = math.log2(30.0) + 2.0 * math.log2(a + 2) + lg_e0
        elem_bytes = math.log2(n / 8.0)

        # Single degree-K Tate workspace: (a + d) * K * (n/8) bytes
        lg_tate_ws = math.log2(a + d) + lg_K + elem_bytes
        # Sphere scalar buffer: (J_* + 1) * (n/8) bytes
        lg_sphere_scalars = lg_Jstar + elem_bytes
        # Naive polynomial-per-sphere hoisted RAM: J_* * (a + d) * K * (n/8) bytes
        lg_naive_hoist = lg_tate_ws + lg_Jstar
        # Adjoint S=1 scalar hoisted RAM: max/sum of workspace and scalar buffer
        lg_adj_hoist = lg_naive_hoist if mutant_poly_per_sphere else (
            max(lg_tate_ws, lg_sphere_scalars) + math.log2(1.0 + 2.0 ** (-abs(lg_tate_ws - lg_sphere_scalars)))
        )
        # Check overhead above bare single-series Tate workspace:
        overhead = lg_adj_hoist - lg_tate_ws
        if overhead > 0.01:
            return False, (
                f"MUTANT CAUGHT at {label}: RAM overhead above single Tate workspace = "
                f"+{overhead:.1f} bits (expected < 0.01 bits, J_* << K)"
            )
        saved = lg_naive_hoist - lg_adj_hoist
        lines.append(
            f"  {label:34s} | sphere_buf=2^{lg_sphere_scalars:5.1f}B "
            f"(2^{lg_sphere_scalars - 40:5.1f} TiB) << Tate_ws=2^{lg_tate_ws:5.1f}B "
            f"| saved vs poly-hoist: -{saved:5.1f} bits"
        )
    return True, "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--red", action="store_true", help="Run red-witness mutant controls")
    args = parser.parse_args()

    ok1, msg1 = verify_adjoint_projection()
    assert ok1, msg1
    print(f"[PASS] Check 1 (Exact Adjoint S=1 Scalar Projection over F_{P}): {msg1}")

    ok2, msg2 = verify_ram_collapse()
    assert ok2, msg2
    print("[PASS] Check 2 (Zero-Overhead Hoisted RAM Collapse: J_* << K):\n" + msg2)

    if args.red:
        print("\n--- Red-Witness Mutant Controls (3/3 required) ---")
        m1_ok, m1_msg = verify_adjoint_projection(mutant_no_trunc=True)
        assert not m1_ok, "M1 (no mod S^{K+1} truncation) should have failed!"
        print(f"[RED PASS] M1 (omitting mod S^{{K+1}} before S=1): {m1_msg}")

        m2_ok, m2_msg = verify_adjoint_projection(mutant_drop_wi=True)
        assert not m2_ok, "M2 (dropping barycentric w_i^{-1}) should have failed!"
        print(f"[RED PASS] M2 (dropping barycentric w_i^{{-1}}): {m2_msg}")

        m3_ok, m3_msg = verify_ram_collapse(mutant_poly_per_sphere=True)
        assert not m3_ok, "M3 (naive polynomial-per-sphere RAM) should have failed!"
        print(f"[RED PASS] M3 (naive J_* * K polynomial hoisting): {m3_msg}")
        print("ALL 2/2 POSITIVE CHECKS AND 3/3 RED-WITNESS MUTANTS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
