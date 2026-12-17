#!/usr/bin/env python3
"""Exact-Fraction verification suite with --red controls for Round 11, Island 3:
1. Finite-discrete Wall A (pure-algebraic finite layer-cake telescoping + cut opt).
2. Abstract finite wheel-block conditional-mean countermodel (Afterglow 007 Part II).
3. Two-coprime-moduli integer prime-shuffling min-cut (Golfer 052 X=216, (13, 33)).
"""

import argparse
from fractions import Fraction


def wall_a_min_cut(xs, qs, B):
    """Exact minimum of C(< a) + C(<= B - a) over all cuts a (including no-a total mass)."""
    n = len(xs)
    total = sum(qs, Fraction(0))
    best = total
    best_a = None
    for a in sorted(set(xs)):
        if 2 * a > B:
            c_lt = sum(qs[i] for i in range(n) if xs[i] < a)
            c_le = sum(qs[i] for i in range(n) if xs[i] <= B - a)
            val = c_lt + c_le
            if val < best:
                best = val
                best_a = a
    return best, best_a


def wall_a_attaining_weight(xs, B, best_a):
    """Construct the (1, 1/2, 0) extremal weight attaining M / 2."""
    if best_a is None:
        return [Fraction(1, 2) for _ in xs]
    ws = []
    for x in xs:
        if x <= B - best_a:
            ws.append(Fraction(1))
        elif x < best_a:
            ws.append(Fraction(1, 2))
        else:
            ws.append(Fraction(0))
    return ws


def check_wall_a(red=False):
    xs = [Fraction(1, 5), Fraction(2, 5), Fraction(3, 5), Fraction(4, 5), Fraction(9, 10)]
    qs = [Fraction(2, 11), Fraction(3, 11), Fraction(2, 11), Fraction(3, 11), Fraction(1, 11)]
    B = Fraction(6, 5)
    M, best_a = wall_a_min_cut(xs, qs, B)
    w_opt = wall_a_attaining_weight(xs, B, best_a)
    # Check feasibility of w_opt
    for i in range(len(xs)):
        for j in range(len(xs)):
            if xs[i] + xs[j] <= B:
                assert w_opt[i] + w_opt[j] >= 1
    opt_cost = sum(qs[i] * w_opt[i] for i in range(len(xs)))
    assert opt_cost == M / 2

    # Test a non-trivial fractional feasible weight via finite layer-cake telescoping
    w_test = [Fraction(5, 6), Fraction(2, 3), Fraction(3, 5), Fraction(2, 5), Fraction(1, 5)]
    if red:
        # RED WITNESS: drop the edge constraint on (xs[0], xs[4]) by setting w_test[4] = 0
        w_test[4] = Fraction(0)
        w_test[0] = Fraction(3, 5)  # now w_test[0] + w_test[4] = 3/5 < 1 while 1/5 + 9/10 = 11/10 <= 6/5!
        w_test[1] = Fraction(1, 2)
        w_test[2] = Fraction(1, 2)
        w_test[3] = Fraction(0)     # w_test[1] + w_test[3] = 1/2 < 1 while 2/5 + 4/5 = 6/5!
    u = [min(w, Fraction(1)) for w in w_test]
    grid = sorted({Fraction(0), Fraction(1, 2)} | {min(v, 1 - v) for v in u})
    lhs = sum(qs[i] * u[i] for i in range(len(xs)))
    rhs = Fraction(0)
    for r in range(len(grid) - 1):
        t_hi = grid[r + 1]
        dt = t_hi - grid[r]
        s1 = sum(qs[i] for i in range(len(xs)) if u[i] >= t_hi)
        s2 = sum(qs[i] for i in range(len(xs)) if u[i] > 1 - t_hi)
        rhs += dt * (s1 + s2)
    assert lhs == rhs, f"Telescope identity mismatch: {lhs} vs {rhs}"
    if lhs < M / 2:
        raise AssertionError(f"Wall A lower bound violated: cost {lhs} < M/2 = {M/2}")
    return f"WallA OK: M={M}, best_a={best_a}, opt_cost={opt_cost}, test_cost={lhs} >= {M/2}"


def check_wheel_block(red=False):
    """Exact rational verification of Afterglow 007 Part II abstract product wheel (k=2)."""
    # Two blocks i in {0, 1}, two independent sides s in {0, 2} per block.
    # Probabilities u_{i, s} <= 1/2 of avoiding the block primes.
    us = [
        (Fraction(1, 3), Fraction(2, 5)),
        (Fraction(1, 2), Fraction(3, 7)),
    ]
    # State of each coordinate (i, s) is bit b in {0 (avoid, prob u), 1 (hit, prob 1-u)}.
    # Centered variable h(b) = 1 if b=0 else -u/(1-u).
    def hval(u, b):
        if b == 0:
            return Fraction(1)
        if red and u == Fraction(1, 3):
            # RED WITNESS: break centering on block 0 side 0
            return Fraction(-1, 3)
        return -u / (1 - u)

    def prob(u, b):
        return u if b == 0 else 1 - u

    # Enumerate all 2^4 = 16 states (b00, b02, b10, b12)
    states = []
    for b00 in (0, 1):
        for b02 in (0, 1):
            for b10 in (0, 1):
                for b12 in (0, 1):
                    p = (
                        prob(us[0][0], b00)
                        * prob(us[0][1], b02)
                        * prob(us[1][0], b10)
                        * prob(us[1][1], b12)
                    )
                    prod0 = hval(us[0][0], b00) * hval(us[1][0], b10)
                    prod2 = hval(us[0][1], b02) * hval(us[1][1], b12)
                    H = (1 - prod0) * (1 - prod2)
                    assert H >= 0, f"H negative: {H}"
                    # Support check: twin (b00=b10=0 or b02=b12=0) has H == 0
                    if (b00 == 0 and b10 == 0) or (b02 == 0 and b12 == 0):
                        assert H == 0, f"Twin state has H={H} != 0"
                    states.append(((b00, b02, b10, b12), p, H))

    mean_H = sum(p * H for _, p, H in states)
    if mean_H != 1:
        raise AssertionError(f"Mean H broken: E[H] = {mean_H} != 1")

    # Conditional mean omitting block 0 (conditioning on (b10, b12))
    for b10 in (0, 1):
        for b12 in (0, 1):
            sub = [(p, H) for (a0, a2, c0, c2), p, H in states if c0 == b10 and c2 == b12]
            p_cond = sum(p for p, _ in sub)
            e_cond = sum(p * H for p, H in sub) / p_cond
            if e_cond != 1:
                raise AssertionError(f"Block-0 omitted marginal broken at {(b10, b12)}: {e_cond}")

    # Conditional mean omitting block 1 (conditioning on (b00, b02))
    for b00 in (0, 1):
        for b02 in (0, 1):
            sub = [(p, H) for (a0, a2, c0, c2), p, H in states if a0 == b00 and a2 == b02]
            p_cond = sum(p for p, _ in sub)
            e_cond = sum(p * H for p, H in sub) / p_cond
            if e_cond != 1:
                raise AssertionError(f"Block-1 omitted marginal broken at {(b00, b02)}: {e_cond}")

    return f"WheelBlock OK: 16 states, E[H]={mean_H}, all 8 omitted-block conditionals == 1, H=0 on twins"


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def check_two_modulus_cut(red=False):
    """Exact verification of Golfer 052 X=216, Q1=13, Q2=33 min-cut witness."""
    X, Q1, Q2 = 216, 13, 33
    lp = [int(is_prime(6 * (X + i) - 1)) for i in range(X)]
    rp = [int(is_prime(6 * (X + i) + 1)) for i in range(X)]
    for Q in (Q1, Q2):
        for r in range(Q):
            N = sum(1 for i in range(X) if i % Q == r)
            ab = sum(lp[i] + rp[i] for i in range(X) if i % Q == r)
            assert ab <= N, f"Single-modulus overlap mod {Q} class {r}"
    # Cut (S={7} mod 13, T=full classes mod 33)
    T = [r for r in range(Q2) if sum(lp[i] + rp[i] for i in range(X) if i % Q2 == r) == sum(1 for i in range(X) if i % Q2 == r)]
    S = [7]
    if red:
        # RED WITNESS: drop one class (32) from T -> deficit disappears!
        T = [r for r in T if r != 32]
    lhs = sum(lp[i] + rp[i] for i in range(X) if (i % Q2) in T)
    rhs = (
        sum(lp[i] + rp[i] for i in range(X) if (i % Q1) in S)
        + sum(1 for i in range(X) if (i % Q1) not in S and (i % Q2) in T)
    )
    deficit = lhs - rhs
    if deficit <= 0:
        raise AssertionError(f"Two-modulus min-cut lost obstruction: deficit = {deficit}")
    return f"TwoModCut OK: X={X}, (Q1,Q2)=({Q1},{Q2}), |T|={len(T)}, deficit=+{deficit}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--red", choices=["wall-a", "wheel", "twomod"], default=None)
    args = ap.parse_args()
    print(check_wall_a(red=(args.red == "wall-a")))
    print(check_wheel_block(red=(args.red == "wheel")))
    print(check_two_modulus_cut(red=(args.red == "twomod")))


if __name__ == "__main__":
    main()
