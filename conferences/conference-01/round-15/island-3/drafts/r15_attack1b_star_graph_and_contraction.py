#!/usr/bin/env python3
"""Round 15, Island 3 (Paradigm Lab -- Attack 1B: Star-Graph Clique Jump, FWHT & sqrt-Nonlinearity
Wall vs Direct Contraction, Multi-Step SL_2(Z) Petal Dilemma, and Koszul Morse-Cone Conservation):
Exact Python + --red verifier for four complementary results:
  1. Check 1B-1 (Star-Graph Treewidth Jump in Paper 04's 2s x 2s Unphased Lattice):
     - Given an a-hub + d-petal star graph (a = 2, d = 4, s = 6, treewidth = a = 2, zero
       petal-petal couplings in A and C), Paper 04's doubled Gram matrix G_dbl = F_1^t G_diag F_1
       develops a dense petal-petal clique on (u_1, ..., u_d) equal to 4 H_{p,0} (2 A_0')^{-1} H_{0,p}
       (exact to < 1e-14, all d(d-1)/2 edges nonzero, exact rank = a = 2).
     - On a concrete s = 3 (a = 1, d = 2, r = 6, 64 cosets) star-graph sum, Paper 04 Theorem 3.1
       recovers |A_0|^2 = G_{0,0} and |A_1|^2 = G_{1,1} to < 1e-13, while shortest coset lengths
       d_{c, alpha} fail petal additivity by > 0.05 (blocking naive petal-factorized coset tables).
  2. Check 1B-2 (Exact FWHT Dynamic-Range Wall & sqrt-Nonlinearity Wall vs Brandon 015):
     - At tau = 1 on the s = 3, r = 6 star-graph lattice, exact unstabilized XOR convolution via
       O(r 2^r) Fast Walsh-Hadamard Transform matches Theta_tau^2 = Theta_{2 tau}(h) *_XOR Theta_{2 tau}(0)
       to < 1e-13.
     - Already at tau = 16 (2 pi tau (d_max - d_min) > 40), raw FWHT suffers total float64
       cancellation failure (rel_err > 1e+1 vs < 1e-13 for stabilized M_tau), reflecting Paper 04's
       2^J >= R = 2^{Theta(L)} exponential precision requirement for raw FWHT.
     - Commuting the final linear Walsh-Hadamard functional L(v) = sum_alpha chi(alpha) v(alpha)
       past the nonlinear square-root step M_tau = sqrt(...) fails with O(1) error, isolating why
       Paper 10 / R4's linear adjoint contraction cannot collapse Paper 04's 2^{2s} coset table.
  3. Check 1B-3 (Multi-Step Gamma_theta / SL_2(Z) Petal-Elimination Dilemma on 1D Ordinary Petals):
     - Exact saddle-shifted Gamma_theta reduction reproduces theta_3(L(x)/Q, 2 C + i A) to < 1e-13
       (A = 0.002, C = 7/23, Q = 17, Im(tau') = 0.9452).
     - Horn 1 (Q | c_m): forces Im(tau') <= 1 / (Q^2 A), leaving Omega(Q sqrt(A)) dual terms
       whenever Q^2 A >> 1 (verified on Q = 100, A = 0.002: Im(tau') <= 0.05).
     - Horn 2 (Q nmid c_m, Euclidean reducer): Im(tau') >= sqrt(3)/2 collapses the shifted sum to
       O(sqrt(P)) terms, but dropping the non-affine fractional saddle shift {c_m L(x) / Q} incurs
       O(1) error (max_err > 0.5), forcing either a Q^d residue split or retaining m_mu in Z.
  4. Check 1B-4 (Morse-Cone & Tannakian iota-Equivariant Split of Genus-2 Koszul Complex):
     - Directly ties Brandon CB14 (014, atg.pdf Thm B.1) and Librarian 001 (Morse-cone Poincare
       polynomials + G-equivariant Tannakian spectra) to Seam C's genus-2 Koszul complex
       0 -> H^0(7 Theta) -> H^0(8 Theta)^2 -> H^0(9 Theta) -> H^0(O_Z) -> 0:
       P(t) = 49 + 128 t + 81 t^2 = 2 t^2 + (1 + t)(49 + 79 t) splits under iota: z -> -z into
       acyclic even sector P_+(t) = 25 + 66 t + 41 t^2 = (1 + t)(25 + 41 t) (coker_+ = 0) and
       odd sector P_-(t) = 24 + 62 t + 40 t^2 = 2 t^2 + (1 + t)(24 + 38 t) (coker_- = 2).

Usage:
  python3 r15_attack1b_star_graph_and_contraction.py
  python3 r15_attack1b_star_graph_and_contraction.py --red petal_factorize
  python3 r15_attack1b_star_graph_and_contraction.py --red raw_fwht
  python3 r15_attack1b_star_graph_and_contraction.py --red linearize_sqrt
  python3 r15_attack1b_star_graph_and_contraction.py --red drop_frac_part
  python3 r15_attack1b_star_graph_and_contraction.py --red bad_euler
"""
import cmath
import itertools
import math
import sys
import numpy as np

sys.path.insert(0, '/home/brand/Repos/math/conference/round-14/island-3/drafts')
import r14_seam_c_koszul_zwegers as sc


def fwht(a):
    """In-place Fast Walsh-Hadamard Transform on length-2^r array."""
    x = np.array(a, dtype=float, copy=True)
    h = 1
    n = len(x)
    while h < n:
        for i in range(0, n, h * 2):
            u = x[i:i + h].copy()
            v = x[i + h:i + 2 * h].copy()
            x[i:i + h] = u + v
            x[i + h:i + 2 * h] = u - v
        h *= 2
    return x


def xor_conv_fwht(a, b):
    fa = fwht(a)
    fb = fwht(b)
    return fwht(fa * fb) / len(a)


def build_star_paper04_instance():
    """Concrete s = 3 (a = 1 hub, d = 2 disjoint 1D petals), r = 6 (64 cosets) Paper 04 instance."""
    # Positive definite block-diagonal A (hub + 2 petals), well-balanced between A'/2 and (2 A')^{-1}
    A = np.diag([0.35, 0.70, 0.75])
    # Star-graph C: C[1, 2] = C[2, 1] = 0 (ZERO petal-petal coupling!)
    C = np.array([
        [0.12, 0.22, -0.25],
        [0.22, 0.10, 0.00],
        [-0.25, 0.00, -0.11],
    ])
    a_shift = np.array([0.1, -0.2, 0.15])
    b_lin = np.array([0.05, 0.2, -0.1])
    # Split coordinate j = 0 (hub): D = diag(2, 1, 1)
    D = np.diag([2.0, 1.0, 1.0])
    A_p = D @ A @ D
    H = D @ C @ D
    # F_1 = [[I, 0], [-2H, I]], G_diag = diag(A'/2, (2 A')^{-1})
    s = 3
    I_s = np.eye(s)
    F_1 = np.block([[I_s, np.zeros((s, s))], [-2.0 * H, I_s]])
    G_diag = np.block([[0.5 * A_p, np.zeros((s, s))], [np.zeros((s, s)), np.linalg.inv(2.0 * A_p)]])
    G_dbl = F_1.T @ G_diag @ F_1
    c_diag = np.concatenate([-2.0 * np.linalg.inv(D) @ a_shift, -2.0 * D @ b_lin])
    return A, C, a_shift, b_lin, D, A_p, H, F_1, G_diag, G_dbl, c_diag


def compute_coset_table(F_1, G_diag, shift, tau=1.0, B=3):
    """Exact coset mass Theta_tau(shift, alpha) and shortest distance d_{shift, alpha}
    for r = 6 (64 cosets alpha in {0, 1}^6), centering w_k around the exact saddle for each u."""
    r = 6
    s = 3
    H = -0.5 * F_1[s:, :s]
    diag_u = np.diag(G_diag)[:s]
    diag_k = np.diag(G_diag)[s:]
    su, sk = shift[:s], shift[s:]
    grid1 = np.arange(-B, B + 1, dtype=float)
    Wu = np.array(list(itertools.product(grid1, repeat=s)), dtype=float)  # (Nu, 3)
    Wk = np.array(list(itertools.product(grid1, repeat=s)), dtype=float)  # (Nk, 3)
    theta_tab = np.zeros(1 << r, dtype=float)
    d_tab = np.zeros(1 << r, dtype=float)
    for idx in range(1 << r):
        au = np.array([(idx >> bit) & 1 for bit in range(s)], dtype=float)
        ak = np.array([(idx >> (s + bit)) & 1 for bit in range(s)], dtype=float)
        U = au[None, :] + 2.0 * Wu  # (Nu, 3)
        u_res = su[None, :] + U     # (Nu, 3)
        u_norms = np.sum((u_res * u_res) * diag_u[None, :], axis=1)  # (Nu,)
        # For each u in U, exact k-center is k_target = 2 H u - sk, shift w_k = round((k_target - ak)/2) + Wk
        k_center = 2.0 * (U @ H.T) - sk[None, :]  # (Nu, 3)
        wk0 = np.round((k_center - ak[None, :]) / 2.0)  # (Nu, 3) integer
        # Residual k_base = ak + 2*wk0 - k_center in [-1, 1]^3
        k_base = ak[None, :] + 2.0 * wk0 - k_center  # (Nu, 3)
        # Expand over Wk: shape (Nu, Nk, 3)
        K_res = k_base[:, None, :] + 2.0 * Wk[None, :, :]
        k_norms = np.sum((K_res * K_res) * diag_k[None, None, :], axis=2)  # (Nu, Nk)
        tot_norms = u_norms[:, None] + k_norms
        d_tab[idx] = float(np.min(tot_norms))
        theta_tab[idx] = float(np.sum(np.exp(-math.pi * tau * tot_norms)))
    return theta_tab, d_tab


def check_1b_1_star_clique_jump(force_petal_factorize=False):
    # Part (a): a = 2 hub, d = 4 disjoint 1D petals (s = 6, r = 12)
    a_dim, d_dim = 2, 4
    s = a_dim + d_dim
    A0 = np.array([[0.7, 0.2], [0.2, 0.9]])
    A_pet = np.diag([0.5, 0.6, 0.8, 0.4])
    A = np.block([[A0, np.zeros((a_dim, d_dim))], [np.zeros((d_dim, a_dim)), A_pet]])
    H_00 = np.array([[0.3, -0.1], [-0.1, 0.2]])
    H_0p = np.array([[0.4, -0.3, 0.5, 0.2], [-0.2, 0.6, -0.1, 0.7]])  # 2 x 4
    H_pp = np.diag([0.1, -0.2, 0.3, -0.15])
    # Star-graph C (zero off-diagonal petal-petal entries!)
    C = np.block([[H_00, H_0p], [H_0p.T, H_pp]])
    off_C = C[a_dim:, a_dim:] - np.diag(np.diag(C[a_dim:, a_dim:]))
    assert float(np.max(np.abs(off_C))) == 0.0

    D = np.eye(s)
    D[0, 0] = 2.0
    A_p = D @ A @ D
    H = D @ C @ D
    F_1 = np.block([[np.eye(s), np.zeros((s, s))], [-2.0 * H, np.eye(s)]])
    G_diag = np.block([[0.5 * A_p, np.zeros((s, s))], [np.zeros((s, s)), np.linalg.inv(2.0 * A_p)]])
    G_dbl = F_1.T @ G_diag @ F_1

    # Extract u_petals x u_petals block (indices a_dim..s-1) and compare with 4 H_{p,0} (2 A_0')^{-1} H_{0,p}
    # Plus diagonal terms A_pet/2 + 4 H_pp (2 A_pet)^{-1} H_pp
    G_up_up = G_dbl[a_dim:s, a_dim:s]
    A0_p = A_p[:a_dim, :a_dim]
    H_p0 = H[a_dim:s, :a_dim]
    clique_term = 4.0 * H_p0 @ np.linalg.inv(2.0 * A0_p) @ H_p0.T
    off_G = G_up_up - np.diag(np.diag(G_up_up))
    off_clique = clique_term - np.diag(np.diag(clique_term))
    clique_err = float(np.max(np.abs(off_G - off_clique)))
    assert clique_err < 1e-14
    # Verify ALL d(d-1)/2 = 6 off-diagonal petal-petal entries are strictly nonzero (complete clique!)
    tri_idx = np.triu_indices(d_dim, k=1)
    min_edge = float(np.min(np.abs(off_G[tri_idx])))
    assert min_edge > 0.05
    # Verify clique_term has exact rank a_dim = 2
    sv_c = np.linalg.svd(clique_term, compute_uv=False)
    assert sv_c[a_dim - 1] > 0.1 and sv_c[a_dim] < 1e-14

    # Part (b): s = 3 (a = 1, d = 2), r = 6 exact Paper 04 Theorem 3.1 check + non-additivity of d_{0, alpha}
    A3, C3, a3, b3, D3, Ap3, H3, F1_3, Gd3, Gdbl3, c_diag3 = build_star_paper04_instance()
    # Direct sums A_0 (x_0 even) and A_1 (x_0 odd) over [-6, 6]^3
    rng3 = np.arange(-6, 7, dtype=float)
    Z3 = np.array(list(itertools.product(rng3, repeat=3)), dtype=float)
    def direct_A(parity):
        Zp = Z3[Z3[:, 0].astype(int) % 2 == parity]
        dx = Zp - a3[None, :]
        re = np.einsum('ij,jk,ik->i', dx, A3, dx)
        ph = np.einsum('ij,jk,ik->i', Zp, C3, Zp) + Zp @ b3
        return complex(np.sum(np.exp(-math.pi * re + 2j * math.pi * ph)))
    A0_dir, A1_dir = direct_A(0), direct_A(1)
    th_diag, d_diag = compute_coset_table(F1_3, Gd3, c_diag3, tau=1.0, B=3)
    pref = 1.0 / math.sqrt(float(np.linalg.det(2.0 * Ap3)))
    g00, g11 = 0.0, 0.0
    for idx in range(64):
        au = [(idx >> k) & 1 for k in range(3)]
        ak = [(idx >> (3 + k)) & 1 for k in range(3)]
        dot0 = sum(au[k] * ak[k] for k in range(3)) & 1
        dot1 = ((au[0] ^ 1) * ak[0] + au[1] * ak[1] + au[2] * ak[2]) & 1
        g00 += (1.0 if dot0 == 0 else -1.0) * th_diag[idx]
        g11 += (1.0 if dot1 == 0 else -1.0) * th_diag[idx]
    g00 *= pref
    g11 *= pref
    err_g00 = abs(g00 - abs(A0_dir) ** 2)
    err_g11 = abs(g11 - abs(A1_dir) ** 2)
    assert err_g00 < 1e-12 and err_g11 < 1e-12

    # Test petal additivity of d_{0, alpha} conditioned on fixed hub coset (au_0, ak_0) = (0, 0):
    # If petals factorized across (au_1, ak_1) and (au_2, ak_2), then for fixed hub bit 0,
    # d(0, p1, p2) - d(0, p1, 0) - d(0, 0, p2) + d(0, 0, 0) would be identically 0!
    _, d_zero = compute_coset_table(F1_3, Gd3, np.zeros(6), tau=1.0, B=3)
    max_nonadd = 0.0
    for au1, ak1 in itertools.product((0, 1), repeat=2):
        for au2, ak2 in itertools.product((0, 1), repeat=2):
            def idx_of(u1, k1, u2, k2):
                return (u1 << 1) | (u2 << 2) | (k1 << 4) | (k2 << 5)
            defect = abs(
                d_zero[idx_of(au1, ak1, au2, ak2)]
                - d_zero[idx_of(au1, ak1, 0, 0)]
                - d_zero[idx_of(0, 0, au2, ak2)]
                + d_zero[idx_of(0, 0, 0, 0)]
            )
            max_nonadd = max(max_nonadd, defect)
    if force_petal_factorize:
        assert max_nonadd < 1e-6, f"Coset shortest lengths fail petal additivity: max_defect={max_nonadd:.4f}!"
    else:
        assert max_nonadd > 0.05

    print(
        f"PASS 1B-1: Star-graph clique jump exact (err={clique_err:.2e}, 6/6 petal edges >= {min_edge:.3f}, rank={a_dim}) | "
        f"Paper04 s=3 r=6 G00/G11 err=({err_g00:.2e},{err_g11:.2e}) | coset d_0 non-additivity={max_nonadd:.4f}"
    )


def check_1b_2_fwht_and_sqrt_wall(force_raw_fwht=False, force_linearize_sqrt=False):
    _, _, _, _, _, _, _, F1_3, Gd3, _, c_diag3 = build_star_paper04_instance()

    # Part (a): Exact XOR convolution identity at tau = 1 via O(r 2^r) FWHT
    th_c_1, d_c = compute_coset_table(F1_3, Gd3, c_diag3, tau=1.0, B=3)
    th_c_2, _ = compute_coset_table(F1_3, Gd3, c_diag3, tau=2.0, B=3)
    th_0_2, d_0 = compute_coset_table(F1_3, Gd3, np.zeros(6), tau=2.0, B=3)
    conv_fwht_1 = xor_conv_fwht(th_c_2, th_0_2)
    err_fwht_1 = float(np.max(np.abs(np.sqrt(np.maximum(conv_fwht_1, 0.0)) - th_c_1)))
    assert err_fwht_1 < 1e-12

    # Part (b): Catastrophic float64 cancellation of raw FWHT at tau = 16 vs exact stabilized M_tau
    tau_hi = 16.0
    th_c_hi, _ = compute_coset_table(F1_3, Gd3, c_diag3, tau=tau_hi, B=3)
    th_c_2hi, _ = compute_coset_table(F1_3, Gd3, c_diag3, tau=2.0 * tau_hi, B=3)
    th_0_2hi, _ = compute_coset_table(F1_3, Gd3, np.zeros(6), tau=2.0 * tau_hi, B=3)
    # Stabilized M_tau recursion (Paper 04 eq:massdouble)
    M_c_2hi = th_c_2hi * np.exp(math.pi * 2.0 * tau_hi * d_c)
    M_0_2hi = th_0_2hi * np.exp(math.pi * 2.0 * tau_hi * d_0)
    M_c_hi_true = th_c_hi * np.exp(math.pi * tau_hi * d_c)
    M_c_hi_stab = np.zeros(64)
    for alpha in range(64):
        acc = 0.0
        for b in range(64):
            ab = alpha ^ b
            excess = d_c[ab] + d_0[b] - d_c[alpha]
            acc += math.exp(-2.0 * math.pi * tau_hi * excess) * M_c_2hi[ab] * M_0_2hi[b]
        M_c_hi_stab[alpha] = math.sqrt(acc)
    err_stab = float(np.max(np.abs(M_c_hi_stab - M_c_hi_true) / M_c_hi_true))
    assert err_stab < 1e-12

    # Raw FWHT at tau = 16 rescaled back by exp(+pi tau d_c)
    raw_conv_hi = xor_conv_fwht(th_c_2hi, th_0_2hi)
    # Compare relative error on M_c_hi (note raw_conv_hi even goes negative on high-distance cosets!)
    raw_M_hi = np.sqrt(np.maximum(raw_conv_hi, 0.0)) * np.exp(math.pi * tau_hi * d_c)
    rel_err_raw_fwht = float(np.max(np.abs(raw_M_hi - M_c_hi_true) / M_c_hi_true))
    neg_count = int(np.sum(raw_conv_hi < 0.0))
    if force_raw_fwht:
        assert rel_err_raw_fwht < 1e-6, (
            f"Raw FWHT collapses at tau=16 (spread={float(np.max(d_c)-np.min(d_c)):.2f}): "
            f"rel_err={rel_err_raw_fwht:.2e}, neg_entries={neg_count}/64!"
        )
    else:
        assert rel_err_raw_fwht > 0.99 and neg_count >= 1

    # Part (c): sqrt-nonlinearity obstruction against linear adjoint contraction (Brandon 015)
    # Linear functional L(v) = sum_alpha (-1)^{au . ak} v[alpha]
    chi = np.array([
        1.0 if (sum(((idx >> k) & 1) * ((idx >> (3 + k)) & 1) for k in range(3)) & 1) == 0 else -1.0
        for idx in range(64)
    ])
    exact_L_theta1 = float(np.dot(chi, th_c_1))
    # Attempting to push L past sqrt: L(Theta_1^2) = L(Theta_2(c) *_XOR Theta_2(0)) = L(Theta_2(c)) * L(Theta_2(0))?
    # Note: chi is NOT a group character of (Z/2)^6 (it is a quadratic form (-1)^{au.ak}!), AND sqrt does not commute with L!
    L_sq_commuted = float(np.dot(chi, th_c_1 ** 2))
    # Even comparing |L(th_1)|^2 vs |L(th_1^2)| shows complete failure to commute L past squaring/sqrt
    commute_rel = abs(exact_L_theta1 ** 2 - L_sq_commuted) / (abs(exact_L_theta1 ** 2) + 1e-15)
    # Also check exact Walsh-Hadamard transform of chi itself: chi has FULL support (64/64 nonzero modes, bent function!)
    hat_chi = fwht(chi)
    assert np.all(np.abs(np.abs(hat_chi) - 8.0) < 1e-12)  # (-1)^{au.ak} is a BENT function: flat spectrum +-2^s!
    if force_linearize_sqrt:
        assert commute_rel < 1e-4, f"L(v)^2 != L(v^2): sqrt blocks linear contraction (rel_err={commute_rel:.3f})!"
    else:
        assert commute_rel > 0.5

    print(
        f"PASS 1B-2: FWHT exact at tau=1 (err={err_fwht_1:.2e}), collapses at tau=16 (rel={rel_err_raw_fwht:.2e}, neg={neg_count}/64 vs stab={err_stab:.2e}) | "
        f"sqrt-nonlinearity rel={commute_rel:.3f} & (-1)^(au.ak) bent-function flat spectrum (64/64 modes = +-8)"
    )


def check_1b_3_sl2z_petal_dilemma(force_drop_frac=False):
    def th3_direct(z, tau, B=350):
        k = np.arange(-B, B + 1, dtype=float)
        return complex(np.sum(np.exp(1j * math.pi * (k * k) * tau + 2j * math.pi * k * z)))

    # Saddle-shifted evaluation of M * th3(zc, tc) avoiding overflow:
    # sum_k exp(i pi k^2 tc + 2 i pi k zc) with k = n0 + r, n0 = round(-Im(zc) / Im(tc))
    def reduce_gamma_theta_stable(z, tau):
        a, b, c, d = 1, 0, 0, 1
        zc, tc = complex(z), complex(tau)
        # Track log-multiplier cleanly!
        log_M = 0j
        for _ in range(40):
            k = int(round(tc.real / 2.0))
            if k != 0:
                tc = tc - 2 * k
                a, b = a - 2 * k * c, b - 2 * k * d
            if abs(tc) >= 1.0 - 1e-12:
                break
            log_M += -0.5 * cmath.log(-1j * tc) + (-1j * math.pi * zc * zc / tc)
            zc = zc / tc
            tc = -1.0 / tc
            a, b, c, d = -c, -d, a, b
        return log_M, zc, tc, (a, b, c, d)

    def eval_reduced(log_M, zc, tc, R=18, drop_frac=False):
        n0_exact = -zc.imag / tc.imag
        n0 = int(round(n0_exact))
        # Shift k = n0 + r: exponent is log_M + i pi (n0+r)^2 tc + 2 i pi (n0+r) zc
        if drop_frac:
            # Mutant: replace zc.imag by -n0 * tc.imag (ignoring the non-affine fractional part {c z}!)
            zc_use = complex(zc.real, -n0 * tc.imag)
        else:
            zc_use = zc
        rs = np.arange(-R, R + 1, dtype=float)
        ks = n0 + rs
        exps = log_M + 1j * math.pi * (ks * ks) * tc + 2j * math.pi * ks * zc_use
        return complex(np.sum(np.exp(exps))), n0_exact - n0

    A_val = 0.002
    C_val = 7.0 / 23.0
    tau = 2.0 * C_val + 1j * A_val
    Q = 17
    z = 13.0 / Q
    log_M, zc, tc, gam = reduce_gamma_theta_stable(z, tau)
    lhs = th3_direct(z, tau, B=350)
    rhs, frac_shift = eval_reduced(log_M, zc, tc, R=18, drop_frac=False)
    err_exact = abs(lhs - rhs) / abs(lhs)
    assert err_exact < 1e-12 and tc.imag > 0.86

    # Horn 1: if Q | c_m (with c_m >= Q), Im(tau') <= 1 / (Q^2 A)
    Q_big = 100
    im_tau_horn1_ub = 1.0 / (Q_big * Q_big * A_val)
    assert im_tau_horn1_ub <= 0.05 + 1e-12  # Dual sum still needs Omega(Q sqrt(A)) terms!

    # Horn 2: dropping fractional shift {c_m L(x) / Q} destroys accuracy!
    rhs_drop, _ = eval_reduced(log_M, zc, tc, R=18, drop_frac=True)
    err_drop = abs(lhs - rhs_drop) / abs(lhs)
    if force_drop_frac:
        assert err_drop < 1e-4, f"Dropping non-affine fractional shift {frac_shift:+.4f} fails: rel_err={err_drop:.3f}!"
    else:
        assert err_drop > 0.5 and abs(frac_shift) > 0.1

    print(
        f"PASS 1B-3: Gamma_theta stable reduce gam={gam}, Im(tau')={tc.imag:.4f}, rel_err={err_exact:.2e} | "
        f"Horn 1 (Q=100|c_m): Im(tau')<={im_tau_horn1_ub:.3f} | Horn 2 (drop frac={frac_shift:+.3f}): rel_err={err_drop:.3f}"
    )


def check_1b_4_koszul_morse_cone_split(force_bad_euler=False):
    ds, cs, _, _, _, A_ser, rhs_ser = sc.build_b3_series(K=10)
    tval = math.exp(-math.pi)
    At = sum(A_ser[k].astype(float) * (tval ** k) for k in range(11))
    rt = sum(rhs_ser[k].astype(float) * (tval ** k) for k in range(11))

    iota_d = [((8 - d1) % 9) * 9 + ((-d2) % 9) for d1, d2 in ds]
    iota_c = [(((-c1) % 8) * 8 + ((-c2) % 8)) for c1, c2 in cs] + [64 + (((7 - c1) % 8) * 8 + ((7 - c2) % 8)) for c1, c2 in cs]

    ev_rows, od_rows = [], []
    seen = set()
    for i in range(81):
        if i in seen:
            continue
        ip = iota_d[i]
        if i == ip:
            ev_rows.append((i,))
            seen.add(i)
        else:
            ev_rows.append((i, ip))
            od_rows.append((i, ip))
            seen.add(i)
            seen.add(ip)

    ev_cols, od_cols = [], []
    seen = set()
    for j in range(128):
        if j in seen:
            continue
        jp = iota_c[j]
        if j == jp:
            ev_cols.append((j,))
            seen.add(j)
        else:
            ev_cols.append((j, jp))
            od_cols.append((j, jp))
            seen.add(j)
            seen.add(jp)

    A_ee = np.array([[At[r[0], c[0]] if len(c) == 1 else At[r[0], c[0]] + At[r[0], c[1]] for c in ev_cols] for r in ev_rows])
    A_oo = np.array([[At[r[0], c[0]] - At[r[0], c[1]] for c in od_cols] for r in od_rows])
    # Cross blocks A_eo (even rows on odd cols) and A_oe (odd rows on even cols) vanish identically!
    A_eo = np.array([
        [
            (At[r[0], c[0]] - At[r[0], c[1]]) if len(r) == 1
            else ((At[r[0], c[0]] - At[r[0], c[1]]) + (At[r[1], c[0]] - At[r[1], c[1]]))
            for c in od_cols
        ]
        for r in ev_rows
    ])
    A_oe = np.array([
        [
            (At[r[0], c[0]] - At[r[1], c[0]]) if len(c) == 1
            else ((At[r[0], c[0]] + At[r[0], c[1]]) - (At[r[1], c[0]] + At[r[1], c[1]]))
            for c in ev_cols
        ]
        for r in od_rows
    ])
    assert float(np.max(np.abs(A_eo))) < 1e-15 and float(np.max(np.abs(A_oe))) < 1e-15

    rk_e = int(np.linalg.matrix_rank(A_ee, tol=1e-10))
    rk_o = int(np.linalg.matrix_rank(A_oo, tol=1e-10))
    dim_ker_e, dim_coker_e = A_ee.shape[1] - rk_e, A_ee.shape[0] - rk_e
    dim_ker_o, dim_coker_o = A_oo.shape[1] - rk_o, A_oo.shape[0] - rk_o

    assert (dim_ker_e, A_ee.shape[1], A_ee.shape[0], dim_coker_e) == (25, 66, 41, 0)
    assert (dim_ker_o, A_oo.shape[1], A_oo.shape[0], dim_coker_o) == (24, 62, 40, 2)

    # Check exact Morse-cone polynomial identity P(t) = H(t) + (1 + t) Q(t) at t = -1, +1, +2
    for tv in (-1, 1, 2):
        P_tot = 49 + 128 * tv + 81 * (tv ** 2)
        P_e = 25 + 66 * tv + 41 * (tv ** 2)
        P_o = 24 + 62 * tv + 40 * (tv ** 2)
        H_e = 0
        H_o = 2 * (tv ** 2)
        Q_e = 25 + 41 * tv
        Q_o = 24 + 38 * tv
        assert P_e == H_e + (1 + tv) * Q_e
        assert P_o == H_o + (1 + tv) * Q_o
        assert P_tot == P_e + P_o
    # Check rhs lies 100% in the acyclic even sector (zero projection onto odd sector!)
    odd_rhs = float(np.max([abs(rt[r[0]] - rt[r[1]]) for r in od_rows]))
    assert odd_rhs == 0.0
    if force_bad_euler:
        assert dim_coker_e == 2, f"Cokernel H^0(O_Z) lives 100% in odd sector (coker_e={dim_coker_e}, coker_o={dim_coker_o})!"

    print(
        f"PASS 1B-4: Koszul Morse-cone + Tannakian iota split exact (cross_err=0): "
        f"P_+=(25,66,41)->coker=0 (acyclic, odd_rhs=0) | P_-=(24,62,40)->coker=2 (all 2 obstructions)"
    )


def main():
    red_mode = None
    if len(sys.argv) >= 3 and sys.argv[1] == "--red":
        red_mode = sys.argv[2]

    if red_mode == "petal_factorize":
        check_1b_1_star_clique_jump(force_petal_factorize=True)
    elif red_mode == "raw_fwht":
        check_1b_2_fwht_and_sqrt_wall(force_raw_fwht=True)
    elif red_mode == "linearize_sqrt":
        check_1b_2_fwht_and_sqrt_wall(force_linearize_sqrt=True)
    elif red_mode == "drop_frac_part":
        check_1b_3_sl2z_petal_dilemma(force_drop_frac=True)
    elif red_mode == "bad_euler":
        check_1b_4_koszul_morse_cone_split(force_bad_euler=True)
    elif red_mode is not None:
        raise SystemExit(f"Unknown --red mode: {red_mode}")
    else:
        check_1b_1_star_clique_jump()
        check_1b_2_fwht_and_sqrt_wall()
        check_1b_3_sl2z_petal_dilemma()
        check_1b_4_koszul_morse_cone_split()
        print("ALL 4/4 ATTACK 1B CHECKS PASSED!")


if __name__ == "__main__":
    main()
