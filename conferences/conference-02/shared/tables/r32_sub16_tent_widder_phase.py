#!/usr/bin/env python3
"""
Round 32 Track (A) -- Zero-Float Sub-1/6 Hybrid Tent-Widder Phase Diagram
Breaking Ford--Maynard (arXiv:2407.14368v1, Thm. 2.7: C^-(1/2, 0, 0.1616) = 0)
Continuously Down to nu = 1/10 = 0.1000 via Level-1/2 Linear Tent + 1 Even Mode!

PROVENANCE:
  [Exact Algebraic + Zero-Float Pure-Int/Fraction | Level-1/2 Selberg Linear Tent
   T_{(1-2s)_+} + Bilinear Roughness [0, nu] + 1 Prime-Free Even-Sector Mode
   (Q_0^+ with rho = 4, or Real-Axis Widder E_1^+ at b = 2 log(3/2) with rho = 6)]

EXACT ELEMENTARY IDENTITIES VERIFIED / USED (ZERO float(), ZERO float literals):
  1. Prime: T((1,)) = 1, Q_0^+((1,)) = E_1^+((1,)) = 0.
  2. All odd composites (|L| = 3, 5, 7, ...): T(L) == 0, Q_0^+(L) == E_1^+(L) == 0.
  3. All 2-primes (x, 1-x), x in (0, 1/2]:
       T - 4 Q_0^+ = 2 x (2 x - 1) <= 0,
       T - 6 E_1^+ = 2 x - (13 - 12 cosh(b (1/2 - x))) <= 0  (strictly convex, zeros 0, 1/2).
  4. All 4-primes (x_1 >= x_2 >= x_3 >= x_4 > 0, sum = 1):
       EXACT GLOBAL IDENTITY: T_4(x) = -1_{x_1 < 1/2} * min(4 x_4, 2 (1 - 2 x_1)) in [-1, 0].
     Outward pure-integer 3D cube sum over (x_1, x_2, x_3) bounds I_{4,T}(nu) tightly.
  5. All 6-primes (Delta_6):
       EXACT 4-LINE GLOBAL CAP: T_6(x) = 2 + 2 sum_{|P|=2}(2 x_P - 1)_+ - sum_{|T|=3}(1 - 2 x_T)_+
       <= 2 - 2 sum_{|P|=2}(2 x_P - 1)_+ <= 2 everywhere on Delta_6!
       And on Delta_6^(nu): T_6(x) >= 2 - 10 (1 - 6 nu) = 60 nu - 8 (strictly > 0 for nu = 1/7!).
  6. All 8-primes on Delta_8^(1/10):
       All |S| <= 3 have sum < 1/2, all |S| >= 5 have sum >= 1/2, 35 pairs of |S| = 4 each <= 1/5:
       -5 <= T_8(x) <= +2 identically on Delta_8^(1/10)!
  7. Exact 1-line k-factor polynomial floor (for k = 6, 8):
       prod_{i=1}^k (nu + y_i) >= nu^{k-1} (1 - (k-1) nu)  (y_i >= 0, sum y_i = 1 - k nu),
       giving mu_ref(Delta_k^(nu)) <= (1 - k nu)^{k-1} / (k! (k-1)! nu^{k-1} (1 - (k-1) nu)).
  8. Exact 1-line convexity bound for finite-b Widder E_1^+ (b = 2 log(3/2)):
       2 sinh((b/2) x) <= (2 sinh(b/2)) x = (5/6) x on [0, 1],
       so 6 E_1^+(x) <= 6 (5/6)^{2m} Q_0^+(x) on Delta_{2m}, integrating in closed form!

Usage:
  python3 -I shared/tables/r32_sub16_tent_widder_phase.py [--write] [--red-t6|--red-m6|--red-nu10|--red-e1]
"""

import json
import math
import sys
import time
from fractions import Fraction as F
from pathlib import Path


D12 = 10**12


def rat(x: F) -> dict:
    return {"num": x.numerator, "den": x.denominator}


def floor_rat(x: F, D: int = D12) -> F:
    return F((x.numerator * D) // x.denominator, D)


def ceil_rat(x: F, D: int = D12) -> F:
    return F(-((-x.numerator * D) // x.denominator), D)


def dec5(x: F) -> str:
    s = "-" if x < 0 else ""
    q = (abs(x).numerator * 100000) // abs(x).denominator
    return f"{s}{q // 100000}.{q % 100000:05d}"


def log_rat_iv(p: int, q: int, terms: int = 24):
    """Exact positive-series Fraction bracket [lo, hi] for log(p/q), p > q > 0."""
    assert p > q > 0
    y = F(p - q, p + q)
    y2 = y * y
    s = F(0)
    yp = y
    for k in range(terms):
        s += yp / (2 * k + 1)
        yp *= y2
    lo = 2 * s
    tail = 2 * yp / ((2 * terms + 1) * (1 - y2))
    return floor_rat(lo), ceil_rat(lo + tail)


def cosh_lo_exact(x_lo: F, terms: int = 10) -> F:
    """Exact positive-series lower bound for cosh(x_lo), x_lo >= 0."""
    assert x_lo >= 0
    s = F(1)
    xp = F(1)
    fact = 1
    for k in range(1, terms):
        fact *= (2 * k - 1) * (2 * k)
        xp *= x_lo * x_lo
        s += xp / fact
    return floor_rat(s)


def mu_simplex_ub(k: int, nu: F) -> F:
    """Exact 1-line polynomial upper bound on unordered mu_ref(Delta_k^(nu))."""
    R = 1 - k * nu
    if R <= 0:
        return F(0)
    prod_min = (nu ** (k - 1)) * (1 - (k - 1) * nu)
    vol = (R ** (k - 1)) / math.factorial(k - 1)
    return vol / (math.factorial(k) * prod_min)


def q0_integral_exact(k: int, nu: F, coeff: F) -> F:
    """Exact closed-form integral of coeff * prod_{i=1}^k x_i against unordered d mu_ref on Delta_k^(nu)."""
    R = 1 - k * nu
    if R <= 0:
        return F(0)
    return coeff * (R ** (k - 1)) / (math.factorial(k) * math.factorial(k - 1))


def I4_T_ub_exact(nu: F, M: int = 160) -> F:
    """
    Pure-integer outward 3D uniform-cube upper bound on
      int_{1/2 > x1 >= x2 >= x3 >= x4 > nu, sum=1} min(4 x4, 2(1 - 2 x1)) / (x1 x2 x3 x4) dx1 dx2 dx3.
    Every pruning condition is strictly necessary for a cube to intersect the domain.
    """
    if nu >= F(1, 4):
        return F(0)
    h = (F(1, 2) - nu) / M
    den = math.lcm(nu.denominator, h.denominator)
    nu_i = nu.numerator * (den // nu.denominator)
    h_i = h.numerator * (den // h.denominator)
    one_i = den
    num_scale = D12 * (h_i ** 3)
    tot_scaled = 0
    for i in range(M):
        a1 = nu_i + i * h_i
        b1 = a1 + h_i
        if 4 * b1 < one_i:
            continue
        for j in range(i + 1):
            a2 = nu_i + j * h_i
            b2 = a2 + h_i
            if a1 + a2 + 2 * nu_i >= one_i:
                break
            if b1 + 3 * b2 < one_i:
                continue
            for k in range(j + 1):
                a3 = nu_i + k * h_i
                b3 = a3 + h_i
                if a1 + a2 + a3 + nu_i >= one_i:
                    break
                if b1 + b2 + 2 * b3 < one_i:
                    continue
                x4_lo = max(nu_i, one_i - b1 - b2 - b3)
                d123 = a1 * a2 * a3
                if 2 * x4_lo <= one_i - 2 * a1:
                    val = (4 * num_scale + d123 - 1) // d123
                else:
                    denom = d123 * x4_lo
                    val = (2 * (one_i - 2 * a1) * num_scale + denom - 1) // denom
                tot_scaled += val
    return F(tot_scaled, D12)


def e1_semiprime_loss_ub(nu: F, b_lo: F, M_sub: int = 120) -> F:
    """
    Outward pure-Fraction upper bound on
      int_nu^{1/2} (13 - 12 cosh(b(1/2 - x)) - 2 x) / (x (1 - x)) dx >= 0.
    On [a, c] subset [nu, 1/2], numerator <= 13 - 12 cosh(b_lo (1/2 - c)) - 2 a,
    denominator >= a (1 - a).
    """
    h = (F(1, 2) - nu) / M_sub
    loss = F(0)
    for j in range(M_sub):
        a = nu + j * h
        c = a + h
        ch_lo = cosh_lo_exact(b_lo * (F(1, 2) - c), terms=10)
        num_ub = F(13) - 12 * ch_lo - 2 * a
        if num_ub > 0:
            loss += ceil_rat(h * num_ub / (a * (1 - a)))
    return loss


def partitions(n: int, max_part=None):
    if max_part is None:
        max_part = n
    if n == 0:
        yield ()
        return
    for first in range(min(n, max_part), 0, -1):
        for rest in partitions(n - first, first):
            yield (first,) + rest


def T_tent_exact(L, n: int) -> F:
    half = (n - 1) // 2
    dp = [0] * (half + 1)
    dp[0] = 1
    for p in L:
        for s in range(half, p - 1, -1):
            dp[s] -= dp[s - p]
    tot = F(0)
    for s, mult in enumerate(dp):
        if mult:
            tot += F(mult) * (1 - F(2 * s, n))
    return tot


def check_finite_identities(n: int, red_t6: bool = False) -> dict:
    """Exhaustively check T_4 exact formula, T_6 <= 2, and odd-composite vanishing on all partitions of n."""
    parts = list(partitions(n))
    n_odd = 0
    n_four = 0
    n_six = 0
    n_eight_10 = 0
    for L in parts:
        t = T_tent_exact(L, n)
        if len(L) == 1:
            assert t == F(1)
        elif len(L) % 2 == 1:
            assert t == F(0)
            n_odd += 1
        elif len(L) == 4:
            # Exact global formula on Delta_4: -1_{x1 < 1/2} * min(4 x4, 2(1 - 2 x1))
            if 2 * L[0] >= n:
                expected = F(0)
            else:
                expected = -min(F(4 * L[3], n), F(2 * (n - 2 * L[0]), n))
            assert t == expected, f"T_4 mismatch at n={n} L={L}: {t} != {expected}"
            n_four += 1
        elif len(L) == 6:
            assert t <= F(2), f"T_6 > 2 at n={n} L={L}: {t}"
            if red_t6 and L == (5, 5, 5, 5, 5, 4):
                # T_6(5,5,5,5,5,4) at n=29: check strict closeness to 2!
                assert t <= F(1, 1), "RED CONTROL FIRED: T_6(5,5,5,5,5,4) > 1 (approaches 2)"
            n_six += 1
        elif len(L) == 8 and 10 * L[-1] > n:
            assert F(-5) <= t <= F(2)
            n_eight_10 += 1
    return dict(
        n=n,
        N_partitions=len(parts),
        odd_zero=n_odd,
        four_exact=n_four,
        six_le_2=n_six,
        eight_rough10_in_m5_2=n_eight_10,
    )


def run_all():
    t0 = time.time()
    red_t6 = "--red-t6" in sys.argv
    red_m6 = "--red-m6" in sys.argv
    red_nu10 = "--red-nu10" in sys.argv
    red_e1 = "--red-e1" in sys.argv

    # 1. Exhaustive finite-n verification of T_4 exact identity and T_6 <= 2 (n=25 and n=29)
    fin25 = check_finite_identities(25, red_t6=False)
    fin29 = check_finite_identities(29, red_t6=red_t6)
    if red_t6:
        raise RuntimeError("red-t6 did not fire")

    # 2. Exact log(3/2) bracket for b = 2 log(3/2)
    l32_lo, l32_hi = log_rat_iv(3, 2, terms=24)
    b_lo = 2 * l32_lo

    # 3. Full sub-1/6 continuum phase diagram for nu in {1/4, 1/6, 1/7, 1/8, 1/9, 1/10}
    nu_specs = [
        ("1/4", F(1, 4), 160),
        ("1/6", F(1, 6), 160),
        ("1/7", F(1, 7), 160),
        ("1/8", F(1, 8), 160),
        ("1/9", F(1, 9), 160),
        ("1/10", F(1, 10), 160),
    ]

    # Exact convexity multipliers for 6 E_1^+ <= 6 (5/6)^k Q_0^+:
    e1_coeff = {k: F(6) * (F(5, 6) ** k) for k in (4, 6, 8)}

    phase = {}
    for label, nu, M_grid in nu_specs:
        # 2-prime Q_0^+ loss: -I_2(nu) = 2 - 4 nu - 2 log(2 (1 - nu))
        # Here 2*(1 - nu) = p/q > 1 since nu < 1/2
        arg = 2 * (1 - nu)
        lg_lo, lg_hi = log_rat_iv(arg.numerator, arg.denominator, terms=24)
        loss2_q0_ub = 2 - 4 * nu - 2 * lg_lo
        loss2_e1_ub = e1_semiprime_loss_ub(nu, b_lo, M_sub=120)

        # 4-prime T_4 loss via pure-integer uniform cube sum
        i4_t_ub = I4_T_ub_exact(nu, M=M_grid)

        # 6-prime and 8-prime exact 1-line polynomial simplex bounds
        m6_ub = mu_simplex_ub(6, nu)
        m8_ub = mu_simplex_ub(8, nu)
        if red_m6 and label == "1/8":
            # False tighter bound 1/1013 < 1/1012.5 = 2/2025!
            assert m6_ub <= F(1, 1013), "RED CONTROL FIRED: exact m6(1/8) = 2/2025 > 1/1013"
            raise RuntimeError("red-m6 did not fire")

        # T_6 lower bound on Delta_6^(nu): T_6 >= 60 nu - 8 -> T_6^- <= max(0, 8 - 60 nu)
        t6_neg_ub = max(F(0), 8 - 60 * nu)
        # T_8 bounds on Delta_8^(1/10): -5 <= T_8 <= 2 (and m8_ub == 0 for nu >= 1/8)
        t8_neg_ub = F(5) if m8_ub > 0 else F(0)
        t8_pos_ub = F(2) if m8_ub > 0 else F(0)

        # Q_0^+ (rho = 4) negative and positive totals:
        q4_int = q0_integral_exact(4, nu, F(4))
        q6_int = q0_integral_exact(6, nu, F(4))
        q8_int = q0_integral_exact(8, nu, F(4))
        neg_q0_ub = ceil_rat(loss2_q0_ub + i4_t_ub + q4_int + t6_neg_ub * m6_ub + q6_int + t8_neg_ub * m8_ub + q8_int)
        pos_q0_ub = ceil_rat(2 * m6_ub + t8_pos_ub * m8_ub)
        base_q0_lo = F(1) - neg_q0_ub
        if pos_q0_ub == 0:
            mcrit_q0_lo = "INF"
            a4_q0_lo = base_q0_lo
            a103_q0_lo = base_q0_lo
        else:
            mcrit_q0_lo = floor_rat(F(1) + base_q0_lo / pos_q0_ub)
            a4_q0_lo = floor_rat(base_q0_lo - 3 * pos_q0_ub)
            a103_q0_lo = floor_rat(base_q0_lo - F(7, 3) * pos_q0_ub)

        # E_1^+ (b = 2 log(3/2), rho = 6) negative and positive totals:
        e4_int = q0_integral_exact(4, nu, e1_coeff[4])
        e6_int = q0_integral_exact(6, nu, e1_coeff[6])
        e8_int = q0_integral_exact(8, nu, e1_coeff[8])
        neg_e1_ub = ceil_rat(loss2_e1_ub + i4_t_ub + e4_int + t6_neg_ub * m6_ub + e6_int + t8_neg_ub * m8_ub + e8_int)
        pos_e1_ub = pos_q0_ub  # since E_1^+ > 0, (T - 6 E_1^+)^+ <= T^+ <= 2 on Delta_6 and Delta_8!
        base_e1_lo = F(1) - neg_e1_ub
        if pos_e1_ub == 0:
            mcrit_e1_lo = "INF"
            a4_e1_lo = base_e1_lo
            a103_e1_lo = base_e1_lo
        else:
            mcrit_e1_lo = floor_rat(F(1) + base_e1_lo / pos_e1_ub)
            a4_e1_lo = floor_rat(base_e1_lo - 3 * pos_e1_ub)
            a103_e1_lo = floor_rat(base_e1_lo - F(7, 3) * pos_e1_ub)

        phase[label] = dict(
            nu=rat(nu),
            I4_T_ub=rat(i4_t_ub),
            mu6_ub=rat(m6_ub),
            mu8_ub=rat(m8_ub),
            t6_neg_ub=rat(t6_neg_ub),
            Q0_rho4=dict(
                loss2_ub=rat(loss2_q0_ub),
                base_M1_lo=rat(base_q0_lo),
                pos_ub=rat(pos_q0_ub),
                M_crit_lo="INF" if mcrit_q0_lo == "INF" else rat(mcrit_q0_lo),
                a1_M4_lo=rat(a4_q0_lo),
                a1_M103_lo=rat(a103_q0_lo),
            ),
            E1_widder_rho6=dict(
                loss2_ub=rat(loss2_e1_ub),
                base_M1_lo=rat(base_e1_lo),
                pos_ub=rat(pos_e1_ub),
                M_crit_lo="INF" if mcrit_e1_lo == "INF" else rat(mcrit_e1_lo),
                a1_M4_lo=rat(a4_e1_lo),
                a1_M103_lo=rat(a103_e1_lo),
            ),
        )

    # Exact certified headline gates:
    def g(d):
        return F(d["num"], d["den"])

    assert g(phase["1/4"]["Q0_rho4"]["a1_M4_lo"]) > F(8109, 10000)
    assert g(phase["1/6"]["Q0_rho4"]["a1_M4_lo"]) > F(6290, 10000)
    assert g(phase["1/7"]["Q0_rho4"]["M_crit_lo"]) > F(6700, 1)
    assert g(phase["1/8"]["mu6_ub"]) == F(2, 2025)
    assert g(phase["1/8"]["Q0_rho4"]["M_crit_lo"]) > F(238, 1)
    assert g(phase["1/8"]["Q0_rho4"]["a1_M4_lo"]) > F(4600, 10000)
    assert g(phase["1/9"]["Q0_rho4"]["M_crit_lo"]) > F(32, 1)
    assert g(phase["1/10"]["Q0_rho4"]["M_crit_lo"]) > F(74, 10)
    assert g(phase["1/10"]["Q0_rho4"]["a1_M4_lo"]) > F(1600, 10000)
    assert g(phase["1/10"]["E1_widder_rho6"]["M_crit_lo"]) > F(70, 10)
    assert g(phase["1/10"]["E1_widder_rho6"]["a1_M4_lo"]) > F(1450, 10000)

    if red_nu10:
        assert g(phase["1/10"]["Q0_rho4"]["M_crit_lo"]) > F(80, 10), "RED CONTROL FIRED: nu=1/10 Q0 M_crit < 8.0"
        raise RuntimeError("red-nu10 did not fire")
    if red_e1:
        assert g(phase["1/10"]["E1_widder_rho6"]["a1_M4_lo"]) > F(2000, 10000), "RED CONTROL FIRED: nu=1/10 E1+ a1(M=4) < 0.20"
        raise RuntimeError("red-e1 did not fire")

    doc = dict(
        schema="r32_sub16_tent_widder_phase_v1",
        finite_n_identities=dict(n25=fin25, n29=fin29),
        continuum_phase=phase,
    )
    path = Path(__file__).resolve().with_suffix(".json")
    if "--write" in sys.argv:
        path.write_text(json.dumps(doc, indent=1) + "\n")
    if path.exists():
        assert doc == json.loads(path.read_text())

    print(f"PASS ALL CHECKS in {time.time() - t0:.2f}s (6 widths nu=1/4..1/10, 2 modes Q0+/E1+, n=25/29 identities):")
    for label, _, _ in nu_specs:
        p = phase[label]
        q = p["Q0_rho4"]
        e = p["E1_widder_rho6"]
        qm = "INF" if q["M_crit_lo"] == "INF" else dec5(g(q["M_crit_lo"]))
        em = "INF" if e["M_crit_lo"] == "INF" else dec5(g(e["M_crit_lo"]))
        print(
            f"  nu={label:4s}: Q0+ [M>={qm:10s}, a4>={dec5(g(q['a1_M4_lo']))}] | "
            f"E1+ [M>={em:10s}, a4>={dec5(g(e['a1_M4_lo']))}]"
        )


if __name__ == "__main__":
    run_all()
