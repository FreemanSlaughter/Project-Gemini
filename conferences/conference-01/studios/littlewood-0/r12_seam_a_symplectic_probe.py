#!/usr/bin/env python3
"""Seam A probe: symplectic self-duality of Paper 04's rank-2s lattice,
symplectic WHT eigenstructure, and rank-s complex doubling sign-branch test.
"""
import cmath
import itertools
import math
import numpy as np


def make_symplectic_instance(s, seed=42):
    rng = np.random.default_rng(seed)
    R = rng.normal(size=(s, s))
    A = 0.4 * (R.T @ R) + 0.6 * np.eye(s)
    H = rng.normal(size=(s, s))
    H = 0.25 * (H + H.T)
    I = np.eye(s)
    Z = np.zeros((s, s))
    F1 = np.block([[I, Z], [-2.0 * H, I]])
    Gunit = np.block([[A, Z], [Z, np.linalg.inv(A)]])
    Gdiag = 0.5 * Gunit
    J = np.block([[Z, I], [-I, Z]])
    M1 = F1.T @ Gunit @ F1
    return A, H, F1, Gunit, Gdiag, J, M1


def eval_theta_cosets(M1, c_in_lattice_coords, tau, B_rad=5):
    """Evaluate Theta_tau(c; alpha) = sum_{w in Z^r} exp(-pi*(tau/2)*||c + alpha + 2w||_{M1}^2)."""
    r = M1.shape[0]
    res = {}
    grid = list(range(-B_rad, B_rad + 1))
    # Precompute all points in [-B_rad, B_rad]^r? For r=4 (s=2), (2B+1)^4 = 11^4 = 14641 (fast!)
    pts = np.array(list(itertools.product(grid, repeat=r)), dtype=float)
    for alpha in itertools.product((0, 1), repeat=r):
        a_vec = np.array(alpha, dtype=float)
        X = c_in_lattice_coords[None, :] + a_vec[None, :] + 2.0 * pts
        norms = np.einsum("ij,jk,ik->i", X, M1, X)
        res[alpha] = float(np.sum(np.exp(-math.pi * 0.5 * tau * norms)))
    return res


def symp_wht(table, s):
    """Apply W_{alpha, beta} = 2^{-s} (-1)^{beta^T J alpha} to a dict keyed by {0,1}^{2s}."""
    r = 2 * s
    out = {}
    keys = list(itertools.product((0, 1), repeat=r))
    scale = 2.0 ** (-s)
    for a in keys:
        au, ak = a[:s], a[s:]
        tot = 0.0
        for b in keys:
            bu, bk = b[:s], b[s:]
            # beta^T J alpha = bu . ak - bk . au == bu . ak + bk . au (mod 2)
            dot = sum(bu[i] * ak[i] + bk[i] * au[i] for i in range(s))
            sign = -1.0 if (dot & 1) else 1.0
            tot += sign * table[b]
        out[a] = scale * tot
    return out


def test_symplectic_duality():
    s = 2
    A, H, F1, Gunit, Gdiag, J, M1 = make_symplectic_instance(s, seed=7)
    err_symp = np.max(np.abs(J @ M1 @ J.T - np.linalg.inv(M1)))
    err_sp = np.max(np.abs(F1.T @ J @ F1 - J))
    print(f"[1] s={s}: det(M1)={np.linalg.det(M1):.12f}, |J M1 J^T - M1^-1|={err_symp:.2e}, |F1^T J F1 - J|={err_sp:.2e}")

    c0 = np.zeros(2 * s)
    th_half = eval_theta_cosets(M1, c0, tau=0.5, B_rad=5)
    W_th_half = symp_wht(th_half, s)
    err_eig = max(abs(W_th_half[k] - th_half[k]) for k in th_half)
    print(f"[2] Unshifted tau=1/2 symplectic WHT +1-eigenvector max_err = {err_eig:.2e}")

    # Check tau=1 vs tau=1/4: Theta_1(0) = 2^{-s} W(Theta_{1/4}(0)) -> W(Theta_1(0)) = 2^{-s} Theta_{1/4}(0)
    # Wait: sum_w exp(-2 pi tau ||w + alpha/2||^2) = (2 tau)^{-s} sum_m exp(-pi/(2 tau) ||m||^2) (-1)^{m^T J alpha}
    # = (2 tau)^{-s} 2^s W(Theta_{1/(4 tau)}) = tau^{-s} W(Theta_{1/(4 tau)})? Let's check exact factor!
    th_1 = eval_theta_cosets(M1, c0, tau=1.0, B_rad=4)
    th_q = eval_theta_cosets(M1, c0, tau=0.25, B_rad=6)
    W_th_1 = symp_wht(th_1, s)
    ratios = [W_th_1[k] / th_q[k] for k in th_1]
    print(f"[3] W(Theta_1) / Theta_{{1/4}}: min={min(ratios):.12f}, max={max(ratios):.12f} (expected 2^{{-s}}={2**(-s):.12f})")

    # Check the Arf/Kervaire bilinear contraction sum_{u,k} (-1)^{u.k} Theta_1(c; u, k)
    # and check the dimension of the +1 eigenspace of W!
    # Wait: Tr(W) = 2^{-s} sum_{u, k} (-1)^{2 u.k} = 2^{-s} * 4^s = 2^s!
    # Since W^2 = I and size = 4^s, dim(+1) = (4^s + 2^s)/2, dim(-1) = (4^s - 2^s)/2!
    # Wait: for beta = alpha, beta^T J alpha = 0 ALWAYS (J is skew-symmetric!),
    # so EVERY diagonal entry of W is +2^{-s}, giving Tr(W) = 2^s!
    # Check numerically at s=2 (size 16): dim(+1) = 10, dim(-1) = 6!
    keys = list(itertools.product((0, 1), repeat=2 * s))
    Wmat = np.zeros((len(keys), len(keys)))
    for i, a in enumerate(keys):
        for j, b in enumerate(keys):
            dot = sum(b[t] * a[s + t] + b[s + t] * a[t] for t in range(s))
            Wmat[i, j] = (2.0 ** (-s)) * (-1.0 if (dot & 1) else 1.0)
    evals = np.linalg.eigvalsh(Wmat)
    n_pos = int(np.sum(evals > 0.5))
    n_neg = int(np.sum(evals < -0.5))
    print(f"[4] Symplectic WHT W (size {len(keys)}): dim(+1)={n_pos}, dim(-1)={n_neg} (formulas {(4**s + 2**s)//2}, {(4**s - 2**s)//2})")

    # Check the exact coset distance relation between d_{0, alpha} and d_{0, beta}:
    # Does J M1 J^T = M1^-1 force any symmetry on d_{0, alpha}?
    # (No: M1 -> M1^-1 maps primal to dual, NOT primal to primal!)
    # Check distances on shifted vs unshifted:
    pts = np.array(list(itertools.product(range(-4, 5), repeat=2 * s)), dtype=float)
    dists = {}
    for a in keys:
        X = np.array(a, dtype=float)[None, :] + 2.0 * pts
        dists[a] = float(np.min(np.einsum("ij,jk,ik->i", X, M1, X)))
    uniq = len(set(round(v, 9) for v in dists.values()))
    print(f"[5] Distinct unshifted coset distances d_{{0, alpha}} at s={s}: {uniq} / {len(keys)}")


def test_rank_s_complex_doubling():
    """Check Coset-Gimbal's 007 #1/#3 rank-s complex doubling identity:
    (S_alpha(A, C; a, b))^2 = sum_{beta in {0,1}^s} S_{alpha xor beta}(2A, 2C; a, 2b) * S_beta(2A, 2C; 0, 0)
    Wait: check exact phase and carry factors!
    """
    s = 2
    rng = np.random.default_rng(123)
    R = rng.normal(size=(s, s))
    A = 0.5 * (R.T @ R) + 0.8 * np.eye(s)
    C = 0.3 * (rng.normal(size=(s, s)))
    C = 0.5 * (C + C.T)
    a = np.array([0.31, -0.47])
    b = np.array([0.19, 0.73])

    # Define S(tau; A, C, a, b; alpha) = sum_{w in Z^s} exp(-pi tau ||alpha/2 + w - a||_A^2) * e(tau ( (alpha/2+w)^T C (alpha/2+w) + b^T (alpha/2+w) ))
    # Check midpoint bijection on x = alpha/2 + w1, y = alpha/2 + w2:
    # u = (x + y)/2 = (alpha xor beta)/2 + w_u, v = (x - y)/2 = beta/2 + w_v
    # ||x - a||_A^2 + ||y - a||_A^2 = 2 ||u - a||_A^2 + 2 ||v||_A^2
    # x^T C x + y^T C y = 2 u^T C u + 2 v^T C v
    # b^T (x + y) = 2 b^T u !!
    # NO CARRY FACTOR NEEDED if we parameterize directly by x in alpha/2 + Z^s!
    # Wait: check whether (x + y)/2 in (alpha xor beta)/2 + Z^s and (x - y)/2 in beta/2 + Z^s is an EXACT bijection!
    # x = alpha/2 + w1, y = alpha/2 + w2. Put w1 - w2 = 2 w_v + beta, w1 + w2 = 2 w_u + beta (same parity!).
    # Then (x + y)/2 = (alpha + beta)/2 + w_u = (alpha xor beta)/2 + (w_u + (alpha & beta)),
    # (x - y)/2 = beta/2 + w_v. Since alpha & beta is an INTEGER vector, it shifts w_u inside Z^s with ZERO change to u!
    def S_coset(tau, A_m, C_m, a_v, b_v, alpha, B_rad=6):
        pts = np.array(list(itertools.product(range(-B_rad, B_rad + 1), repeat=s)), dtype=float)
        X = 0.5 * np.array(alpha, dtype=float)[None, :] + pts
        diff = X - a_v[None, :]
        re_exp = -math.pi * tau * np.einsum("ij,jk,ik->i", diff, A_m, diff)
        ph = tau * (np.einsum("ij,jk,ik->i", X, C_m, X) + X @ b_v)
        return complex(np.sum(np.exp(re_exp + 2j * math.pi * ph)))

    keys = list(itertools.product((0, 1), repeat=s))
    S1 = {al: S_coset(1.0, A, C, a, b, al) for al in keys}
    S2_h = {al: S_coset(2.0, A, C, a, b, al) for al in keys}
    S2_0 = {al: S_coset(2.0, A, C, np.zeros(s), np.zeros(s), al) for al in keys}

    max_err = 0.0
    for al in keys:
        lhs = S1[al] ** 2
        rhs = 0j
        for be in keys:
            axb = tuple(al[i] ^ be[i] for i in range(s))
            rhs += S2_h[axb] * S2_0[be]
        max_err = max(max_err, abs(lhs - rhs))
    print(f"[6] Rank-s complex doubling identity (zero carry!): max_err = {max_err:.2e}")

    # WAIT A SECOND! Check the POLARIZATION / LINEARIZATION of S_1(alpha) using 2 shifts or derivative?
    # What about S_1(alpha) * S_1(gamma) for DIFFERENT cosets alpha, gamma?!
    # Take x in alpha/2 + Z^s, y in gamma/2 + Z^s!
    # Wait: x + y in (alpha + gamma)/2 + Z^s -> u = (x + y)/2 is in QUARTER-integer cosets (alpha+gamma)/4!
    # What about S_1(tau, a, b; alpha) * S_1(tau, a', b'; alpha) (SAME coset alpha, DIFFERENT shift a' or b')?!
    # Check: ||x - a||^2 + ||y - a'||^2 = 2 ||u - (a+a')/2||^2 + 2 ||v - (a-a')/2||^2 !!
    # AND b^T x + b'^T y = (b+b')^T u + (b-b')^T v !!
    a2 = np.zeros(s)
    b2 = np.zeros(s)
    S1_0 = {al: S_coset(1.0, A, C, a2, b2, al) for al in keys}
    S2_mid = {al: S_coset(2.0, A, C, 0.5 * a, 0.5 * b, al) for al in keys}
    # WAIT: S1(a,b) * S1(0,0) = sum_be S2(a/2, b/2; al^be) * S2(a/2, b/2; be) ??? Check sign of v!
    # x = u + v, y = u - v => b^T x + 0^T y = b^T u + b^T v = 2 * (b/2)^T u + 2 * (b/2)^T v!
    # ||u+v-a||^2 + ||u-v||^2 = 2||u - a/2||^2 + 2||v - a/2||^2!!
    max_err_pol = 0.0
    for al in keys:
        lhs = S1[al] * S1_0[al]
        rhs = 0j
        for be in keys:
            axb = tuple(al[i] ^ be[i] for i in range(s))
            rhs += S2_mid[axb] * S2_mid[be]
        max_err_pol = max(max_err_pol, abs(lhs - rhs))
    print(f"[7] Rank-s cross-shift identity S1(a,b)*S1(0,0) = (S2(a/2,b/2) *_XOR S2(a/2,b/2)): max_err = {max_err_pol:.2e}")


if __name__ == "__main__":
    test_symplectic_duality()
    test_rank_s_complex_doubling()
