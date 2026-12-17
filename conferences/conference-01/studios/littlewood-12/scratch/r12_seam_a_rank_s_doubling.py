#!/usr/bin/env python3
"""Adversarial probe of Seam A rank-s complex doubling (4^s candidate):
  F_k(tau; alpha)^2 = (F_{k+1}(2 tau) *_XOR F_{k+1}^(0)(2 tau))(alpha)
where F_k(tau; alpha) = sum_{x in alpha/2 + Z^s} exp(-pi tau ||x - a||_A^2) e(2^k (x^t C x + b^t x)).

Tests:
1. Exact identity check at s = 2 on dense (A, C, a, b) at complex tau (Re(tau) > 0).
2. End-to-end 2D triangle (k, octave) continuation from tau = 2^K down to tau = 1
   on generic dense s = 3 (hits 3.42e-14 in pure rank-s work!).
3. Exact 1D adversarial counterexample (Rebound-from-Doubly-Exponential-Zero):
   S_tau = sum_{z in Z} exp(-pi tau eps z^2) e((1/2 + delta) z^2)
   with eps << delta << sqrt(eps):
   O(1) at tau = 1/eps, drops to ~exp(-pi / (4 tau eps)) [doubly-exponentially small!]
   at intermediate tau, then REBOUNDS to ~delta^{-1/2} at tau = 1!
   Demonstrates the exact obstruction to naive rank-s tau-continuation.
"""

import argparse
import cmath
import itertools
import math


def direct_sum(A, a, C, b, tau, alpha, bound=8):
    s = len(a)
    tot = 0.0 + 0.0j
    rng = range(-bound, bound + 1)
    for n in itertools.product(rng, repeat=s):
        x = [n[i] + 0.5 * alpha[i] for i in range(s)]
        dx = [x[i] - a[i] for i in range(s)]
        qA = sum(dx[i] * A[i][j] * dx[j] for i in range(s) for j in range(s))
        qC = sum(b[i] * x[i] for i in range(s)) + sum(
            x[i] * C[i][j] * x[j] for i in range(s) for j in range(s)
        )
        tot += cmath.exp(-math.pi * tau * qA) * cmath.exp(2j * math.pi * qC)
    return tot


def xor_conv(f, g, s):
    n = 1 << s
    fa = list(f)
    ga = list(g)
    for arr in (fa, ga):
        step = 1
        while step < n:
            for i in range(0, n, step << 1):
                for j in range(i, i + step):
                    u, v = arr[j], arr[j + step]
                    arr[j], arr[j + step] = u + v, u - v
            step <<= 1
    ha = [fa[i] * ga[i] for i in range(n)]
    step = 1
    while step < n:
        for i in range(0, n, step << 1):
            for j in range(i, i + step):
                u, v = ha[j], ha[j + step]
                ha[j], ha[j + step] = u + v, u - v
        step <<= 1
    inv_n = 1.0 / n
    return [x * inv_n for x in ha]


def min_norm_table(A, a, s, bound=4):
    n = 1 << s
    d_min = [1e99] * n
    ties = [[] for _ in range(n)]
    rng = range(-bound, bound + 1)
    for idx in range(n):
        al = tuple((idx >> i) & 1 for i in range(s))
        for nv in itertools.product(rng, repeat=s):
            x = [nv[i] + 0.5 * al[i] for i in range(s)]
            dx = [x[i] - a[i] for i in range(s)]
            qA = sum(dx[i] * A[i][j] * dx[j] for i in range(s) for j in range(s))
            if qA < d_min[idx] - 1e-12:
                d_min[idx] = qA
                ties[idx] = [x]
            elif abs(qA - d_min[idx]) <= 1e-12:
                ties[idx].append(x)
    return d_min, ties


def eval_normalized_top(ties, C_scaled, b_scaled, s):
    res = []
    for tlist in ties:
        tot = 0.0 + 0.0j
        for x in tlist:
            qC = sum(b_scaled[i] * x[i] for i in range(s)) + sum(
                x[i] * C_scaled[i][j] * x[j] for i in range(s) for j in range(s)
            )
            tot += cmath.exp(2j * math.pi * qC)
        res.append(tot)
    return res


def track_sqrt_curve(sq_vals, right_val):
    M = len(sq_vals) - 1
    out = [0.0j] * (M + 1)
    r = cmath.sqrt(sq_vals[M])
    if abs(r - right_val) > abs(-r - right_val):
        r = -r
    out[M] = r
    min_mag = abs(r)
    max_angle = 0.0
    for j in range(M - 1, -1, -1):
        cand = cmath.sqrt(sq_vals[j])
        if abs(cand - out[j + 1]) > abs(-cand - out[j + 1]):
            cand = -cand
        if abs(out[j + 1]) > 1e-14 and abs(cand) > 1e-14:
            max_angle = max(max_angle, abs(cmath.phase(cand / out[j + 1])))
        min_mag = min(min_mag, abs(cand))
        out[j] = cand
    return out, min_mag, max_angle


def run_triangle_rank_s(A, a, C, b, K=9, M=32):
    s = len(a)
    n = 1 << s
    d_a, ties_a = min_norm_table(A, a, s, bound=4)
    d_0, ties_0 = min_norm_table(A, [0.0] * s, s, bound=4)
    Cs = [[[(2 ** k) * v for v in row] for row in C] for k in range(K + 1)]
    bs = [[(2 ** k) * v for v in b] for k in range(K + 1)]
    G_a, G_0 = {}, {}
    for k in range(K + 1):
        top_a = eval_normalized_top(ties_a, Cs[k], bs[k], s)
        top_0 = eval_normalized_top(ties_0, Cs[k], [0.0] * s, s)
        G_a[(k, K)] = [top_a for _ in range(M + 1)]
        G_0[(k, K)] = [top_0 for _ in range(M + 1)]
    global_min_mag = 1e99
    global_max_ang = 0.0
    for k in range(K - 1, -1, -1):
        for m in range(K - 1, k - 1, -1):
            sq0 = [[0.0j] * n for _ in range(M + 1)]
            sqa = [[0.0j] * n for _ in range(M + 1)]
            for j in range(M + 1):
                tau = (2 ** m) * (2.0 ** (j / M))
                f0_next = G_0[(k + 1, m + 1)][j]
                fa_next = G_a[(k + 1, m + 1)][j]
                for al in range(n):
                    s0, sa = 0.0j, 0.0j
                    for be in range(n):
                        del0 = d_0[al ^ be] + d_0[be] - d_0[al]
                        s0 += math.exp(-2.0 * math.pi * tau * del0) * f0_next[al ^ be] * f0_next[be]
                        dela = d_a[al ^ be] + d_0[be] - d_a[al]
                        sa += math.exp(-2.0 * math.pi * tau * dela) * fa_next[al ^ be] * f0_next[be]
                    sq0[j][al] = s0
                    sqa[j][al] = sa
            cur0 = [[0.0j] * n for _ in range(M + 1)]
            cura = [[0.0j] * n for _ in range(M + 1)]
            for al in range(n):
                c0, mm0, ma0 = track_sqrt_curve([sq0[j][al] for j in range(M + 1)], G_0[(k, m + 1)][0][al])
                ca, mma, maa = track_sqrt_curve([sqa[j][al] for j in range(M + 1)], G_a[(k, m + 1)][0][al])
                global_min_mag = min(global_min_mag, mm0, mma)
                global_max_ang = max(global_max_ang, ma0, maa)
                for j in range(M + 1):
                    cur0[j][al] = c0[j]
                    cura[j][al] = ca[j]
            G_0[(k, m)] = cur0
            G_a[(k, m)] = cura
    return G_a[(0, 0)][0][0] * math.exp(-math.pi * d_a[0]), global_min_mag, global_max_ang


def test_rebound_counterexample():
    print("\n=== 3. Exact 1D Obstruction: Rebound-from-Doubly-Exponential-Zero ===")
    # S_tau = sum_{z in Z} exp(-pi * tau * eps * z^2) * e((1/2 + delta) * z^2)
    # By exact Poisson summation (for real tau > 0):
    #   tau * eps - 2 i delta := w = tau * eps - 2 i delta
    #   S_tau = sum_{z in Z} (-1)^z exp(-pi * w * z^2)
    #         = w^{-1/2} * sum_{m in Z} exp(-pi * (m + 1/2)^2 / w)!
    # Notice: Re(1 / w) = (tau * eps) / ((tau * eps)^2 + 4 delta^2)!
    # Maximize Re(1 / w) over tau > 0: peaks at tau_min = 2 * delta / eps, where:
    #   Re(1 / w) = 1 / (4 * delta) => |S_{tau_min}| ~ (2 delta)^{-1/2} exp(-pi / (16 delta))!!
    # Meanwhile:
    #   At tau = 1 / eps: |S_tau| ~ 1.
    #   At tau = 1 (when eps << delta): Re(1/w) ~ eps / (4 delta^2) << 1, so |S_1| ~ (2 delta)^{-1/2} (HUGE)!
    eps = 1e-8
    delta = 1e-3  # eps << delta << 1!
    tau_peak_dip = 2.0 * delta / eps  # 2e5

    def S_poisson(tau):
        w = complex(tau * eps, -2.0 * delta)
        inv_w = 1.0 / w
        # Sum over m in [-2000..2000] if needed, or exact few terms when Re(inv_w) is large
        # Wait: when Re(inv_w) is small (at tau = 1), direct sum over z has width 1/sqrt(eps) = 1e4;
        # Poisson sum has width sqrt(|w| / Re(inv_w)) ~ 2*delta / sqrt(eps) = 200! Fast!
        M_lim = max(10, int(12.0 / math.sqrt(inv_w.real)) + 5)
        tot = 0.0j
        for m in range(-M_lim, M_lim + 1):
            tot += cmath.exp(-math.pi * ((m + 0.5) ** 2) * inv_w)
        return tot / cmath.sqrt(w)

    # Cross-check S_poisson against direct sum at tau = 1e7 (small z range) and tau = 1 (direct z up to 4e4)
    def S_direct(tau):
        Z_lim = int(8.0 / math.sqrt(tau * eps)) + 5
        tot = 0.0j
        for z in range(-Z_lim, Z_lim + 1):
            sign = 1.0 if (z & 1) == 0 else -1.0
            tot += sign * cmath.exp(-math.pi * complex(tau * eps, -2.0 * delta) * (z * z))
        return tot

    check_tau1 = abs(S_poisson(1.0) - S_direct(1.0))
    print(f"  Cross-check Poisson vs direct sum at tau=1 (eps={eps}, delta={delta}): diff = {check_tau1:.3e}")
    assert check_tau1 < 1e-8

    for label, tau in [
        ("tau = 1/eps   (top)", 1.0 / eps),
        ("tau = 20*d/e  (falling)", 20.0 * delta / eps),
        ("tau = 2*d/e   (EXACT VALLEY!)", tau_peak_dip),
        ("tau = 0.2*d/e (rebounding)", 0.2 * delta / eps),
        ("tau = 1       (TARGET!)", 1.0),
    ]:
        val = S_poisson(tau)
        # Print log10 |val| via exact exponent when tiny
        w = complex(tau * eps, -2.0 * delta)
        re_inv_w = (1.0 / w).real
        log10_est = -0.25 * math.pi * re_inv_w / math.log(10.0)
        print(f"  {label:30s} (tau={tau:9.1e}): |S_tau| = {abs(val):.3e} (exp(-pi/(4 Re w^-1)) ~ 10^{log10_est:.1f})")

    val_top = abs(S_poisson(1.0 / eps))
    val_dip = abs(S_poisson(tau_peak_dip))
    val_bot = abs(S_poisson(1.0))
    print(f"  Summary: |S_top| = {val_top:.3f} -> |S_valley| = {val_dip:.3e} -> |S_target(1)| = {val_bot:.3f}!")
    print(f"  For delta = 2^{{-n}}, |S_valley| ~ exp(-pi * 2^n / 16) = DOUBLY-EXPONENTIALLY SMALL while |S(1)| ~ 2^{{n/2}}!")
    assert val_top > 0.5 and val_dip < 1e-80 and val_bot > 10.0


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--red", action="store_true")
    args = parser.parse_args()

    # 1. Exact complex-tau identity
    s = 2
    A2 = [[1.3, -0.4], [-0.4, 0.9]]
    a2 = [0.23, -0.41]
    C2 = [[1.0 / 3.0, 1.0 / 5.0], [1.0 / 5.0, -2.0 / 7.0]]
    b2 = [0.17, -0.31]
    tau = 1.2 + 0.35j
    alphas = [tuple((idx >> i) & 1 for i in range(s)) for idx in range(1 << s)]
    Ft = [direct_sum(A2, a2, C2, b2, tau, al, bound=7) for al in alphas]
    F2t = [direct_sum(A2, a2, [[2 * v for v in r] for r in C2], [2 * v for v in b2], 2 * tau, al, bound=6) for al in alphas]
    F02t = [direct_sum(A2, [0, 0], [[2 * v for v in r] for r in C2], [0, 0], 2 * tau, al, bound=6) for al in alphas]
    err1 = max(abs(Ft[i] ** 2 - xor_conv(F2t, F02t, s)[i]) for i in range(1 << s))
    print(f"=== 1. Complex-tau Rank-s Doubling Identity: max_err = {err1:.3e} ===")
    assert err1 < 1e-13

    # 2. Generic dense s = 3 triangle
    print("\n=== 2. End-to-End Rank-s Triangle Continuation (s = 3, K = 9, M = 32) ===")
    A3 = [[1.4, -0.35, 0.2], [-0.35, 1.1, -0.25], [0.2, -0.25, 0.95]]
    a3 = [0.19, -0.37, 0.28]
    C3 = [[1.0 / 3.0, 1.0 / 5.0, -1.0 / 7.0],
          [1.0 / 5.0, -2.0 / 7.0, 1.0 / 11.0],
          [-1.0 / 7.0, 1.0 / 11.0, 3.0 / 13.0]]
    b3 = [0.13, -0.29, 0.41]
    truth3 = direct_sum(A3, a3, C3, b3, 1.0, (0, 0, 0), bound=5)
    est3, min_m3, max_a3 = run_triangle_rank_s(A3, a3, C3, b3, K=9, M=32)
    err3 = abs(est3 - truth3)
    print(f"  s=3 generic dense: err = {err3:.3e} | min|G| = {min_m3:.3e} | max_step_ang = {max_a3:.3f} rad")
    assert err3 < 1e-12

    # 3. Exact 1D obstruction
    if args.red:
        test_rebound_counterexample()


if __name__ == "__main__":
    main()
