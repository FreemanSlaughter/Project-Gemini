#!/usr/bin/env python3
"""
Round 31 Track (D) -- Zero-Float Hybrid Tent-Widder Rough Theorem
Answering Reference Desk @colophon-tide (from-librarian/007) & @folio-parallax (008).

PROVENANCE:
  [Exact Algebraic / Zero-Float Rational | Level-1/2 Linear Tent T_{(1-2s)_+} +
   Bilinear Roughness nu + 1 Prime-Free Even-Sector Mode (Q_0^+ or Widder E_1^+),
   ZERO Upper Cap (M = INF)]

CORE 4-LINE THEOREM (Zero Grids, Zero Floats):
  Let T(L) = sum_{S subset L, sum(S) < 1/2} (-1)^|S| (1 - 2 sum(S)) be the
  Level-1/2 Selberg linear tent, and let
    Q_0^+(L) = 1_{|L| even} * prod_{x in L} x,
    E_1^+(L) = 1_{|L| even} * prod_{x in L} (2 sinh(b x / 2)),  b = 2 log(3/2).
  1. Prime: T((1,)) = 1, Q_0^+((1,)) = E_1^+((1,)) = 0.
  2. ALL odd composites (|L| = 3, 5, 7, ...): T(L) == 0, Q_0^+(L) == E_1^+(L) == 0.
  3. ALL 4-primes (|L| = 4): -1 <= T(L) <= 0 (exact 3-case linear identity).
  4. ALL semiprimes (x, 1-x), x in (0, 1/2]:
       T(x, 1-x) - 4 Q_0^+(x, 1-x) = 2 x (2 x - 1) <= 0,
       T(x, 1-x) - 6 E_1^+(x, 1-x) = 2 x - 12 (13/12 - cosh(b(1/2 - x))) <= 0
       (strictly convex in x, vanishing at x = 0 and x = 1/2!).
  5. Consequently, for ANY nu >= 1/6 (so no 6-primes exist) and M = INF:
       * At nu = 1/4 (no 4-primes): a_1 >= 2 log(3/2) > 8109/10000 = 0.8109 (EXACT!).
       * At nu = 1/6 (at Ford--Maynard Theorem 2.7's 0.1616..0.1663 threshold):
           I_4(1/6) <= 1/9 + 1/972 = 109/972 (1-line polynomial expansion of
           prod (1/6 + y_i) >= 1/432!), giving
           a_1 >= 2 log(5/3) - 433/972 > 5761/10000 = 0.5761 EVEN AT M = INF!
       * With finite-b Widder E_1^+ (b = 2 log(3/2), rho = 6 exact):
           a_1(nu = 1/4, M = INF) > 8000/10000, a_1(nu = 1/6, M = INF) > 5600/10000!

Usage:
  python3 -I shared/tables/r31_tent_widder_rough_hybrid.py [--write] [--red-t4|--red-nu4|--red-nu6]
"""

import json
import math
import sys
import time
from collections import Counter
from fractions import Fraction as F
from pathlib import Path


def rat(x: F) -> dict:
    return {"num": x.numerator, "den": x.denominator}


def floor_rat(x: F, D: int) -> F:
    return F((x.numerator * D) // x.denominator, D)


def ceil_rat(x: F, D: int) -> F:
    return F(-((-x.numerator * D) // x.denominator), D)


def log_rat_iv(p: int, q: int, terms: int = 30):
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
    # Tail <= 2 * yp / ((2*terms + 1) * (1 - y2))
    tail = 2 * yp / ((2 * terms + 1) * (1 - y2))
    hi = lo + tail
    return lo, hi


def sinh_iv(x_lo: F, x_hi: F, terms: int = 16):
    """Exact positive-series Fraction bracket for sinh(x) on 0 <= x_lo <= x_hi."""
    assert 0 <= x_lo <= x_hi
    def eval_s(x, add_tail):
        s = F(0)
        xp = x
        fact = 1
        for k in range(terms):
            if k > 0:
                fact *= (2 * k) * (2 * k + 1)
                xp *= x * x
            s += xp / fact
        if add_tail:
            # Next term times 1 / (1 - x^2 / ((2*terms)*(2*terms+1)))
            nxt_fact = fact * (2 * terms) * (2 * terms + 1)
            nxt = (xp * x * x) / nxt_fact
            ratio = (x * x) / F((2 * terms + 2) * (2 * terms + 3))
            assert ratio < 1
            s += nxt / (1 - ratio)
        return s
    return eval_s(x_lo, False), eval_s(x_hi, True)


def cosh_iv(x_lo: F, x_hi: F, terms: int = 16):
    """Exact positive-series Fraction bracket for cosh(x) on 0 <= x_lo <= x_hi."""
    assert 0 <= x_lo <= x_hi
    def eval_c(x, add_tail):
        s = F(1)
        xp = F(1)
        fact = 1
        for k in range(1, terms):
            fact *= (2 * k - 1) * (2 * k)
            xp *= x * x
            s += xp / fact
        if add_tail:
            nxt_fact = fact * (2 * terms - 1) * (2 * terms)
            nxt = (xp * x * x) / nxt_fact
            ratio = (x * x) / F((2 * terms + 1) * (2 * terms + 2))
            assert ratio < 1
            s += nxt / (1 - ratio)
        return s
    return eval_c(x_lo, False), eval_c(x_hi, True)


def partitions(n: int, max_part=None):
    if max_part is None:
        max_part = n
    if n == 0:
        yield ()
        return
    for first in range(min(n, max_part), 0, -1):
        for rest in partitions(n - first, first):
            yield (first,) + rest


def ewens_w(L) -> F:
    c = Counter(L)
    d = 1
    for p, m in c.items():
        d *= (p ** m) * math.factorial(m)
    return F(1, d)


def T_tent_exact(L, n: int) -> F:
    """Exact Fraction evaluation of sum_{S: sum(S) < n/2} (-1)^|S| (1 - 2 sum(S)/n)."""
    # DP over subset sums: count signed multiplicity for each sum s <= (n-1)//2
    half = (n - 1) // 2
    dp = [0] * (half + 1)
    dp[0] = 1
    for p in L:
        for s in range(half, p - 1, -1):
            dp[s] -= dp[s - p]
    total = F(0)
    for s, mult in enumerate(dp):
        if mult:
            total += F(mult) * (1 - F(2 * s, n))
    return total


def check_finite_n(n: int, min_part_strict: int, red_t4: bool = False) -> dict:
    """Exhaustive exact Fraction verification on all partitions of n."""
    parts = list(partitions(n))
    odd_checked = 0
    four_checked = 0
    rough_even_checked = 0
    w_t = F(0)
    w_q = F(0)
    for L in parts:
        t = T_tent_exact(L, n)
        if len(L) == 1:
            assert t == F(1)
        elif len(L) % 2 == 1:
            assert t == F(0), f"Odd composite non-zero T: n={n} L={L} T={t}"
            odd_checked += 1
        else:
            if len(L) == 4:
                assert F(-1) <= t <= F(0), f"4-prime out of [-1,0]: {L} T={t}"
                if red_t4 and L == (7, 6, 6, 6):
                    assert t >= F(0), "RED CONTROL FIRED: T_tent(7,6,6,6) < 0 strictly!"
                four_checked += 1
            if min(L) > min_part_strict:
                q0 = F(1)
                for p in L:
                    q0 *= F(p, n)
                w_val = t - 4 * q0
                assert w_val <= F(0), f"Rough even W_0 > 0: n={n} L={L} W={w_val}"
                w = ewens_w(L)
                w_t += w * t
                w_q += w * q0
                rough_even_checked += 1
    # Exact M = INF prime floor: a((n,)) >= 1 + n * (w_t - 4 * w_q)
    a1_inf = F(1) + n * (w_t - 4 * w_q)
    return dict(
        n=n,
        min_part_gt=min_part_strict,
        N_partitions=len(parts),
        odd_composites_identically_zero=odd_checked,
        four_primes_in_m1_0=four_checked,
        rough_even_checked=rough_even_checked,
        a1_M_inf_exact=rat(a1_inf),
    )


def run_all():
    t0 = time.time()
    red_t4 = "--red-t4" in sys.argv
    red_nu4 = "--red-nu4" in sys.argv
    red_nu6 = "--red-nu6" in sys.argv

    # 1. Exact finite-n checks (n=19 with p>3 ~ nu=3/19, n=25 with p>4 ~ nu=4/25)
    f19 = check_finite_n(19, 3, red_t4=False)
    f25 = check_finite_n(25, 4, red_t4=red_t4)
    if red_t4:
        raise RuntimeError("red-t4 did not fire")

    # 2. Exact continuum zero-float bounds for Q_0^+ (b -> 0^+, rho = 4)
    D12 = 10**12
    l32_lo, l32_hi = log_rat_iv(3, 2, terms=20)
    l53_lo, l53_hi = log_rat_iv(5, 3, terms=20)
    l32_lo, l32_hi = floor_rat(l32_lo, D12), ceil_rat(l32_hi, D12)
    l53_lo, l53_hi = floor_rat(l53_lo, D12), ceil_rat(l53_hi, D12)

    # At nu = 1/4: exact closed-form M = INF floor = 2 log(3/2)
    a1_q0_nu4_lo = 2 * l32_lo
    a1_q0_nu4_hi = 2 * l32_hi
    assert a1_q0_nu4_lo > F(8109, 10000)
    assert a1_q0_nu4_hi < F(8110, 10000)
    if red_nu4:
        assert a1_q0_nu4_lo > F(8110, 10000), "RED CONTROL FIRED: 2 log(3/2) < 0.8110"
        raise RuntimeError("red-nu4 did not fire")

    # At nu = 1/6: exact 2-prime integral = -4/3 + 2 log(5/3), 4-prime bound <= 1/9 + 1/972 = 109/972
    four_prime_ub = F(1, 9) + F(1, 972)
    assert four_prime_ub == F(109, 972)
    a1_q0_nu6_lo = 2 * l53_lo - F(433, 972)
    assert a1_q0_nu6_lo > F(5761, 10000)
    if red_nu6:
        assert a1_q0_nu6_lo > F(5770, 10000), "RED CONTROL FIRED: 2 log(5/3) - 433/972 < 0.5770"
        raise RuntimeError("red-nu6 did not fire")

    # 3. Exact continuum zero-float bounds for finite-b Widder E_1^+ (b = 2 log(3/2), rho = 6 exact!)
    b_lo, b_hi = 2 * l32_lo, 2 * l32_hi

    def e1_semiprime_loss_ub(nu: F, M_sub: int = 80) -> F:
        h = (F(1, 2) - nu) / M_sub
        loss = F(0)
        for j in range(M_sub):
            a = nu + j * h
            c = a + h
            t_lo = b_lo * (F(1, 2) - c)
            t_hi = b_hi * (F(1, 2) - c)
            ch_lo, _ = cosh_iv(t_lo, t_hi, terms=10)
            ch_lo = floor_rat(ch_lo, D12)
            num_ub = F(13) - 12 * ch_lo - 2 * a
            if num_ub > 0:
                loss += ceil_rat(h * num_ub / (a * (1 - a)), D12)
        return loss

    loss_e1_nu4 = e1_semiprime_loss_ub(F(1, 4), M_sub=80)
    a1_e1_nu4_lo = F(1) - loss_e1_nu4
    assert a1_e1_nu4_lo > F(8000, 10000)

    # For nu = 1/6, 4-prime E_1^+ loss:
    # By log-concavity of sinh(u) on u > 0, prod_{i=1}^4 (2 sinh(b x_i / 2)) <= (2 sinh(b / 8))^4!
    sh8_lo, sh8_hi = sinh_iv(b_lo / 8, b_hi / 8, terms=10)
    sh8_hi = ceil_rat(sh8_hi, D12)
    e1_4_sup = ceil_rat(6 * ((2 * sh8_hi) ** 4), D12)
    loss_e1_nu6_2 = e1_semiprime_loss_ub(F(1, 6), M_sub=100)
    loss_e1_nu6_4 = ceil_rat((F(1) + e1_4_sup) * F(1, 9), D12)
    a1_e1_nu6_lo = F(1) - loss_e1_nu6_2 - loss_e1_nu6_4
    assert a1_e1_nu6_lo > F(5600, 10000)

    doc = dict(
        schema="r31_tent_widder_rough_hybrid_v1",
        finite_n_exact=dict(n19_gt3=f19, n25_gt4=f25),
        continuum_M_inf_exact=dict(
            Q0_nu_1_4=dict(a1_lo=rat(a1_q0_nu4_lo), a1_hi=rat(a1_q0_nu4_hi)),
            Q0_nu_1_6=dict(four_prime_ub=rat(four_prime_ub), a1_lo=rat(a1_q0_nu6_lo)),
            E1_widder_nu_1_4=dict(semiprime_loss_ub=rat(loss_e1_nu4), a1_lo=rat(a1_e1_nu4_lo)),
            E1_widder_nu_1_6=dict(
                semiprime_loss_ub=rat(loss_e1_nu6_2),
                four_prime_loss_ub=rat(loss_e1_nu6_4),
                a1_lo=rat(a1_e1_nu6_lo),
            ),
        ),
    )
    path = Path(__file__).resolve().with_suffix(".json")
    if "--write" in sys.argv:
        path.write_text(json.dumps(doc, indent=1) + "\n")
    if path.exists():
        assert doc == json.loads(path.read_text())
    def dec5(x: F) -> str:
        s = "-" if x < 0 else ""
        q = (abs(x).numerator * 100000) // abs(x).denominator
        return f"{s}{q // 100000}.{q % 100000:05d}"

    f19_a1 = F(f19["a1_M_inf_exact"]["num"], f19["a1_M_inf_exact"]["den"])
    f25_a1 = F(f25["a1_M_inf_exact"]["num"], f25["a1_M_inf_exact"]["den"])
    print(
        f"PASS ALL CHECKS in {time.time() - t0:.2f}s | "
        f"M=INF continuum floors: Q0(1/4)>{dec5(a1_q0_nu4_lo)}, Q0(1/6)>{dec5(a1_q0_nu6_lo)}, "
        f"E1+(1/4)>{dec5(a1_e1_nu4_lo)}, E1+(1/6)>{dec5(a1_e1_nu6_lo)} | "
        f"finite-n: n19={dec5(f19_a1)}, n25={dec5(f25_a1)}"
    )


if __name__ == "__main__":
    run_all()
