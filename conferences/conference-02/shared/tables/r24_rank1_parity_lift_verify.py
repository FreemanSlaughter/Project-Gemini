#!/usr/bin/env python3
"""Standalone zero-float pure-Fraction verifier for Round 24 Wall-A <-> Wall-B Rank-1 Parity Lift.

Usage:
  python3 -I r24_rank1_parity_lift_verify.py                      # full green check
  python3 -I r24_rank1_parity_lift_verify.py --red n10_perturb    # red control 1 (must exit 1)
  python3 -I r24_rank1_parity_lift_verify.py --red n8_dual        # red control 2 (must exit 1)
  python3 -I r24_rank1_parity_lift_verify.py --red m2_sharp       # red control 3 (must exit 1)
"""
import json, math, os, sys
from collections import Counter
from fractions import Fraction


def partitions(n, max_v=None):
    if max_v is None:
        max_v = n
    if n == 0:
        yield ()
        return
    for v in range(min(n, max_v), 0, -1):
        for rest in partitions(n - v, v):
            yield (v,) + rest


def z_L(L):
    c = Counter(L)
    res = 1
    for k, m in c.items():
        res *= (k ** m) * math.factorial(m)
    return res


def mult_B_in_L(B, L):
    cB = Counter(B)
    cL = Counter(L)
    res = 1
    for k, m in cB.items():
        if cL[k] < m:
            return 0
        for i in range(m):
            res *= (cL[k] - i)
    return res


def verify_arm1(arm1, red_mode=None):
    n = int(arm1["n"])
    m_ord = int(arm1["m_ord"])
    parts = [tuple(L) for L in arm1["partitions"]]
    expected_parts = list(partitions(n))
    assert parts == expected_parts, "Arm1: partition list mismatch"
    N = len(parts)
    w = [Fraction(1, z_L(L)) for L in parts]
    assert sum(w) == Fraction(1), "Arm1: cycle measure does not sum to 1"
    lam = [(-1) ** len(L) for L in parts]
    assert sum(w[i] * lam[i] for i in range(N)) == Fraction(0), "Arm1: E[lam] != 0"
    idx_p = parts.index((n,))
    f1 = [Fraction(int(num), int(den)) for num, den in zip(arm1["f1_num"], arm1["f1_den"])]
    if red_mode == "n10_perturb":
        f1[1] = f1[1] + Fraction(1, 100)
    assert f1[idx_p] == Fraction(-1), "Arm1: f1((n,)) != -1"
    for i, val in enumerate(f1):
        assert Fraction(-1) <= val <= Fraction(1), f"Arm1: |f1[{parts[i]}]| > 1 ({val})"

    # 1D half-level BV check (sum B <= m_ord)
    prefs_bv = [()]
    for s in range(1, m_ord + 1):
        prefs_bv.extend(partitions(s))
    for B in prefs_bv:
        val = sum(w[i] * mult_B_in_L(B, parts[i]) * f1[i] for i in range(N))
        assert val == Fraction(0), f"Arm1: 1D BV prefix {B} nonzero: {val}"

    # 1D shifted-prime rough Liouville cancellation
    chowla_1d = sum(w[i] * lam[i] * f1[i] for i in range(N))
    assert chowla_1d == Fraction(0), f"Arm1: 1D E[f1 * lam] nonzero: {chowla_1d}"

    # Exhaustive 2D Rank-1 Lift verification over all N*N = 1,764 pairs:
    # a(L1, L2) = 1 - f1(L1) * f1(L2)
    min_a = Fraction(2)
    max_a = Fraction(0)
    for i in range(N):
        for j in range(N):
            aij = Fraction(1) - f1[i] * f1[j]
            if aij < min_a:
                min_a = aij
            if aij > max_a:
                max_a = aij
    assert min_a >= Fraction(0) and max_a <= Fraction(2), f"Arm1: 2D bounds failed [{min_a}, {max_a}]"
    assert Fraction(1) - f1[idx_p] * f1[idx_p] == Fraction(0), "Arm1: twin prime entry nonzero"
    for j in range(N):
        assert Fraction(1) - f1[idx_p] * f1[j] == Fraction(1) + f1[j], "Arm1: 1-prime slice mismatch"

    # Exhaustive Wall-A Joint Type I verification: ALL (B1, B2) with sum(B1)+sum(B2) <= n (and min <= m_ord)
    prefs_all = [()]
    pref_sum = [0]
    for s in range(1, n - 1):
        for B in partitions(s):
            prefs_all.append(B)
            pref_sum.append(s)
    # Precompute 1D factor moments M1[b] = sum_i w_i * mult(B, L_i) * f1[i]
    M1_f = [sum(w[i] * mult_B_in_L(B, parts[i]) * f1[i] for i in range(N)) for B in prefs_all]
    n_joint_triangle = 0
    n_joint_Lshape = 0
    boundary_checked = 0
    for b1 in range(len(prefs_all)):
        for b2 in range(b1, len(prefs_all)):
            s1, s2 = pref_sum[b1], pref_sum[b2]
            if min(s1, s2) <= m_ord:
                # Exact 2D joint Type I expectation E[(a - 1) | B1, B2] = -M1_f[b1] * M1_f[b2]
                joint_val = -M1_f[b1] * M1_f[b2]
                assert joint_val == Fraction(0), f"Arm1: Joint Type I failed at ({prefs_all[b1]}, {prefs_all[b2]})"
                n_joint_Lshape += 1
                if s1 + s2 <= n:
                    n_joint_triangle += 1
                    # Direct unfactored 1,764-term sum verification on exact boundary s1 + s2 == n (max Wall-A level)
                    if s1 + s2 == n and len(prefs_all[b1]) <= 1 and len(prefs_all[b2]) <= 1:
                        B1, B2 = prefs_all[b1], prefs_all[b2]
                        direct_jt = Fraction(0)
                        for i in range(N):
                            m1 = mult_B_in_L(B1, parts[i])
                            if m1 == 0:
                                continue
                            for j in range(N):
                                m2 = mult_B_in_L(B2, parts[j])
                                if m2 == 0:
                                    continue
                                direct_jt += w[i] * w[j] * m1 * m2 * (-f1[i] * f1[j])
                        assert direct_jt == Fraction(0), f"Arm1: direct 2D sum nonzero at ({B1}, {B2}): {direct_jt}"
                        boundary_checked += 1
    assert boundary_checked >= 4, f"Arm1: expected >=4 boundary pairs checked, got {boundary_checked}"

    # Direct exhaustive 1,764-term verification of 2D Chowla AND two extra spectral observables
    psi_list = [
        ("lam", [Fraction(lam[i]) for i in range(N)]),
        ("centered_omega", None),
        ("centered_semiprime", None),
    ]
    mean_omega = sum(w[i] * len(parts[i]) for i in range(N))
    psi_list[1] = ("centered_omega", [Fraction(len(parts[i])) - mean_omega for i in range(N)])
    mean_semi = sum(w[i] * (1 if len(parts[i]) == 2 else 0) for i in range(N))
    psi_list[2] = ("centered_semiprime", [Fraction(1 if len(parts[i]) == 2 else 0) - mean_semi for i in range(N)])

    spectral_vals = {}
    for pname, psi in psi_list:
        assert sum(w[i] * psi[i] for i in range(N)) == Fraction(0), f"Arm1: {pname} not mean-zero"
        direct_2d = Fraction(0)
        for i in range(N):
            for j in range(N):
                direct_2d += w[i] * w[j] * psi[i] * psi[j] * (Fraction(1) - f1[i] * f1[j])
        e1 = sum(w[i] * f1[i] * psi[i] for i in range(N))
        assert direct_2d == -(e1 * e1), f"Arm1: spectral identity mismatch on {pname}"
        spectral_vals[pname] = direct_2d
    assert spectral_vals["lam"] == Fraction(0), f"Arm1: 2D Chowla nonzero: {spectral_vals['lam']}"
    print(f"[GREEN] Arm 1 (n={n}, m={m_ord}, {N} parts, {N*N} 2D pairs): "
          f"a in [{min_a}, {max_a}], 1D BV {len(prefs_bv)}/{len(prefs_bv)}==0, "
          f"Wall-A Joint Type I {n_joint_triangle} triangle / {n_joint_Lshape} L-shape ==0, "
          f"2D Chowla == 0, spectral checks 3/3 exact!")


def verify_arm2(arm2, red_mode=None):
    n = int(arm2["n"])
    m_ord = int(arm2["m_ord"])
    parts = list(partitions(n))
    N = len(parts)
    w = [Fraction(1, z_L(L)) for L in parts]
    lam = [(-1) ** len(L) for L in parts]
    idx_p = parts.index((n,))
    prefs = [tuple(B) for B in arm2["prefixes"]]
    expected_prefs = [()]
    for s in range(1, m_ord + 1):
        expected_prefs.extend(partitions(s))
    assert prefs == expected_prefs, "Arm2: prefix list mismatch"
    y = [Fraction(int(num), int(den)) for num, den in zip(arm2["y_num"], arm2["y_den"])]
    r_vec = []
    for i in range(N):
        aty = sum(y[b] * w[i] * mult_B_in_L(prefs[b], parts[i]) for b in range(len(prefs)))
        r_vec.append(w[i] * lam[i] - aty)
    lb = -r_vec[idx_p] - sum(abs(r_vec[i]) for i in range(N) if i != idx_p)
    target = Fraction(int(arm2["certified_lb_num"]), int(arm2["certified_lb_den"]))
    if red_mode == "n8_dual":
        target = Fraction(1, 19)  # strictly > 5/96 = 0.0520833..., must fail!
    assert lb >= target, f"Arm2: dual LB {lb} < claimed target {target}"
    assert -(lb * lb) == Fraction(int(arm2["rank1_chowla_ub_num"]), int(arm2["rank1_chowla_ub_den"]))
    print(f"[GREEN] Arm 2 (n={n}, m={m_ord} exact dual): E[a1*lam] >= {lb} ({float(lb):.8f}) => rank-1 2D Chowla <= {-(lb*lb)} < 0!")


def verify_arm3(arm3, red_mode=None):
    def P3(x, y, z):
        return Fraction(1) - (x * y + x * z + y * z) - Fraction(2) * x * y * z

    for z in [Fraction(-1), Fraction(-1, 2), Fraction(0), Fraction(1, 2), Fraction(1)]:
        assert P3(Fraction(-1), Fraction(-1), z) == Fraction(0)
        assert P3(Fraction(-1), z, Fraction(-1)) == Fraction(0)
        assert P3(z, Fraction(-1), Fraction(-1)) == Fraction(0)
    assert P3(Fraction(1), Fraction(1), Fraction(1)) == Fraction(arm3["eval_1_1_1"]) < 0
    x_red = Fraction(*arm3["sharp_m2_red_x"])
    val_red = Fraction(1) - x_red * x_red
    assert val_red == Fraction(*arm3["sharp_m2_red_val"]) < 0
    if red_mode == "m2_sharp":
        assert val_red >= 0, f"Arm3 RED: M > 2 breaks non-negativity at f1={x_red}: 1 - f1^2 = {val_red} < 0"
    print(f"[GREEN] Arm 3 (k=3 breakdown & M=2 sharpness): P3(-1,-1,z)==0, P3(1,1,1)=-4<0; M=5/2 gives 1-(3/2)^2=-5/4<0!")


def main():
    red_mode = None
    if len(sys.argv) >= 3 and sys.argv[1] == "--red":
        red_mode = sys.argv[2]
    here = os.path.dirname(os.path.abspath(__file__))
    jpath = os.path.join(here, "r24_rank1_parity_lift.json")
    with open(jpath) as fh:
        data = json.load(fh)
    verify_arm1(data["arm1_n10_m5_lift"], red_mode=red_mode)
    verify_arm2(data["arm2_n8_m4_dual"], red_mode=red_mode)
    verify_arm3(data["arm3_k3_breakdown"], red_mode=red_mode)
    if red_mode is not None:
        raise AssertionError(f"RED mode {red_mode} unexpectedly passed!")
    print("ALL ZERO-FLOAT PURE-FRACTION CHECKS PASSED.")


if __name__ == "__main__":
    main()
