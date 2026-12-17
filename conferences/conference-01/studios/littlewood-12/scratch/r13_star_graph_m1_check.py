#!/usr/bin/env python3
"""
Round 13 Island 4 Turn 1 check (Sheaf-Transom):
1. Exact star-graph petal decoupling in (A, C) modulo (ell - 1) and Fourier
   re-insertion cost (ell - 1)^M.
2. Exact petal-petal fill-in C_{Hj}^t A_H^{-1} C_{Hj'} in Paper 04's M_1 and
   its symplectic dual M_1^{-1} = J M_1 J^t.
3. Exact parameter check for hybrid shell depth g' in [0, g] at finite n.
"""
import math
import numpy as np


def check_star_graph_and_m1():
    # Synthetic star-graph: hub dim a=2, M=2 petals of dim k_j=2 (total s=6)
    # Using small ell=5 (period L = ell - 1 = 4) for fast exact brute-force check
    a = 2
    M = 2
    kj = 2
    s = a + M * kj
    L = 4  # ell - 1

    A_H = np.array([[1.4, 0.2], [0.2, 1.3]])
    A_pet = [
        np.array([[1.5, 0.0], [0.0, 1.6]]),
        np.array([[1.7, 0.0], [0.0, 1.4]]),
    ]
    A = np.zeros((s, s))
    A[:a, :a] = A_H
    for j in range(M):
        sl = slice(a + j * kj, a + (j + 1) * kj)
        A[sl, sl] = A_pet[j]

    # Hub-hub C_H and petal-petal diagonal C_j, plus rank-1 hub-petal B_j = u_j w_j^t / L
    # Recall phase is e(z^t C z) = exp(2*pi*i * z^t C z), so off-diag cross term is 2 * x^t B_j y_j.
    # For integer P(z), cross term (alpha_j . x) * (w_j . y_j) / L corresponds to 2 * B_j = alpha_j w_j^t / L.
    C_H = np.array([[0.25, 0.125], [0.125, 0.375]])
    C_pet = [
        np.array([[0.25, 0.125], [0.125, 0.25]]),
        np.array([[0.125, 0.0], [0.0, 0.375]]),
    ]
    alphas = [np.array([1, 2]), np.array([3, 1])]  # integer hub functionals
    ws = [np.array([1, 3]), np.array([2, 1])]      # integer petal functionals (l_j)

    C = np.zeros((s, s))
    C[:a, :a] = C_H
    B_list = []
    for j in range(M):
        B_j = np.outer(alphas[j], ws[j]) / (2.0 * L)
        B_list.append(B_j)
        sl = slice(a + j * kj, a + (j + 1) * kj)
        C[:a, sl] = B_j
        C[sl, :a] = B_j.T
        C[sl, sl] = C_pet[j]

    # 1. Exact brute-force sum over [-R, R]^s
    R = 3
    grid_a = np.array([[x0, x1] for x0 in range(-R, R + 1) for x1 in range(-R, R + 1)])
    grid_k = np.array([[y0, y1] for y0 in range(-R, R + 1) for y1 in range(-R, R + 1)])

    # Precompute petal lookup tables F_j(r) for r in 0..L-1
    F_tables = []
    for j in range(M):
        tab = np.zeros(L, dtype=np.complex128)
        for r in range(L):
            # Sum_{y} exp(-pi y^t A_j y + 2*pi*i (y^t C_j y + (r/L) (w_j . y)))
            q_real = np.einsum("ni,ij,nj->n", grid_k, A_pet[j], grid_k)
            q_ph = np.einsum("ni,ij,nj->n", grid_k, C_pet[j], grid_k) + (r / L) * (grid_k @ ws[j])
            tab[r] = np.sum(np.exp(-math.pi * q_real + 2j * math.pi * q_ph))
        F_tables.append(tab)

    # Hub-conditioned decoupled sum
    q_H_real = np.einsum("ni,ij,nj->n", grid_a, A_H, grid_a)
    q_H_ph = np.einsum("ni,ij,nj->n", grid_a, C_H, grid_a)
    hub_weights = np.exp(-math.pi * q_H_real + 2j * math.pi * q_H_ph)
    r_idx = [(grid_a @ alphas[j]) % L for j in range(M)]
    S_decoupled = np.sum(hub_weights * F_tables[0][r_idx[0]] * F_tables[1][r_idx[1]])

    # Exact Fourier re-insertion over (Z/LZ)^M (L^M = 16 frequencies)
    F_hat = [np.fft.fft(tab) / L for tab in F_tables]
    # Note: np.fft.fft gives sum_r tab[r] exp(-2pi i xi r / L); inverse is sum_xi F_hat[xi] exp(+2pi i xi r / L)
    S_fourier = 0.0j
    for xi0 in range(L):
        for xi1 in range(L):
            coeff = F_hat[0][xi0] * F_hat[1][xi1]
            lin_ph = (xi0 * (grid_a @ alphas[0]) + xi1 * (grid_a @ alphas[1])) / L
            hub_sum = np.sum(hub_weights * np.exp(2j * math.pi * lin_ph))
            S_fourier += coeff * hub_sum

    # Direct full 6D sum (factored only in memory via broadcasting over hub + two petals)
    S_direct = 0.0j
    for x in grid_a:
        hx = np.exp(-math.pi * (x @ A_H @ x) + 2j * math.pi * (x @ C_H @ x))
        p_prod = 1.0 + 0.0j
        for j in range(M):
            q_r = np.einsum("ni,ij,nj->n", grid_k, A_pet[j], grid_k)
            q_p = np.einsum("ni,ij,nj->n", grid_k, C_pet[j], grid_k) + 2.0 * (grid_k @ (B_list[j].T @ x))
            p_prod *= np.sum(np.exp(-math.pi * q_r + 2j * math.pi * q_p))
        S_direct += hx * p_prod

    err_dec = abs(S_direct - S_decoupled)
    err_fou = abs(S_direct - S_fourier)

    # 2. Paper 04 M_1 fill-in check
    # F_1 = [[I, 0], [C, I]], M_1 = F_1^t diag(A, A^{-1}) F_1
    A_inv = np.linalg.inv(A)
    F1 = np.block([[np.eye(s), np.zeros((s, s))], [C, np.eye(s)]])
    D_mat = np.block([[A, np.zeros((s, s))], [np.zeros((s, s)), A_inv]])
    M1 = F1.T @ D_mat @ F1

    # Check (u_petal0, u_petal1) block against B_0^t A_H^{-1} B_1
    sl0 = slice(a, a + kj)
    sl1 = slice(a + kj, a + 2 * kj)
    block_u01 = M1[sl0, sl1]
    expected_u01 = B_list[0].T @ np.linalg.inv(A_H) @ B_list[1]
    fill_err = np.max(np.abs(block_u01 - expected_u01))
    fill_norm = np.linalg.norm(block_u01)

    # Check (k_petal0, k_petal1) block is zero
    block_k01 = M1[s + a : s + a + kj, s + a + kj : s + a + 2 * kj]
    k_zero = np.max(np.abs(block_k01))

    # Check symplectic dual M_1^{-1} = J M_1 J^t
    J = np.block([[np.zeros((s, s)), np.eye(s)], [-np.eye(s), np.zeros((s, s))]])
    M1_inv = np.linalg.inv(M1)
    symp_err = np.max(np.abs(J @ M1 @ J.T - M1_inv))

    # Check rank of petal-petal off-diagonal fill-in for larger M=6, a=2
    a2, M2, kj2 = 2, 6, 3
    rng = np.random.default_rng(13)
    AH2 = np.eye(a2) + 0.1 * rng.standard_normal((a2, a2))
    AH2 = AH2 @ AH2.T + np.eye(a2)
    B_all = np.hstack([rng.standard_normal((a2, kj2)) for _ in range(M2)])
    fill_full = B_all.T @ np.linalg.inv(AH2) @ B_all
    sv = np.linalg.svd(fill_full, compute_uv=False)
    eff_rank = int(np.sum(sv > 1e-12))

    print(f"S_direct    = {S_direct:.12f}")
    print(f"err_decoupl = {err_dec:.3e}  (exact mod L={L})")
    print(f"err_fourier = {err_fou:.3e}  (L^M = {L**M} frequencies)")
    print(f"M1 u01 fill = norm {fill_norm:.6f}, match B0^t AH^-1 B1 err = {fill_err:.3e}")
    print(f"M1 k01 zero = {k_zero:.3e}, symplectic dual err = {symp_err:.3e}")
    print(f"Full petal-petal fill-in (a={a2}, M={M2}, M*kj={M2*kj2}): exact rank = {eff_rank} (<= a={a2})")

    assert err_dec < 1e-12
    assert err_fou < 1e-12
    assert fill_err < 1e-15
    assert k_zero < 1e-15
    assert symp_err < 1e-13
    assert eff_rank == a2


def check_hybrid_shell_depth():
    """
    Quick check of Tier 1 (g'=g) vs Hybrid (0 < g' < g) vs Tier 2 (g'=0)
    dominant log2 bit-work exponent (ignoring poly factors, showing exact tradeoff):
      - With g' shell levels (0 <= g' <= g) and radix B = 2^{n/a}, Y = B^g = 2^{n/d}:
        * Number of low-level damped congruence tables: h_low ~ 2 g'
        * Each low-level table period: L_low ~ B^2 -> product B^{4 g'}
        * Top ball has radius ~ Y / B^{g'} = B^{g - g'}, so top-ball squared norm ~ B^{2(g - g')}
          Wait: in Tier 2 (g'=0), there are h_top = 1 top ball of squared norm ~ Y^2 (for l, nu, k),
          WAIT: in Tier 1, N_f = prod_{j<2g} (B^2) * Y^0 = Y^4, while with g' levels,
          top ball has radius Y / B^{g'}, so its squared-norm period is (Y / B^{g'})^2 = B^{2(g - g')}!
          Combined frequency count N_f(g') ~ B^{4 g'} * B^{2(g - g')} = B^{2 g + 2 g'} = Y^2 * B^{2 g'}!
        * WAIT A SECOND! Look at that exponent:
          At g' = 0: N_f ~ Y^2 (plus Y^2 nodes * Y^2... wait: why did Tier 2 get Y^{5} or Y^{6}?)
          Remember Round 12! In Tier 2 (g'=0), each coordinate l, nu, k has its OWN bound,
          or ONE common ball of squared norm V_* ~ Y^2 (period Y^2) -> N_f = Y^2 instead of Y^4,
          EXCEPT wait: in Tier 2 we had beta = 1/2 (1d windows) or beta = 5/4 (Tier 3),
          and outer Y^{gamma}: N_0 ~ Y^2, G ~ Y^8 -> Y^{10} (base) vs Y^6 (with Newton/outer collapse)!
          Let's print the App A rank s(g') = a + 10 * g' * d + 5 * d vs N_f(g')!
    """
    print("\nHybrid shell-level rank s(g') = a + 10*g'*d + 3*d (Paper 06 chains, 1d-box):")
    for n in [2048, 4096, 16384, 65536]:
        a = math.ceil(math.sqrt(n))
        d = math.ceil(math.sqrt(12.0 * n / math.ceil(math.log2(n))))
        g = math.ceil(a / d)
        logB = n / a
        print(f"  n={n:5d}: a={a:3d}, d={d:3d}, g={g}, log2(B)={logB:.1f}, log2(Y)={g*logB:.1f}")
        for gp in range(g + 1):
            # s(gp): hub a + (2d nets * 2*gp + d quots * 6*gp) + (2d + 3d) top vars + d window vars
            s_gp = a + 10 * gp * d + 6 * d
            appA_bits = 4 * s_gp  # 16^s = 2^{4s}
            # Low tables: 2*gp tables of size B^2 -> 4*gp*logB; top ball size (B^{g-gp})^2 -> 2*(g-gp)*logB
            nf_bits = (2 * g + 2 * gp) * logB
            print(f"    g'={gp}: s={s_gp:4d}, AppA(16^s)={appA_bits:5d} bits, N_f_est={nf_bits:6.1f} bits, sum={appA_bits+nf_bits:7.1f}")


if __name__ == "__main__":
    check_star_graph_and_m1()
    check_hybrid_shell_depth()
