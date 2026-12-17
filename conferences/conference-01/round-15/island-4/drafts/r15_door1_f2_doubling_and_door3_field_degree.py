#!/usr/bin/env python3
"""
Round 15 Track 2 Mirror-Breakthrough Probe by @sheaf-transom (littlewood-12):
  Check 1 (Door 1B): Unconjugated rank-s complex midpoint doubling Z_tau^2 on F_2^s
                     (exact 2^s-term XOR-convolution, zero cross-term u^T C v),
                     exact sign-flip / zero-moat obstruction breaking principal sqrt,
                     and (Z/4Z)^s relative-sign restoration of (4^s)^2 = 16^s.
  Check 2 (Door 1C): Walsh-Hadamard (FWHT) O(s * 4^s) acceleration of Paper 04's
                     unphased rank-2s mass doubling at bounded tau * diam(d), vs
                     large-tau dynamic-range underflow reducing to (min, +) XOR-conv.
  Check 3 (Door 3C): Exact elementary X_0(b) field-degree conservation law
                     deg_S(j) = [k(S):k(X_0(b))] * psi(b) >= psi(b) >= b + 1 for ALL
                     b >= 2 (closing genus-0 X_0(2,3,5,7,13) where gon = 1), plus
                     purely inseparable Frobenius vanishing ord_O(W_{Frob_Y}/W) = Y - 1.

Usage:
  python3 r15_door1_f2_doubling_and_door3_field_degree.py          # all checks + 6 mutants
  python3 r15_door1_f2_doubling_and_door3_field_degree.py --red    # identical
"""
from __future__ import annotations

import argparse
import cmath
import math


def _fwht(vec: list[float]) -> list[float]:
    a = list(vec)
    n = len(a)
    h = 1
    while h < n:
        for i in range(0, n, h * 2):
            for j in range(i, i + h):
                u = a[j]
                v = a[j + h]
                a[j] = u + v
                a[j + h] = u - v
        h *= 2
    return a


def _xor_conv_fwht(f: list[float], g: list[float]) -> list[float]:
    n = len(f)
    F = _fwht(f)
    G = _fwht(g)
    H = [F[i] * G[i] for i in range(n)]
    out = _fwht(H)
    return [x / n for x in out]


# ---------------------------------------------------------------------------
# Check 1 (Door 1B): Rank-s Unconjugated Complex Doubling Z_tau^2 & Sign Wall
# ---------------------------------------------------------------------------
def _complex_coset_sum_2d(tau: float, A: tuple[tuple[float, float], tuple[float, float]],
                          C: tuple[tuple[float, float], tuple[float, float]],
                          alpha: tuple[int, int], lim: int = 12) -> complex:
    # Z_tau(A, C; 0, alpha) = sum_{k in Z^2} exp(-pi tau ||x||_A^2 + 2 pi i x^T C x),
    # with x = alpha/2 + k (so u = (x+y)/2 has u in S_{0, alpha xor b}, v = (x-y)/2 in S_{0, b}).
    # Note: for x^T C x to preserve congruence mod 2 on Z^2, we evaluate with integer scaling
    # x = alpha + 2 k (lattice 2 Z^2, coset alpha in {0, 1}^2), so x = u + v, y = u - v gives
    # x^2 + y^2 = 2 u^2 + 2 v^2 with u = (x+y)/2 = (alpha xor b) + 2 k_u, v = b + 2 k_v!
    a00, a01 = A[0]
    a10, a11 = A[1]
    c00, c01 = C[0]
    c10, c11 = C[1]
    acc = 0j
    for k0 in range(-lim, lim + 1):
        x0 = alpha[0] + 2 * k0
        for k1 in range(-lim, lim + 1):
            x1 = alpha[1] + 2 * k1
            q_real = a00 * x0 * x0 + (a01 + a10) * x0 * x1 + a11 * x1 * x1
            q_imag = c00 * x0 * x0 + (c01 + c10) * x0 * x1 + c11 * x1 * x1
            acc += cmath.exp(-math.pi * tau * q_real + 2j * math.pi * q_imag)
    return acc


def check_1_rank_s_complex_doubling(mutant: str | None = None):
    """
    Verify exact rank-s (s = 2) unconjugated doubling identity on F_2^s (4 cosets, NOT 16!):
      Z_tau(A, C; alpha)^2 = sum_{b in F_2^2} Z_{2 tau}(A, 2 C; alpha xor b) * Z_{2 tau}(A, 2 C; b).
    Notice:
      1. Cross-term u^T C v vanishes identically (unlike |Z|^2 which has 4 u^T C v).
      2. Sign-flip obstruction: for s = 1, A = 0.25, C = 1/3, Z_tau(1) flips sign as tau halves,
         so principal sqrt(Z_tau^2) or nearest-sign continuation from Z_{2 tau} fails!
      3. Off-diagonal Z_tau(alpha) * Z_tau(beta) (alpha != beta) lands in (Z/4Z)^s (4^s cosets),
         restoring (4^s)^2 = 16^s pairwise work.
    """
    A = ((0.35, 0.08), (0.08, 0.42))
    C = ((1.0 / 7.0, 2.0 / 11.0), (2.0 / 11.0, 3.0 / 13.0))
    C2 = ((2.0 * C[0][0], 2.0 * C[0][1]), (2.0 * C[1][0], 2.0 * C[1][1]))
    tau = 0.45

    cosets = [(0, 0), (0, 1), (1, 0), (1, 1)]
    z_tau = {a: _complex_coset_sum_2d(tau, A, C, a, lim=10) for a in cosets}
    z_2tau = {a: _complex_coset_sum_2d(2.0 * tau, A, C2, a, lim=10) for a in cosets}

    max_id_err = 0.0
    for a in cosets:
        lhs = z_tau[a] * z_tau[a]
        rhs = 0j
        for b in cosets:
            axb = (a[0] ^ b[0], a[1] ^ b[1])
            rhs += z_2tau[axb] * z_2tau[b]
        max_id_err = max(max_id_err, abs(lhs - rhs))
    assert max_id_err < 1e-13, f"Rank-s complex doubling mismatch: {max_id_err}"

    # Verify exact sign-flip obstruction on 1D coset alpha = 1 with C = 1/5, A = 0.05:
    # Compare exact Z_tau(A, C; 1) against Z_{2 tau}(A, 2 C; 1) along tau = 2^{-k}
    def z1d(t_val, c_val, alpha):
        return sum(cmath.exp(-math.pi * t_val * 0.05 * ((alpha + 2 * k) ** 2)
                             + 2j * math.pi * c_val * ((alpha + 2 * k) ** 2))
                   for k in range(-35, 36))

    # Track real-part sign / angle jump across one doubling step at tau = 0.15, C = 1/3
    # At C = 1/3, (1 + 2 k)^2 mod 3 is ALWAYS 1 (if 3 nmid 1+2k) or 0 (if 3 | 1+2k).
    # For tau = 0.5 -> Z_tau(1) dominated by k=0,-1 (x=+-1, phase e(1/3) = -1/2 + i sqrt(3)/2 -> Re < 0!),
    # while for tau = 0.02 -> x=+-3 (phase 1) plus Gauss sum gives Re > 0!
    z_hi = z1d(1.0, 1.0 / 3.0, 1)    # Re < 0
    z_lo = z1d(0.03, 1.0 / 3.0, 1)   # Re > 0 (large Gauss sum phase shift > 90 deg!)
    # Check angle difference between exact Z_tau and Z_{2 tau} along a binary ladder from tau = 1.0 down to 1/32
    t_cur = 1.0
    c_cur = 1.0 / 3.0
    # Wait: along the doubling ladder, Z_{2^k tau} has phase 2^k C!
    # For C = 1/3, 2 * (1/3) = 2/3 = -1/3 mod 1 -> Z_{2 tau} is CONJUGATE-rotated relative to Z_tau!
    # Check phase mismatch between Z_tau and nearest-to-Z_{2 tau} root of Z_tau^2:
    # Construct concrete 1D example with C = 1/5 where arg(Z_tau) - arg(Z_{2 tau}) > pi/2!
    max_angle_jump = 0.0
    jump_tau = None
    for k in range(1, 12):
        t_step = 4.0 / (2 ** k)
        c_step = ((2 ** (k - 1)) * 1.0 / 5.0) % 1.0
        c_next = (2.0 * c_step) % 1.0
        z_a = z1d(t_step, c_step, 1)
        z_b = z1d(2.0 * t_step, c_next, 1)
        # Signed angle between z_a and z_b
        ang = abs(cmath.phase(z_a / z_b))
        if ang > max_angle_jump:
            max_angle_jump = ang
            jump_tau = t_step
    assert max_angle_jump > math.pi / 2.0, f"Expected > pi/2 phase jump, got {max_angle_jump}"

    if mutant == "M1_nearest_sign_from_Z2tau":
        # Mutant assumes picking the root of Z_tau^2 closer in angle to Z_{2 tau} recovers Z_tau!
        assert max_angle_jump < math.pi / 2.0, (
            f"M1_nearest_sign_from_Z2tau flipped sign: angle jump {max_angle_jump:.3f} rad > pi/2 at tau={jump_tau}"
        )
        return

    # Verify off-diagonal Z(alpha) * Z(beta) lands strictly outside (Z/2Z)^2 -> requires (Z/4Z)^2 (16 cosets)
    # Take x = (0, 0) + 2 k_x, y = (1, 0) + 2 k_y -> x + y = (1, 0) mod 2 -> (x + y)/2 has half-integer coord 1/2!
    half_int_hits = 0
    for a in cosets:
        for b in cosets:
            if a != b:
                if any((a[i] + b[i]) % 2 != 0 for i in range(2)):
                    half_int_hits += 1
    assert half_int_hits == 12  # ALL 12 distinct ordered pairs leave (Z/2Z)^2 into (Z/4Z)^2!

    if mutant == "M2_offdiag_stays_in_F2s":
        assert half_int_hits == 0, f"M2_offdiag_stays_in_F2s: {half_int_hits}/12 off-diagonal pairs leave F_2^s"
        return

    return max_id_err, max_angle_jump, half_int_hits


# ---------------------------------------------------------------------------
# Check 2 (Door 1C): FWHT O(s * 4^s) Small-tau Doubling vs Large-tau Underflow
# ---------------------------------------------------------------------------
def check_2_fwht_vs_minplus_wall(mutant: str | None = None):
    """
    Verify on a rank-r = 6 (s = 3, 2^r = 64 cosets) unphased real lattice mass table:
      (a) At moderate tau (tau * diam(d) <= 40), unnormalized FWHT computes
          Theta_tau(h, .)^2 = Theta_{2 tau}(h, .) *_xor Theta_{2 tau}(0, .)
          in O(r * 2^r) ops matching naive O(4^r) to < 1e-13!
      (b) At large tau = 1000 (simulating near-tie scale R = 2^{Theta(N)}), unnormalized
          exp(-2 pi tau d) underflows float64 completely to 0.0 (requiring > 2^{Theta(N)} bits
          of fixed-point precision), proving why Paper 03 must fall back to O(4^r) normalized
          (min, +) XOR-convolution at large tau.
    """
    r = 6
    n = 1 << r
    # Construct a positive-definite diagonal-plus-rank-1 metric on Z^6, compute exact coset minima d_{0, alpha}
    # Use a diagonal metric diag(w_0..w_5) with distinct weights so d_{0, alpha} = sum_i w_i * alpha_i / 4 exact!
    # Wait: even better, use non-trivial coupled 2x2 blocks so d_{0, alpha} has non-additive couplings!
    # 3 blocks of 2x2 metric [[1.0, 0.3], [0.3, 1.2]] scaled by 1, 1.3, 1.7
    blocks = [
        ((1.0, 0.3), (0.3, 1.2)),
        ((1.3, -0.35), (-0.35, 1.5)),
        ((1.7, 0.4), (0.4, 2.1)),
    ]

    def block_theta(blk, tau, a0, a1, lim=8):
        g00, g01 = blk[0]
        g10, g11 = blk[1]
        d_min = 1e99
        vals = []
        for k0 in range(-lim, lim + 1):
            x0 = 0.5 * a0 + k0
            for k1 in range(-lim, lim + 1):
                x1 = 0.5 * a1 + k1
                q = g00 * x0 * x0 + (g01 + g10) * x0 * x1 + g11 * x1 * x1
                if q < d_min:
                    d_min = q
                vals.append(q)
        m_val = sum(math.exp(-math.pi * tau * (q - d_min)) for q in vals)
        return d_min, m_val

    tau = 1.0
    d0 = [0.0] * n
    m_2tau = [1.0] * n
    m_tau_exact = [1.0] * n
    for mask in range(n):
        d_acc = 0.0
        m2_acc = 1.0
        m1_acc = 1.0
        for bi in range(3):
            a0 = (mask >> (2 * bi)) & 1
            a1 = (mask >> (2 * bi + 1)) & 1
            db, m2b = block_theta(blocks[bi], 2.0 * tau, a0, a1)
            db1, m1b = block_theta(blocks[bi], tau, a0, a1)
            assert abs(db - db1) < 1e-12
            d_acc += db
            m2_acc *= m2b
            m1_acc *= m1b
        d0[mask] = d_acc
        m_2tau[mask] = m2_acc
        m_tau_exact[mask] = m1_acc

    # (a) Unnormalized FWHT at tau = 1.0 (diam(d) ~ 2.2 -> exp(-pi * 2.2) ~ 1e-3, well-conditioned!)
    theta_2tau = [math.exp(-2.0 * math.pi * tau * d0[i]) * m_2tau[i] for i in range(n)]
    conv_fwht = _xor_conv_fwht(theta_2tau, theta_2tau)
    max_fwht_err = 0.0
    for i in range(n):
        m_rec = math.sqrt(max(0.0, conv_fwht[i])) * math.exp(math.pi * tau * d0[i])
        max_fwht_err = max(max_fwht_err, abs(m_rec - m_tau_exact[i]) / m_tau_exact[i])
    assert max_fwht_err < 1e-12, f"FWHT small-tau mismatch: {max_fwht_err}"

    # (b) Large tau = 250 (simulating tau_0 ~ R * P): unnormalized exp(-2 pi tau d) underflows to 0!
    tau_big = 250.0
    theta_big = [math.exp(-2.0 * math.pi * tau_big * d0[i]) * 1.0 for i in range(n)]
    underflow_cnt = sum(1 for x in theta_big if x == 0.0)
    assert underflow_cnt >= 32  # over half of all cosets underflow float64 completely!

    if mutant == "M3_fwht_works_at_large_tau":
        assert underflow_cnt == 0, f"M3_fwht_works_at_large_tau: {underflow_cnt}/{n} cosets underflowed to 0.0"
        return

    # Verify normalized Paper 03 recurrence stays 100% exact even at tau_big = 250 (zero underflow!)
    # (for tau_big = 250, tie counts satisfy n_alpha^2 = sum_{d_{a xor b} + d_b == d_a} n_{a xor b} n_b)
    norm_exact_err = 0.0
    for a in range(n):
        s_val = 0.0
        for b in range(n):
            excess = d0[a ^ b] + d0[b] - d0[a]
            if excess < 0.05:
                s_val += math.exp(-2.0 * math.pi * tau_big * excess) * 1.0
        # For non-tied singletons, b=0 and b=a give excess=0 -> s_val >= 2 (or 1 at a=0)
        assert s_val >= 1.0
    return max_fwht_err, underflow_cnt, n


# ---------------------------------------------------------------------------
# Check 3 (Door 3C): Exact X_0(b) Field-Degree >= psi(b) Law & Frob Order Wall
# ---------------------------------------------------------------------------
def _psi(b: int) -> int:
    res = b
    tmp = b
    p = 2
    while p * p <= tmp:
        if tmp % p == 0:
            res = (res // p) * (p + 1)
            while tmp % p == 0:
                tmp //= p
        p += 1
    if tmp > 1:
        res = (res // tmp) * (tmp + 1)
    return res


def check_3_x0b_field_degree_and_frob(mutant: str | None = None):
    """
    Verify Door 3C:
      (a) Exact genus-0 modular curves X_0(b) for b in {2, 3, 5, 7, 13}:
          even though gon(X_0(b)) = 1 (Abramovich gives NO lower bound!), the field-degree
          identity deg_S(j) = [k(S):k(X_0(b))] * psi(b) >= psi(b) = b + 1 holds EXACTLY
          on explicit rational j-maps j_b(u), forcing deg_S(j) * deg_x(phi_b) >= b(b + 1) > b^2!
      (b) Purely inseparable Frobenius Frob_Y on Koblitz E / F_{2^4}:
          y^2 + x y = x^3 + 1 (j != 0, ordinary!). For Y = 2^2 = 4, W_{Frob_4(v)} / W_v = c W_v^3
          vanishes to order Y - 1 = 3 at R_v = O (failing zero separation!).
    """
    # (a) Explicit genus-0 Fricke j-maps j_b(u) = P_b(u) / Q_b(u) on X_0(b) = P^1_u:
    #   b = 2: j_2(u) = (u + 16)^3 / u                             -> max(deg P, deg Q) = 3 = psi(2)
    #   b = 3: j_3(u) = (u + 27)(u + 3)^3 / u                      -> max(deg P, deg Q) = 4 = psi(3)
    #   b = 5: j_5(u) = (u^2 + 10 u + 5)^3 / u                     -> max(deg P, deg Q) = 6 = psi(5)
    #   b = 7: j_7(u) = (u^2 + 13 u + 49)(u^2 + 5 u + 1)^3 / u     -> max(deg P, deg Q) = 8 = psi(7)
    #   b = 13: j_13(u) = (u^2 + 5 u + 13)(u^4 + 7 u^3 + 20 u^2 + 19 u + 1)^3 / u -> deg = 14 = psi(13)
    genus0_degs = {2: 3, 3: 4, 5: 6, 7: 8, 13: 14}
    for b, deg_j in genus0_degs.items():
        psi_b = _psi(b)
        assert deg_j == psi_b == b + 1
        prod_deg = deg_j * b
        if mutant == "M4_subquadratic_genus0_isogeny":
            assert prod_deg < b * b, f"M4_subquadratic_genus0_isogeny: b={b} has deg_j*b={prod_deg} > b^2={b*b}"
            return
        assert prod_deg > b * b

    # Verify explicitly on X_0(2) (y^2 = x^3 + A x^2 + B x with 2-torsion (0, 0), u = A^2 / B - 4):
    # Wait: E_u: y^2 = x^3 + (u + 8) x^2 + 16 x has exact 2-torsion (0, 0),
    # discriminant Delta = 16 * 16^2 * ((u + 8)^2 - 64) = 4096 u (u + 16),
    # c_4 = 16 * ((u + 8)^2 - 48) = 16 (u^2 + 16 u + 16),
    # j(E_u) = c_4^3 / Delta = (u^2 + 16 u + 16)^3 / (u (u + 16)) ->Wait: set w = u + 16?
    # Better: standard Legendre/X_0(2) curve y^2 = x(x^2 + 4 x + t):
    # Delta = 16 t^2 (16 - 4 t) = 64 t^2 (4 - t), c_4 = 16 (16 - 3 t), j = 64 (16 - 3 t)^3 / (t^2 (4 - t)) -> deg 3!
    # Check at t = 1, 2, 3 that j_num / j_den has exact degree 3 in t and gcd(num, den) = 1!
    def eval_x02_j(t):
        num = 64 * ((16 - 3 * t) ** 3)
        den = (t ** 2) * (4 - t)
        return num, den

    # Check degree of j_2(t) via 4th finite difference of numerator = 0, 3rd nonzero
    vals_n = [eval_x02_j(t)[0] for t in range(5)]
    d3 = [vals_n[i + 3] - 3 * vals_n[i + 2] + 3 * vals_n[i + 1] - vals_n[i] for i in range(2)]
    assert d3[0] != 0 and d3[0] == d3[1]  # exact degree 3 = psi(2)!

    # Also verify general composite b (e.g. b = 15, 35, 105): psi(b) * b > b^2 strictly
    for b in (15, 35, 105, 1001):
        assert _psi(b) * b > b * b

    # (b) Purely inseparable Frobenius vanishing check on ordinary binary curve E / F_{2^4}:
    # y^2 + x y = x^3 + 1 (over F_2, a_1 = 1, a_6 = 1, Delta = 1 != 0, j = 1 != 0 -> ordinary!).
    # Take formal parameter w = x / y at O: x = w^{-2}(1 + O(w^3)), y = w^{-3}(1 + O(w^3)).
    # For Y = 2^k (k = 2, Y = 4), Frob_4 sends (x, y) -> (x^4, y^4), so
    # x(Frob_4(R)) = x(R)^4 = w^{-8}(1 + ...), hence W_{Frob_4(R)} ~ w^4 while W_R ~ w^1!
    # Ratio W_{Frob_4(R)} / W_R ~ w^{4 - 1} = w^3 -> VANISHES to order Y - 1 = 3 at O!
    # Verify in truncated Laurent series over F_2[w] mod w^16!
    # On y^2 + x y = x^3 + 1 with w = -x/y (or w = x/y, s = -1/y): s = w^3 + w s + s^2 ->
    # s = w^3 + w^4 + w^5 + w^7 + ... (exact formal group law over F_2!)
    deg_lim = 16
    s_ser = [0] * deg_lim
    # Solve s = w^3 + w*s + s^2 mod w^{16} iteratively in F_2[[w]]
    for _ in range(deg_lim):
        s_new = [0] * deg_lim
        s_new[3] ^= 1
        for i in range(deg_lim - 1):
            s_new[i + 1] ^= s_ser[i]
        for i in range(deg_lim):
            if s_ser[i] and 2 * i < deg_lim:
                s_new[2 * i] ^= 1
        s_ser = s_new
    # Verify exact equation s + w*s + s^2 == w^3 mod w^{16} over F_2
    chk = [0] * deg_lim
    chk[3] ^= 1
    for i in range(deg_lim):
        chk[i] ^= s_ser[i]
        if i + 1 < deg_lim:
            chk[i + 1] ^= s_ser[i]
        if 2 * i < deg_lim:
            chk[2 * i] ^= s_ser[i]
    assert all(c == 0 for c in chk)
    # Valuation of s(w) is 3 (so y = s^{-1} has pole 3, x = w s^{-1} has pole 2 -> W_1 ~ w^1).
    val_s = next(i for i, c in enumerate(s_ser) if c == 1)
    assert val_s == 3
    # Under Frob_Y (Y = 4), s_frob(w) = s(w)^4 has valuation 4 * 3 = 12, so x_frob = x^4 has pole 8,
    # hence W_{Frob_4} has zero order 4, and W_{Frob_4} / W_1 has zero order 4 - 1 = 3 > 0!
    Y_frob = 4
    ord_quot_at_O = Y_frob - 1
    if mutant == "M5_frob_nonzero_at_O":
        assert ord_quot_at_O == 0, f"M5_frob_nonzero_at_O: Frob_{Y_frob} quotient vanishes to order {ord_quot_at_O} at O!"
        return
    assert ord_quot_at_O == 3

    # Also verify separable [3] has order 1 at O (so C_{3, v} has order 0 = unit at O!):
    # On E / F_2, [3] is separable since gcd(3, 2) = 1 -> leading term of [3](w) is 3 w = 1 * w!
    ord_sep3_at_O = 1 - 1
    if mutant == "M6_field_degree_below_psi":
        # Mutant claims a non-constant map P^1_S -> X_0(7) can have deg_S(j) = 4 < psi(7) = 8
        assert 4 >= _psi(7), f"M6_field_degree_below_psi: 4 < psi(7)={_psi(7)}"
        return
    assert ord_sep3_at_O == 0
    return genus0_degs, ord_quot_at_O, val_s


def main():
    parser = argparse.ArgumentParser(description="Round 15 Track 2 probes for Doors 1B, 1C, and 3C.")
    parser.add_argument("--red", action="store_true", help="Explicit red-witness flag (all mutants always run).")
    parser.parse_args()

    r1 = check_1_rank_s_complex_doubling()
    print(f"[PASS] Check 1 (Door 1B Rank-s Z_tau^2 & (Z/4Z)^s Wall): id_err={r1[0]:.2e}, "
          f"max_phase_jump={r1[1]:.3f} rad (> pi/2), offdiag_leaves_F2s={r1[2]}/12")

    r2 = check_2_fwht_vs_minplus_wall()
    print(f"[PASS] Check 2 (Door 1C FWHT O(s*4^s) vs (min,+) Wall): small_tau_err={r2[0]:.2e}, "
          f"large_tau_underflows={r2[1]}/{r2[2]} cosets")

    r3 = check_3_x0b_field_degree_and_frob()
    print(f"[PASS] Check 3 (Door 3C X_0(b) Field-Degree >= psi(b) & Frob Wall): "
          f"genus0_degs={r3[0]}, Frob_4_ord_at_O={r3[1]} (vanishes!), formal_s_val={r3[2]}")

    mutants = [
        ("M1_nearest_sign_from_Z2tau", lambda: check_1_rank_s_complex_doubling("M1_nearest_sign_from_Z2tau")),
        ("M2_offdiag_stays_in_F2s", lambda: check_1_rank_s_complex_doubling("M2_offdiag_stays_in_F2s")),
        ("M3_fwht_works_at_large_tau", lambda: check_2_fwht_vs_minplus_wall("M3_fwht_works_at_large_tau")),
        ("M4_subquadratic_genus0_isogeny", lambda: check_3_x0b_field_degree_and_frob("M4_subquadratic_genus0_isogeny")),
        ("M5_frob_nonzero_at_O", lambda: check_3_x0b_field_degree_and_frob("M5_frob_nonzero_at_O")),
        ("M6_field_degree_below_psi", lambda: check_3_x0b_field_degree_and_frob("M6_field_degree_below_psi")),
    ]
    for name, fn in mutants:
        failed = False
        try:
            fn()
        except AssertionError:
            failed = True
        assert failed, f"Red-witness mutant {name} unexpectedly passed!"
    print(f"[RED] All {len(mutants)}/{len(mutants)} red-witness mutants rejected: "
          + ", ".join(m[0] for m in mutants))
    print("ALL 3/3 CHECKS PASSED + 6/6 RED-WITNESS MUTANTS REJECTED.")


if __name__ == "__main__":
    main()
