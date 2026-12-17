#!/usr/bin/env python3
"""Seam A verifier: Symplectic self-duality of Paper 04's rank-2s lattice,
symplectic WHT +1-eigenstructure (including both Arf sign vectors),
zero-carry rank-s complex doubling, and exact 2D complex-tau semicircle moat.
"""
import cmath
import itertools
import math
import sys
import numpy as np


def make_symplectic_instance(s, seed=7):
    rng = np.random.default_rng(seed)
    R = rng.normal(size=(s, s))
    A = 0.4 * (R.T @ R) + 0.6 * np.eye(s)
    H = rng.normal(size=(s, s))
    H = 0.25 * (H + H.T)
    I = np.eye(s)
    Z = np.zeros((s, s))
    F1 = np.block([[I, Z], [-2.0 * H, I]])
    Gunit = np.block([[A, Z], [Z, np.linalg.inv(A)]])
    J = np.block([[Z, I], [-I, Z]])
    M1 = F1.T @ Gunit @ F1
    return A, H, F1, Gunit, J, M1


def eval_theta_cosets(M1, c_lat, tau, B_rad=5):
    r = M1.shape[0]
    pts = np.array(list(itertools.product(range(-B_rad, B_rad + 1), repeat=r)), dtype=float)
    res = {}
    for alpha in itertools.product((0, 1), repeat=r):
        X = c_lat[None, :] + np.array(alpha, dtype=float)[None, :] + 2.0 * pts
        norms = np.einsum("ij,jk,ik->i", X, M1, X)
        res[alpha] = float(np.sum(np.exp(-0.5 * math.pi * tau * norms)))
    return res


def symp_wht(table, s):
    keys = list(itertools.product((0, 1), repeat=2 * s))
    scale = 2.0 ** (-s)
    out = {}
    for a in keys:
        au, ak = a[:s], a[s:]
        tot = 0.0
        for b in keys:
            bu, bk = b[:s], b[s:]
            dot = sum(bu[i] * ak[i] + bk[i] * au[i] for i in range(s))
            tot += (-1.0 if (dot & 1) else 1.0) * table[b]
        out[a] = scale * tot
    return out


def test_symplectic_and_rank_s(red_symp=False):
    s = 2
    A, H, F1, Gunit, J, M1 = make_symplectic_instance(s, seed=7)
    J_use = np.eye(2 * s) if red_symp else J
    err_symp = float(np.max(np.abs(J_use @ M1 @ J_use.T - np.linalg.inv(M1))))
    assert err_symp < 1e-12, f"Symplectic duality failed: err={err_symp:.3e}"
    assert float(np.max(np.abs(F1.T @ J @ F1 - J))) < 1e-14
    assert abs(float(np.linalg.det(M1)) - 1.0) < 1e-12

    c0 = np.zeros(2 * s)
    th_1 = eval_theta_cosets(M1, c0, tau=1.0, B_rad=5)
    err_eig = max(abs(symp_wht(th_1, s)[k] - th_1[k]) for k in th_1)
    assert err_eig < 1e-13

    th_2 = eval_theta_cosets(M1, c0, tau=2.0, B_rad=4)
    th_half = eval_theta_cosets(M1, c0, tau=0.5, B_rad=6)
    W_th_2 = symp_wht(th_2, s)
    err_inv = max(abs(W_th_2[k] / th_half[k] - 2.0 ** (-s)) for k in th_2)
    assert err_inv < 1e-11

    # Shifted W(Theta_1(c)) equals phased unshifted dual sum
    c_shift = np.array([0.37, -0.21, 0.43, -0.15])
    th_1_c = eval_theta_cosets(M1, c_shift, tau=1.0, B_rad=5)
    W_th_1_c = symp_wht(th_1_c, s)
    pts = np.array(list(itertools.product(range(-5, 6), repeat=2 * s)), dtype=float)
    err_shift = 0.0
    for beta in th_1_c:
        N = np.array(beta, dtype=float)[None, :] + 2.0 * pts
        norms = np.einsum("ij,jk,ik->i", N, M1, N)
        phases = 0.5 * (N @ (J @ c_shift))
        rhs = np.sum(np.exp(-0.5 * math.pi * norms + 2j * math.pi * phases))
        err_shift = max(err_shift, abs(W_th_1_c[beta] - rhs))
    assert err_shift < 1e-13

    # Both Arf sign vectors lie in +1-eigenspace of W
    keys = list(itertools.product((0, 1), repeat=2 * s))
    arf0 = {a: (-1.0 if (sum(a[i] * a[s + i] for i in range(s)) & 1) else 1.0) for a in keys}
    arf1 = {a: (-1.0 if (sum(((a[i] ^ (1 if i == 0 else 0)) * a[s + i]) for i in range(s)) & 1) else 1.0) for a in keys}
    assert max(abs(symp_wht(arf0, s)[k] - arf0[k]) for k in keys) < 1e-14
    assert max(abs(symp_wht(arf1, s)[k] - arf1[k]) for k in keys) < 1e-14

    # Zero-carry rank-s complex doubling & cross-shift identities
    rng = np.random.default_rng(123)
    R = rng.normal(size=(s, s))
    As = 0.5 * (R.T @ R) + 0.8 * np.eye(s)
    Cs = 0.3 * rng.normal(size=(s, s))
    Cs = 0.5 * (Cs + Cs.T)
    av = np.array([0.31, -0.47])
    bv = np.array([0.19, 0.73])
    spts = np.array(list(itertools.product(range(-6, 7), repeat=s)), dtype=float)

    def S_coset(tau, a_v, b_v, al):
        X = 0.5 * np.array(al, dtype=float)[None, :] + spts
        diff = X - a_v[None, :]
        re_e = -math.pi * tau * np.einsum("ij,jk,ik->i", diff, As, diff)
        ph = tau * (np.einsum("ij,jk,ik->i", X, Cs, X) + X @ b_v)
        return complex(np.sum(np.exp(re_e + 2j * math.pi * ph)))

    skeys = list(itertools.product((0, 1), repeat=s))
    S1 = {al: S_coset(1.0, av, bv, al) for al in skeys}
    S1_0 = {al: S_coset(1.0, np.zeros(s), np.zeros(s), al) for al in skeys}
    S2_h = {al: S_coset(2.0, av, bv, al) for al in skeys}
    S2_0 = {al: S_coset(2.0, np.zeros(s), np.zeros(s), al) for al in skeys}
    S2_mid = {al: S_coset(2.0, 0.5 * av, 0.5 * bv, al) for al in skeys}
    err_sq = max(abs(S1[al] ** 2 - sum(S2_h[tuple(al[i] ^ be[i] for i in range(s))] * S2_0[be] for be in skeys)) for al in skeys)
    err_cs = max(abs(S1[al] * S1_0[al] - sum(S2_mid[tuple(al[i] ^ be[i] for i in range(s))] * S2_mid[be] for be in skeys)) for al in skeys)
    assert err_sq < 1e-14 and err_cs < 1e-14
    return err_symp, err_eig, err_shift, err_sq, err_cs


def test_2d_semicircle_moat(red_same_sign=False):
    eps = 1e-8
    delta = 1e-3
    R = 2.0 * delta / eps
    min_sum = 1e99
    max_prod = 0.0
    for deg in range(-89, 90):
        th = math.radians(deg)
        tau = R * cmath.exp(1j * th)
        wp = tau * eps - 2j * delta
        wm = (tau * eps - 2j * delta) if red_same_sign else (tau * eps + 2j * delta)
        s_re = (1.0 / wp).real + (1.0 / wm).real
        if not red_same_sign:
            exact = 1.0 / (2.0 * delta * math.cos(th))
            assert abs(s_re - exact) < 1e-9
        min_sum = min(min_sum, s_re)
        Sp = (wp ** -0.5) * sum(cmath.exp(-math.pi * (m + 0.5) ** 2 / wp) for m in range(-3, 4))
        Sm = (wm ** -0.5) * sum(cmath.exp(-math.pi * (m + 0.5) ** 2 / wm) for m in range(-3, 4))
        max_prod = max(max_prod, abs(Sp * Sm))
    assert min_sum >= 1.0 / (2.0 * delta) - 1e-9, f"Moat broken: min Re sum = {min_sum:.3f} < {1/(2*delta):.1f}"
    assert max_prod < 1e-150, f"Moat depth failed: max |S_+ S_-| = {max_prod:.3e}"
    return min_sum, max_prod


def main():
    red = sys.argv[2] if len(sys.argv) == 3 and sys.argv[1] == "--red" else None
    if red == "symp":
        try:
            test_symplectic_and_rank_s(red_symp=True)
            print("RED symp UNEXPECTEDLY PASSED")
            sys.exit(1)
        except AssertionError as e:
            print(f"RED symp REJECTED AS EXPECTED: {e}")
            sys.exit(0)
    if red == "moat":
        try:
            test_2d_semicircle_moat(red_same_sign=True)
            print("RED moat UNEXPECTEDLY PASSED")
            sys.exit(1)
        except AssertionError as e:
            print(f"RED moat REJECTED AS EXPECTED: {e}")
            sys.exit(0)

    e_sp, e_eig, e_sh, e_sq, e_cs = test_symplectic_and_rank_s()
    print(f"PASS symplectic WHT & rank-s: symp={e_sp:.2e}, eig={e_eig:.2e}, shift={e_sh:.2e}, sq={e_sq:.2e}, cross={e_cs:.2e}")
    min_sum, max_prod = test_2d_semicircle_moat()
    print(f"PASS 2D semicircle moat: min Re(1/w_+ + 1/w_-)={min_sum:.3f} == 500.000, max |S_+ S_-|={max_prod:.3e}")


if __name__ == "__main__":
    main()
