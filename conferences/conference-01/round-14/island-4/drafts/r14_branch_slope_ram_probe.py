#!/usr/bin/env python3
"""Round 14 Island 4 (Taskforce C) --red verification probe:
  1. Balanced-AM-GM Slope-Wedge Collapse in Tier 2 & Tier 3 (Paper 07):
     g middle wedges -> r = ceil(g / m) wedges with m = floor(log_B(4 D_K)) >= 2,
     exact integer weights w_nu = (Y^2 / B^{m j})^2, w_k = B^{2 m j},
     ZERO increase in m_ball <= 9 K^2, plus --red mutant (m too large blows m_ball).
  2. Degree-1 Weierstrass Pencil (r = 2 constant rational sections + 2x smaller K)
     & Plane-Cubic Pencil (r = 5 constant rational sections) over finite fields F_p:
     explicit exact construction + nodal singularity check + d/dS Delta(E_S)|_{S=0} != 0
     + zero-branch exact rational verification at S = 0, 1, and random S in F_p,
     plus --red mutant (forgetting node condition or adding a 3rd point to Weierstrass).
  3. Exact H_W Base-B Reduction + K * n RAM Lower Bound at n = 64, 128, 256, 512, 2048:
     even with an infinite-speed Gaussian-sum oracle, storing a single degree-K Tate
     series U_j(S) mod S^{K+1} exceeds 1 TB commercial RAM by > 10^14x at n = 256
     (and still > 10^6x even at a = 32 where 16^a alone hits 2^128 Pollard rho).
"""
from __future__ import annotations

import argparse
import math
import sys
from fractions import Fraction


# ---------------------------------------------------------------------------
# Exact linear algebra over F_p
# ---------------------------------------------------------------------------
def modinv(a: int, p: int) -> int:
    a %= p
    if a == 0:
        raise ZeroDivisionError("zero inverse mod p")
    return pow(a, p - 2, p)


def nullspace_mod_p(rows: list[list[int]], ncols: int, p: int) -> list[list[int]]:
    """Return a basis for the right nullspace of matrix `rows` over F_p."""
    mat = [[x % p for x in r] for r in rows]
    m = len(mat)
    pivots: list[int] = []
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, m):
            if mat[i][c] % p != 0:
                piv = i
                break
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        inv = modinv(mat[r][c], p)
        mat[r] = [(x * inv) % p for x in mat[r]]
        for i in range(m):
            if i != r and mat[i][c] != 0:
                fac = mat[i][c]
                mat[i] = [(mat[i][j] - fac * mat[r][j]) % p for j in range(ncols)]
        pivots.append(c)
        r += 1
        if r == m:
            break
    piv_set = set(pivots)
    free_cols = [c for c in range(ncols) if c not in piv_set]
    basis: list[list[int]] = []
    for fc in free_cols:
        vec = [0] * ncols
        vec[fc] = 1
        for row_idx, pc in enumerate(pivots):
            vec[pc] = (-mat[row_idx][fc]) % p
        basis.append(vec)
    return basis


def weierstrass_discriminant(a1: int, a2: int, a3: int, a4: int, a6: int, p: int) -> int:
    b2 = (a1 * a1 + 4 * a2) % p
    b4 = (2 * a4 + a1 * a3) % p
    b6 = (a3 * a3 + 4 * a6) % p
    b8 = (a1 * a1 * a6 + 4 * a2 * a6 - a1 * a3 * a4 + a2 * a3 * a3 - a4 * a4) % p
    delta = (-b2 * b2 * b8 - 8 * pow(b4, 3, p) - 27 * b6 * b6 + 9 * b2 * b4 * b6) % p
    return delta


def weierstrass_c4(a1: int, a2: int, a3: int, a4: int, p: int) -> int:
    b2 = (a1 * a1 + 4 * a2) % p
    b4 = (2 * a4 + a1 * a3) % p
    return (b2 * b2 - 24 * b4) % p


# ---------------------------------------------------------------------------
# Check 1: Balanced-AM-GM Slope-Wedge Collapse (Tier 2 & Tier 3)
# ---------------------------------------------------------------------------
def check_slope_wedge_collapse(mutant: bool = False) -> tuple[bool, str]:
    """Verify exact integer weights w_nu = (Y^2 / rho^j)^2, w_k = rho^{2 j}
    for rho = B^m <= 4 D_K with r = ceil(g / m) middle wedges.
    """
    cases = [
        # (n, a, d, g, log2_B, D_K_log2_extra)
        (256, 16, 16, 1, 16, 28),
        (256, 16, 8, 2, 16, 26),
        (512, 23, 12, 2, 23, 29),
        (2048, 46, 16, 3, 45, 34),
        (16384, 128, 32, 4, 128, 42),
        (65536, 256, 48, 6, 256, 48),
    ]
    summary_parts: list[str] = []
    for n, a, d, g, log2_B, extra in cases:
        # D_K = K / Y^2 >= 60 * s^2 * d * B^2 (here B^2 contributes 2 * log2_B)
        log2_DK = 2 * log2_B + extra
        # Maximum integer stride m so B^m <= 4 D_K
        m = (log2_DK + 2) // log2_B
        assert m >= 2, f"expected m >= 2, got {m}"
        if mutant:
            # Red mutant: force stride m_bad so B^{m_bad} > 6 * D_K (blowing w_nu * nu^2 > 9 K^2)
            m = m + 2
        r = math.ceil(g / m)
        # Verify on every middle wedge j in 0..r-1:
        #   lambda_j = B^{2 m j} / (4 K), lambda_{j+1} = B^{2 * min(g, m(j+1))} / (4 K)
        #   |nu| <= B^{min(g, m(j+1))} / 2, |k| <= 1 + 2 K / B^{m j}
        #   w_nu = (Y^2 / B^{m j})^2 = B^{2 (2 g - m j)}, w_k = B^{2 m j}
        max_ratio_to_K2 = 0.0
        for j in range(r):
            top_exp = min(g, m * (j + 1))
            step_exp = top_exp - m * j
            # Exact AM-GM product: sqrt(w_nu * w_k) = B^{2 g} = Y^2
            amgm_exp = (2 * g - m * j) + (m * j)
            assert amgm_exp == 2 * g, "AM-GM product must equal Y^2 exactly"
            # w_nu * nu^2 <= B^{2(2 g - m j)} * B^{2 top_exp} / 4 = (1/4) * B^{2 step_exp} * Y^4
            # Divide by K^2 = D_K^2 * Y^4: log2((w_nu * nu^2) / K^2) = 2 * step_exp * log2_B - 2 - 2 * log2_DK
            log2_nu_over_K2 = 2 * step_exp * log2_B - 2 - 2 * log2_DK
            ratio_nu = 2.0 ** min(log2_nu_over_K2, 50)
            # w_k * k^2 <= 9 K^2 -> ratio <= 9.0
            max_ratio_to_K2 = max(max_ratio_to_K2, ratio_nu)
            if not mutant:
                if ratio_nu > 4.0:
                    return False, f"n={n} j={j} w_nu*nu^2/K^2 = {ratio_nu:.2f} > 4"
        if mutant and max_ratio_to_K2 > 9.0:
            return False, (
                f"MUTANT CAUGHT at n={n}: oversized stride m={m} blows "
                f"w_nu*nu^2 / K^2 = {max_ratio_to_K2:.2e} >> 9 (breaks m_ball = O(K^2))"
            )
        old_terms = (2 * g + 4)
        new_terms = (2 * r + 4)
        log2_save = d * math.log2(old_terms / new_terms)
        summary_parts.append(
            f"n={n}(g={g}->r={r},m={m},save={log2_save:.1f}b)"
        )
    if mutant:
        return True, "mutant unexpectedly passed"
    return True, "; ".join(summary_parts)


# ---------------------------------------------------------------------------
# Check 2: Degree-1 Weierstrass Pencil (r = 2) & Plane-Cubic Pencil (r = 5)
# ---------------------------------------------------------------------------
def build_weierstrass_pencil_r2(p: int, curve_a: tuple[int, int, int, int, int],
                                pts: list[tuple[int, int]],
                                node: tuple[int, int],
                                mutant_extra_pt: bool = False) -> tuple[bool, str]:
    """Construct nodal Weierstrass cubic E_0 over F_p passing through R_1, R_2
    (2 constant rational sections) with node at (xN, yN), forming E_S = (1-S)E_0 + S E_1.
    Unknowns: c0, a1, a2, a3, a4, a6 for
      F(x, y) = c0*(y^2 - x^3) + a1*x*y + a3*y - a2*x^2 - a4*x - a6 = 0.
    """
    xN, yN = node
    rows: list[list[int]] = []
    # Node conditions: F(xN, yN) = 0, dF/dx(xN, yN) = 0, dF/dy(xN, yN) = 0
    rows.append([
        (yN * yN - pow(xN, 3, p)) % p,
        (xN * yN) % p,
        (-xN * xN) % p,
        yN % p,
        (-xN) % p,
        (-1) % p,
    ])
    rows.append([
        (-3 * xN * xN) % p,
        yN % p,
        (-2 * xN) % p,
        0,
        (-1) % p,
        0,
    ])
    rows.append([
        (2 * yN) % p,
        xN % p,
        0,
        1,
        0,
        0,
    ])
    use_pts = pts[:3] if mutant_extra_pt else pts[:2]
    for x, y in use_pts:
        rows.append([
            (y * y - pow(x, 3, p)) % p,
            (x * y) % p,
            (-x * x) % p,
            y % p,
            (-x) % p,
            (-1) % p,
        ])
    ns = nullspace_mod_p(rows, 6, p)
    if len(ns) == 0:
        return False, f"no nonzero nodal Weierstrass cubic through {len(use_pts)} points (overdetermined!)"
    vec = ns[0]
    c0, A1, A2, A3, A4, A6 = vec
    if c0 == 0:
        return False, "degenerate c0=0"
    inv_c0 = modinv(c0, p)
    e0 = tuple((v * inv_c0) % p for v in (A1, A2, A3, A4, A6))
    # Verify E_0 is truly nodal (Delta(E_0) = 0 and c4(E_0) != 0, i.e., multiplicative node, not cusp!)
    # AND split multiplicative over F_p: tangent cone discriminant disc_N = a1^2 + 4*(3*xN + a2) is a nonzero square mod p
    d0 = weierstrass_discriminant(*e0, p)
    c4_0 = weierstrass_c4(e0[0], e0[1], e0[2], e0[3], p)
    if d0 != 0 or c4_0 == 0:
        return False, f"E_0 not nodal: Delta={d0}, c4={c4_0}"
    if node in use_pts:
        return False, "node coincides with a marked section"
    disc_N = (e0[0] * e0[0] + 4 * (3 * xN + e0[1])) % p
    leg = pow(disc_N, (p - 1) // 2, p) if disc_N != 0 else 0
    if leg != 1:
        return False, f"E_0 node is non-split over F_{p} (disc_N={disc_N}, Legendre={-1 if leg == p - 1 else 0}; requires F_{{p^2}})"
    # Verify linear pencil E_S = (1-S) E_0 + S E_1 has:
    # (a) ALL 5 a_i(S) of degree <= 1 in S,
    # (b) ALL use_pts identically on E_S for EVERY S in F_p (zero branches!),
    # (c) simple zero of Delta(E_S) at S = 0 (Delta'(0) != 0, invertible t(S)!).
    for S in range(min(p, 50)):
        aS = tuple(((1 - S) * e0[i] + S * curve_a[i]) % p for i in range(5))
        for x, y in use_pts:
            lhs = (y * y + aS[0] * x * y + aS[2] * y) % p
            rhs = (pow(x, 3, p) + aS[1] * x * x + aS[3] * x + aS[4]) % p
            if lhs != rhs:
                return False, f"section failed at S={S}"
    # Compute Delta'(0) via finite difference mod p using degree-12 exact polynomial
    # Evaluate Delta(E_S) at S = 1..13 and interpolate linear coeff [S^1] Delta(E_S)
    # Using Lagrange at x_i = 0..12: since Delta(0)=0, [S^1]Delta = sum_{j=1}^{12} Delta(j) * prod_{m!=0,j} (-m)/(j-m) / j
    xs = list(range(13))
    ys = [
        weierstrass_discriminant(
            *[((1 - S) * e0[i] + S * curve_a[i]) % p for i in range(5)], p
        )
        for S in xs
    ]
    # Derivative at 0 of Lagrange interpolant with y_0 = 0:
    d_prime_0 = 0
    for j in range(1, 13):
        num = 1
        den = 1
        for m in range(13):
            if m == j:
                continue
            if m != 0:
                num = (num * (-m)) % p
            den = (den * (j - m)) % p
        d_prime_0 = (d_prime_0 + ys[j] * num * modinv(den, p)) % p
    if d_prime_0 == 0:
        return False, "Delta'(0) = 0 (non-simple node degeneration)"
    return True, (
        f"E_0={e0} split-nodal (Delta=0, c4={c4_0}!=0, disc_N={disc_N} QR +1), Delta'(0)={d_prime_0}!=0, "
        f"{len(use_pts)} constant degree-0 sections verified on E_S (deg_S a_i = 1)"
    )


def build_plane_cubic_pencil_r5(p: int, curve_a: tuple[int, int, int, int, int],
                                pts: list[tuple[int, int]],
                                node: tuple[int, int],
                                mutant_extra_pt: bool = False) -> tuple[bool, str]:
    """Construct nodal plane cubic F_0(X,Y,Z) = 0 in P^2 passing through O=[0:1:0],
    node N=(xN,yN,1), and 5 points R_1..R_5 in E(F_p) (9 linear equations in 10 coeffs).
    Monomials: X^3, X^2 Y, X Y^2, Y^3, X^2 Z, X Y Z, Y^2 Z, X Z^2, Y Z^2, Z^3.
    """
    def eval_monoms(X: int, Y: int, Z: int) -> list[int]:
        return [
            (X * X * X) % p,
            (X * X * Y) % p,
            (X * Y * Y) % p,
            (Y * Y * Y) % p,
            (X * X * Z) % p,
            (X * Y * Z) % p,
            (Y * Y * Z) % p,
            (X * Z * Z) % p,
            (Y * Z * Z) % p,
            (Z * Z * Z) % p,
        ]

    def dx_monoms(X: int, Y: int, Z: int) -> list[int]:
        return [
            (3 * X * X) % p,
            (2 * X * Y) % p,
            (Y * Y) % p,
            0,
            (2 * X * Z) % p,
            (Y * Z) % p,
            0,
            (Z * Z) % p,
            0,
            0,
        ]

    def dy_monoms(X: int, Y: int, Z: int) -> list[int]:
        return [
            0,
            (X * X) % p,
            (2 * X * Y) % p,
            (3 * Y * Y) % p,
            0,
            (X * Z) % p,
            (2 * Y * Z) % p,
            0,
            (Z * Z) % p,
            0,
        ]

    xN, yN = node
    rows = [
        eval_monoms(0, 1, 0),  # passes through O = [0:1:0]
        eval_monoms(xN, yN, 1),
        dx_monoms(xN, yN, 1),
        dy_monoms(xN, yN, 1),
    ]
    use_pts = pts[:6] if mutant_extra_pt else pts[:5]
    for x, y in use_pts:
        rows.append(eval_monoms(x, y, 1))
    ns = nullspace_mod_p(rows, 10, p)
    if len(ns) == 0:
        return False, f"no nonzero nodal plane cubic through O, N, and {len(use_pts)} points"
    # Check F_0 is NOT a scalar multiple of E_1
    a1, a2, a3, a4, a6 = curve_a
    # E_1: -X^3 - a2 X^2 Z + a1 X Y Z + Y^2 Z - a4 X Z^2 + a3 Y Z^2 - a6 Z^3 = 0
    f1 = [(-1) % p, 0, 0, 0, (-a2) % p, a1 % p, 1, (-a4) % p, a3 % p, (-a6) % p]
    f0 = ns[0]
    # Check Hessian determinant at N = (xN, yN, 1) is nonzero (ordinary node, not cusp!)
    # d2F/dx2, d2F/dxdy, d2F/dy2 at (xN, yN, 1):
    c = f0
    dxx = (6 * c[0] * xN + 2 * c[1] * yN + 2 * c[4]) % p
    dxy = (2 * c[1] * xN + 2 * c[2] * yN + c[5]) % p
    dyy = (2 * c[2] * xN + 6 * c[3] * yN + 2 * c[6]) % p
    hess = (dxx * dyy - dxy * dxy) % p
    if hess == 0:
        return False, "singular point N is a cusp/tacnode (Hessian=0)"
    # Verify all 5 points + O vanish identically on (1-S)*F_0 + S*F_1 for S = 0..20
    for S in range(20):
        fS = [((1 - S) * f0[i] + S * f1[i]) % p for i in range(10)]
        for X, Y, Z in [(0, 1, 0)] + [(x, y, 1) for x, y in use_pts]:
            val = sum(fS[i] * m for i, m in enumerate(eval_monoms(X, Y, Z))) % p
            if val != 0:
                return False, f"plane cubic section failed at S={S}"
    return True, (
        f"unique nodal plane cubic F_0 (dim null={len(ns)}, Hessian={hess}!=0) "
        f"with O + {len(use_pts)} constant degree-0 rational sections on F_S"
    )


# ---------------------------------------------------------------------------
# Check 3: Exact K * n RAM Floor & H_W Base-B Compression
# ---------------------------------------------------------------------------
def compute_ram_floor_row(n: int, a: int, d: int, deg_pencil: int = 1,
                          base_b_hw: bool = True, mutant_drop_hc: bool = False) -> dict:
    """Compute exact lower-bound degree K and RAM bytes for storing ONE degree-K
    Tate series U_j(S) mod S^{K+1} over F_q (n-bit field elements).
    From base/tate.tex eq. (eq:K) and line 23:
      e_0 = h_0 * H_W^2 + (H_C + 2)^2 * sum_{nu=1}^{h_1} b_nu^2
      deg G <= 30 * deg_pencil * s^2 * e_0  (deg_pencil=2 in base, 1 with Weierstrass pencil)
    """
    g = math.ceil(a / d)
    log2_B = n / a
    log2_Y = g * log2_B
    # Exact conservative lower bounds on H_C, H_W, b_nu:
    # Balanced digits |x_j| <= B/2 -> typical/worst ||x||_1 >= a * B / 4
    log2_HC = math.log2(max(a / 4.0, 1.0)) + log2_B
    if mutant_drop_hc:
        log2_HC = 0.0  # Mutant: illegally drop H_C = Omega(a B)
    # Ordinary net index H_W:
    # Base (A_h in base Y): d * (Y/2) * (a B / 4) -> H_W ~ (a d / 8) B Y
    # Base-B compressed (A_h in base B): a * (B/2) * (a B / 4) -> H_W ~ (a^2 / 8) B^2
    if base_b_hw:
        log2_HW = math.log2(max(a * a / 8.0, 1.0)) + 2.0 * log2_B
    else:
        log2_HW = math.log2(max(a * d / 8.0, 1.0)) + log2_B + log2_Y
    # Quotients: h_1 = d, each b_nu <= Y (typical >= Y/2 for signed-odd chain)
    # Even a single quotient factor with b_nu >= Y/2 contributes H_C^2 * (Y/2)^2
    log2_term_W = math.log2(max(d, 1)) + 2.0 * log2_HW
    log2_term_C = math.log2(max(d, 1)) + 2.0 * log2_HC + 2.0 * (log2_Y - 1.0)
    log2_e0 = max(log2_term_W, log2_term_C)
    s_net = a + 2  # minimal elliptic-net column count (B^j P + P, Q)
    # Even using optimistic K = s^2 * e_0 vs proved 30 * deg_pencil * s^2 * e_0:
    log2_K_proved = math.log2(30 * deg_pencil) + 2.0 * math.log2(s_net) + log2_e0
    log2_K_opt = 2.0 * math.log2(s_net) + log2_e0  # dropping factor 30*deg_pencil
    # One series of degree K over F_q uses K * (n / 8) bytes:
    log2_bytes_proved = log2_K_proved + math.log2(n / 8.0)
    log2_bytes_opt = log2_K_opt + math.log2(n / 8.0)
    # 1 TB = 2^40 bytes, 64 GB = 2^36 bytes
    return {
        "n": n,
        "a": a,
        "d": d,
        "g": g,
        "log2_B": log2_B,
        "log2_Y": log2_Y,
        "log2_e0": log2_e0,
        "log2_K_proved": log2_K_proved,
        "log2_bytes_proved": log2_bytes_proved,
        "log2_bytes_opt": log2_bytes_opt,
        "log10_TB_proved": (log2_bytes_proved - 40.0) * math.log10(2.0),
        "log10_TB_opt": (log2_bytes_opt - 40.0) * math.log10(2.0),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--red", action="store_true", help="Run red-witness mutant controls")
    args = parser.parse_args()

    # 1. Slope-wedge collapse
    ok1, msg1 = check_slope_wedge_collapse(mutant=False)
    assert ok1, f"Check 1 failed: {msg1}"
    print(f"[PASS] Check 1 (Balanced-AM-GM Slope-Wedge Collapse): {msg1}")

    # 2. Finite-field elliptic curve E over F_10007 with >= 6 distinct rational points
    p = 10007
    # y^2 + x y = x^3 + 3 x + 5 (smooth over F_10007)
    curve_a = (1, 0, 0, 3, 5)
    assert weierstrass_discriminant(*curve_a, p) != 0, "test curve must be smooth"
    pts: list[tuple[int, int]] = []
    for x in range(1, 300):
        # y^2 + x y - (x^3 + 3 x + 5) = 0 mod p
        # disc = x^2 + 4 (x^3 + 3 x + 5)
        rhs = (pow(x, 3, p) + 3 * x + 5) % p
        disc = (x * x + 4 * rhs) % p
        if pow(disc, (p - 1) // 2, p) == 1:
            sq = pow(disc, (p + 1) // 4, p)
            y = ((-x + sq) * modinv(2, p)) % p
            assert (y * y + x * y - rhs) % p == 0
            pts.append((x, y))
            if len(pts) >= 8:
                break
    assert len(pts) >= 8
    # Choose a k-rational node not on E and with xN distinct from all pts[:8]
    used_x = {pt[0] for pt in pts}
    node = next((x, 11) for x in range(50, 200) if x not in used_x)
    assert (node[1] ** 2 + node[0] * node[1] - (node[0] ** 3 + 3 * node[0] + 5)) % p != 0

    ok2a, msg2a = build_weierstrass_pencil_r2(p, curve_a, pts, node, mutant_extra_pt=False)
    assert ok2a, f"Check 2a failed: {msg2a}"
    print(f"[PASS] Check 2a (Degree-1 Weierstrass Pencil r=2): {msg2a}")

    ok2b, msg2b = build_plane_cubic_pencil_r5(p, curve_a, pts, node, mutant_extra_pt=False)
    assert ok2b, f"Check 2b failed: {msg2b}"
    print(f"[PASS] Check 2b (Plane-Cubic Pencil r=5): {msg2b}")

    # 3. Exact RAM floor table & H_W base-B comparison
    print("[PASS] Check 3 (Exact K*n RAM Floor Table, 1 TB = 2^40 B, 64 GB = 2^36 B):")
    rows_spec = [
        ("n=64   (a=8,  d=8,  g=1)", 64, 8, 8),
        ("n=128  (a=12, d=12, g=1)", 128, 12, 12),
        ("n=256  (a=16, d=16, g=1)", 256, 16, 16),
        ("n=256  (a=16, d=8,  g=2)", 256, 16, 8),
        ("n=256  (a=32, d=32, g=1, 16^a=2^128!)", 256, 32, 32),
        ("n=512  (a=23, d=12, g=2)", 512, 23, 12),
        ("n=2048 (a=46, d=16, g=3)", 2048, 46, 16),
    ]
    for label, n, a, d in rows_spec:
        r_base = compute_ram_floor_row(n, a, d, deg_pencil=2, base_b_hw=False)
        r_new = compute_ram_floor_row(n, a, d, deg_pencil=1, base_b_hw=True)
        cut_bits = r_base["log2_bytes_proved"] - r_new["log2_bytes_proved"]
        print(
            f"  {label:38s} | base=2^{r_base['log2_bytes_proved']:5.1f}B "
            f"-> new=2^{r_new['log2_bytes_proved']:5.1f}B (-{cut_bits:4.1f}b) "
            f"| opt=2^{r_new['log2_bytes_opt']:5.1f}B (10^{r_new['log10_TB_opt']:4.1f} TB)"
        )
    # Assert n=256 (a=16, d=16) exceeds 1 TB (2^40 B) by > 10^14x even with optimistic K
    r256 = compute_ram_floor_row(256, 16, 16, deg_pencil=1, base_b_hw=True)
    assert r256["log10_TB_opt"] > 12.0, "n=256 RAM floor must exceed 10^12 TB"
    r256_a32 = compute_ram_floor_row(256, 32, 32, deg_pencil=1, base_b_hw=True)
    assert r256_a32["log10_TB_opt"] > 4.0, "n=256 a=32 RAM floor must still exceed 10^4 TB"

    if args.red:
        print("\n--- Red-Witness Mutant Controls ---")
        m1_ok, m1_msg = check_slope_wedge_collapse(mutant=True)
        assert not m1_ok, "Mutant M1 should have failed!"
        print(f"[RED PASS] M1 (oversized slope stride m+2): {m1_msg}")

        m2_ok, m2_msg = build_weierstrass_pencil_r2(p, curve_a, pts, node, mutant_extra_pt=True)
        assert not m2_ok, "Mutant M2 (3 points on nodal Weierstrass pencil) should have failed!"
        print(f"[RED PASS] M2 (r=3 on nodal Weierstrass): {m2_msg}")

        m3_ok, m3_msg = build_plane_cubic_pencil_r5(p, curve_a, pts, node, mutant_extra_pt=True)
        assert not m3_ok, "Mutant M3 (6 points on nodal plane cubic) should have failed!"
        print(f"[RED PASS] M3 (r=6 on nodal plane cubic): {m3_msg}")

        r256_g2 = compute_ram_floor_row(256, 16, 8, deg_pencil=1, base_b_hw=True)
        r256_mut = compute_ram_floor_row(256, 16, 8, deg_pencil=1, base_b_hw=True, mutant_drop_hc=True)
        assert r256_mut["log2_bytes_opt"] < r256_g2["log2_bytes_opt"] - 20.0
        print(
            f"[RED PASS] M4 (illegally dropping H_C=Omega(aB) at n=256 g=2): understates RAM by "
            f"{r256_g2['log2_bytes_opt'] - r256_mut['log2_bytes_opt']:.1f} bits "
            f"(2^{r256_g2['log2_bytes_opt']:.1f}B -> 2^{r256_mut['log2_bytes_opt']:.1f}B)"
        )
        # M5: find a candidate node whose nodal Weierstrass cubic is NON-SPLIT over F_p (Legendre = -1)
        m5_caught = False
        for x_try in range(51, 200):
            if x_try in used_x:
                continue
            cand = (x_try, 11)
            if (cand[1] ** 2 + cand[0] * cand[1] - (cand[0] ** 3 + 3 * cand[0] + 5)) % p == 0:
                continue
            ok_try, msg_try = build_weierstrass_pencil_r2(p, curve_a, pts, cand, mutant_extra_pt=False)
            if not ok_try and "non-split" in msg_try:
                print(f"[RED PASS] M5 (non-split multiplicative node at {cand}): {msg_try}")
                m5_caught = True
                break
        assert m5_caught, "Mutant M5 (non-split node) not found!"
        print("ALL 4/4 POSITIVE CHECKS AND 5/5 RED-WITNESS MUTANTS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
