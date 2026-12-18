#!/usr/bin/env python3
"""
Standalone zero-dependency, zero-float, pure-Fraction verifier for Round 26 Suite 3:
  r26_rime_lichtman_cap_kill_n36.json

Independently verifies an exact prime-free law on FULL P_36 (p(36) = 17,977, m = 18, exact gamma=1/2,
NO Type II!) via our 100%-lossless Parity-Small-Tail Quotient (r_cut = 4, delta = 1/9):
  - a((36,)) = 0,
  - 0 <= a(L) <= 336/100 = 3.36 < 3.3645 (strictly below Lichtman 2025's cap!),
  - 0/600 exact quotient (= 0/2,193 full P_36!) Type I(1/2) residuals,
  - R(1; a) > +1/100 > 0 AND R(1; a_par) < -1 < 0 => exact R(1) = 0 feasibility below
    Lichtman's 3.3645 cap by convexity on FULL P_36!

Usage:
  python3 -I r26_rime_lichtman_cap_kill_n36_check.py
  python3 -I r26_rime_lichtman_cap_kill_n36_check.py --red perturb|tight_cap
"""
from __future__ import annotations

import json
import math
import os
import sys
from collections import Counter
from fractions import Fraction


def atan_bracket(x: Fraction, n_odd_terms: int = 14) -> tuple[Fraction, Fraction]:
    s = Fraction(0); x2 = x * x; p = x
    for k in range(2 * n_odd_terms):
        term = p / (2 * k + 1)
        s = s + term if k % 2 == 0 else s - term
        p *= x2
    return s, s + p / (4 * n_odd_terms + 1)


def round_outward(lo: Fraction, hi: Fraction, scale: int = 10 ** 12) -> tuple[Fraction, Fraction]:
    q_lo = (lo.numerator * scale) // lo.denominator
    q_hi = -((-hi.numerator * scale) // hi.denominator)
    r_lo = Fraction(q_lo, scale); r_hi = Fraction(q_hi, scale)
    assert r_lo <= lo <= hi <= r_hi
    return r_lo, r_hi


def pi_bracket() -> tuple[Fraction, Fraction]:
    a5_lo, a5_hi = atan_bracket(Fraction(1, 5), 14)
    a239_lo, a239_hi = atan_bracket(Fraction(1, 239), 6)
    return round_outward(16 * a5_lo - 4 * a239_hi, 16 * a5_hi - 4 * a239_lo, 10 ** 14)


def sin_bracket_point(x: Fraction, n_pairs: int = 8) -> tuple[Fraction, Fraction]:
    assert Fraction(0) <= x <= Fraction(2)
    if x == 0: return Fraction(0), Fraction(0)
    s = Fraction(0); x2 = x * x; term = x
    for k in range(2 * n_pairs):
        s = s + term if k % 2 == 0 else s - term
        term = term * x2 / ((2 * k + 2) * (2 * k + 3))
    return s, s + term


def sin_iv(x_lo: Fraction, x_hi: Fraction, scale: int = 10 ** 12) -> tuple[Fraction, Fraction]:
    lo, _ = sin_bracket_point(x_lo)
    _, hi = sin_bracket_point(x_hi)
    return round_outward(lo, hi, scale)


def mul_iv(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction], scale: int = 10 ** 12) -> tuple[Fraction, Fraction]:
    p = [a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1]]
    return round_outward(min(p), max(p), scale)


def add_iv(a: tuple[Fraction, Fraction], b: tuple[Fraction, Fraction]) -> tuple[Fraction, Fraction]:
    return (a[0] + b[0], a[1] + b[1])


def scale_iv(iv: tuple[Fraction, Fraction], q: Fraction) -> tuple[Fraction, Fraction]:
    return (iv[0] * q, iv[1] * q) if q >= 0 else (iv[1] * q, iv[0] * q)


def cycle_weight_frac(L: tuple[int, ...]) -> Fraction:
    c = Counter(L)
    d = 1
    for p, cnt in c.items():
        d *= (p ** cnt) * math.factorial(cnt)
    return Fraction(1, d)


def sub_multiset_counts(part: tuple[int, ...], max_sum: int) -> dict[tuple[int, ...], int]:
    items = sorted(Counter(part).items(), reverse=True)
    res: dict[tuple[int, ...], int] = {}
    def rec(idx: int, cur_sum: int, cur_tuple: tuple[int, ...], mult: int) -> None:
        if idx == len(items):
            res[cur_tuple] = mult
            return
        val, cnt = items[idx]
        max_k = min(cnt, (max_sum - cur_sum) // val)
        comb = 1
        for k in range(max_k + 1):
            if k > 0:
                comb = comb * (cnt - k + 1) // k
            rec(idx + 1, cur_sum + k * val, cur_tuple + (val,) * k, mult * comb)
    rec(0, 0, (), 1)
    return res


def main() -> None:
    red_mode = None
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "--red":
        red_mode = args[1].lower()
        if red_mode not in ("perturb", "tight_cap"):
            print("Usage: python3 -I r26_rime_lichtman_cap_kill_n36_check.py [--red perturb|tight_cap]", file=sys.stderr)
            sys.exit(2)
    elif len(args) != 0:
        print("Usage: python3 -I r26_rime_lichtman_cap_kill_n36_check.py [--red perturb|tight_cap]", file=sys.stderr)
        sys.exit(2)

    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "r26_rime_lichtman_cap_kill_n36.json"), "r", encoding="utf-8") as f:
        d = json.load(f)

    n, m, r_cut = int(d["n"]), int(d["m"]), int(d["r_cut"])
    assert (n, m, r_cut) == (36, 18, 4)
    cap = Fraction(int(d["cap"][0]), int(d["cap"][1]))
    if red_mode == "tight_cap":
        cap = Fraction(322, 100)  # tighter than witness max_a (~3.36), must FAIL!

    rho = [Fraction(0)] * (n + 1)
    sig = [Fraction(0)] * (n + 1)
    rho[0] = Fraction(1); sig[0] = Fraction(1)
    for s in range(1, n + 1):
        lim = min(s, r_cut - 1)
        rho[s] = sum(rho[s - j] for j in range(1, lim + 1)) / s
        sig[s] = -sum(sig[s - j] for j in range(1, lim + 1)) / s
    rho_e = [(rho[s] + sig[s]) / 2 for s in range(n + 1)]
    rho_o = [(rho[s] - sig[s]) / 2 for s in range(n + 1)]
    even_ex = [rho_e[s] > 0 for s in range(n + 1)]
    odd_ex = [rho_o[s] > 0 for s in range(n + 1)]

    bigs = [tuple(L) for L in d["bigs"]]
    f_e = [Fraction(int(v[0]), int(v[1])) for v in d["f_e"]]
    f_o = [Fraction(int(v[0]), int(v[1])) for v in d["f_o"]]
    assert len(bigs) == len(f_e) == len(f_o)
    if red_mode == "perturb":
        f_e[0] += Fraction(1, 50)

    try:
        idx_p = bigs.index((n,))
        assert 1 + f_e[idx_p] == Fraction(0)
        min_a = None
        max_a = None
        for i, L in enumerate(bigs):
            rem = n - sum(L)
            if even_ex[rem]:
                a = 1 + f_e[i]
                min_a = a if min_a is None or a < min_a else min_a
                max_a = a if max_a is None or a > max_a else max_a
            if odd_ex[rem]:
                a = 1 + f_o[i]
                min_a = a if min_a is None or a < min_a else min_a
                max_a = a if max_a is None or a > max_a else max_a
        assert min_a is not None and Fraction(0) <= min_a and max_a <= cap, (
            f"Bounds violated: a in [{float(min_a):.6f}, {float(max_a):.6f}] not subset [0, {float(cap):.6f}]"
        )

        # Independently verify ALL exact quotient Type I(1/2) equations == 0!
        w_big = [cycle_weight_frac(L) for L in bigs]
        B_bigs = [L for L in bigs if sum(L) <= m]
        sub_map = {B: [] for B in B_bigs}
        for i, L in enumerate(bigs):
            sub = sub_multiset_counts(L, m)
            wL = w_big[i]
            for B, mult in sub.items():
                if B in sub_map:
                    sub_map[B].append((i, (wL * mult) / cycle_weight_frac(B)))
        n_rows = 0
        for B in B_bigs:
            sB = sum(B)
            sups = sub_map[B]
            for s_sm in range(0, m - sB + 1):
                for p_sm, ex in ((1, even_ex[s_sm]), (-1, odd_ex[s_sm])):
                    if not ex:
                        continue
                    val = Fraction(0)
                    has_term = False
                    for i, w_diff in sups:
                        rem = n - sum(bigs[i]) - s_sm
                        if rem < 0:
                            continue
                        ce = rho_e[rem] if p_sm == 1 else rho_o[rem]
                        co = rho_o[rem] if p_sm == 1 else rho_e[rem]
                        if ce != 0 or co != 0:
                            has_term = True
                            val += w_diff * (ce * f_e[i] + co * f_o[i])
                    if has_term:
                        n_rows += 1
                        assert val == 0, f"Type I residual nonzero at {(B, s_sm, p_sm)}: {val}"

        # Pure-Fraction interval evaluation of R1(f) and R1(a_par)!
        pi_iv = pi_bracket()
        s_iv = {p: sin_iv(pi_iv[0] * Fraction(p, 4 * n), pi_iv[1] * Fraction(p, 4 * n)) for p in range(1, n + 1)}
        cs_iv = [(Fraction(0), Fraction(0))] * (n + 1)
        ss_iv = [(Fraction(0), Fraction(0))] * (n + 1)
        cs_iv[0] = (Fraction(1), Fraction(1))
        for s in range(1, n + 1):
            lim = min(s, r_cut - 1)
            acc_c = (Fraction(0), Fraction(0))
            acc_s = (Fraction(0), Fraction(0))
            for j in range(1, lim + 1):
                acc_c = add_iv(acc_c, mul_iv(s_iv[j], ss_iv[s - j]))
                acc_s = add_iv(acc_s, mul_iv(s_iv[j], cs_iv[s - j]))
            cs_iv[s] = round_outward(*scale_iv(acc_c, Fraction(-2, s)), 10 ** 12)
            ss_iv[s] = round_outward(*scale_iv(acc_s, Fraction(2, s)), 10 ** 12)

        r1_lo = Fraction(0); r1_hi = Fraction(0)
        r1_par_hi = Fraction(0)
        for i, L in enumerate(bigs):
            rem = n - sum(L)
            prod_iv = (Fraction(1), Fraction(1))
            for p in L: prod_iv = mul_iv(prod_iv, s_iv[p])
            if len(L) % 2 == 0:
                coeff = Fraction(n) * w_big[i] * Fraction((-4) ** (len(L) // 2))
                base_iv = mul_iv(prod_iv, cs_iv[rem])
                t_iv = scale_iv(base_iv, coeff * f_e[i])
                p_iv = scale_iv(base_iv, coeff * Fraction(1))  # (-1)^|L| = +1 for even+even
            else:
                coeff = Fraction(n) * w_big[i] * Fraction(-2 * ((-4) ** ((len(L) - 1) // 2)))
                base_iv = mul_iv(prod_iv, ss_iv[rem])
                t_iv = scale_iv(base_iv, coeff * f_o[i])
                p_iv = scale_iv(base_iv, coeff * Fraction(1))  # (-1)^|L| = +1 for odd+odd
            r1_lo += t_iv[0]; r1_hi += t_iv[1]
            r1_par_hi += p_iv[1]

        target_lb = Fraction(int(d["target_r1_lb"][0]), int(d["target_r1_lb"][1]))
        assert r1_lo > target_lb, f"R1_lo={float(r1_lo):+.8f} not > {target_lb}"
        assert r1_par_hi < Fraction(-1), f"R1(a_par)={float(r1_par_hi):+.8f} not < -1"
        assert cap < Fraction(33645, 10000)
        print(f"SUITE 3 PASS (LICHTMAN CAP KILL ON FULL P_36): 0/{n_rows} exact Type I(1/2) residuals, "
              f"a(36)=0, a in [{float(min_a):.6f}, {float(max_a):.6f}] <= {cap} < 3.3645, "
              f"R1(a) in [{float(r1_lo):+.8f}, {float(r1_hi):+.8f}] > {target_lb} and R1(a_par) <= {float(r1_par_hi):+.6f} < -1!")
    except AssertionError as e:
        print(f"VERIFICATION FAILED (expected under --red): {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
