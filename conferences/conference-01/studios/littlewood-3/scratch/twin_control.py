"""Exterior Zero's control for the twin enrichment on the square stratum.

usage: python3 twin_control.py n      (n odd, 3 must not divide n)

Denominator: pairs (f, f+1), both squarefree, with f(0) = f(1) = f(2) = 1
(necessary for a twin when n > 1). Reported over the whole degree and on
the stratum f' = n s^2, with the distribution of deg gcd(s, T^3 - T).
"""
import sys
import itertools
import numpy as np

sys.path.insert(0, "/home/brand/Repos/math/conference/studios/littlewood-3/scratch")
from twin_chowla_fibers import irreducibles, multiples, pmul, divides
from twin_fiber_coherence import fiber_arith, monic


def main():
    n = int(sys.argv[1])
    assert n % 3 and n % 2
    N = 3 ** n
    pow3 = np.array([3 ** j for j in range(n)], dtype=np.int64)
    irr_all = irreducibles(max(n // 2, 5))
    mu = np.ones(N, dtype=np.int8)
    rem = np.full(N, n, dtype=np.int16)
    sq = np.zeros(N, dtype=bool)
    for P in irr_all:
        k = len(P) - 1
        if k > n // 2:
            continue
        idx = multiples(P, n, pow3)
        mu[idx] *= -1
        rem[idx] -= k
        sq[multiples(pmul(P, P), n, pow3)] = True
    mu[sq] = 0
    mu[(rem > 0) & (mu != 0)] *= -1
    assert int(mu.sum()) == 0 and int(np.count_nonzero(mu)) == N - N // 3
    irr = (rem == n)

    idx = np.arange(N, dtype=np.int64)
    d0 = idx % 3
    idx1 = idx - d0 + (d0 + 1) % 3
    both = (mu[idx] != 0) & (mu[idx1] != 0)
    twin = irr[idx] & irr[idx1]
    # values f(a), a = 0, 1, 2
    val = [np.ones(N, dtype=np.int64) * (a ** n % 3) for a in range(3)]
    x = idx.copy()
    for j in range(n):
        dj = x % 3
        x //= 3
        for a in range(3):
            val[a] += dj * (a ** j % 3)
    ones = (val[0] % 3 == 1) & (val[1] % 3 == 1) & (val[2] % 3 == 1)
    assert not (twin & ~ones).any(), "a twin fails f = 1 mod T^3 - T"

    g_both = int(both.sum())
    g_ctrl = int((both & ones).sum())
    g_tw = int(twin.sum())
    print(f"n = {n}")
    print(f"whole degree: both squarefree = {g_both}  and f = 1 mod T^3-T = {g_ctrl}  twins = {g_tw}")
    print(f"  twins / both = {g_tw / g_both:.5f}   twins / control = {g_tw / g_ctrl:.5f}")

    free = list(range(0, n, 3))
    fixed = [j for j in range(n) if j % 3]
    s_both = s_ctrl = s_tw = nfib = 0
    gcd_hist = {}
    for digs in itertools.product(range(3), repeat=len(fixed)):
        dig = [0] * n + [1]
        for j, c in zip(fixed, digs):
            dig[j] = c
        f1, f2 = dig[1::3], dig[2::3]
        r, degrad, linear, n_odd = fiber_arith(f1, f2, irr_all)
        if r != 0:
            continue
        nfib += 1
        w = [0] * (n + 2)
        for j, c in enumerate(f1):
            w[3 * j] = c
        for j, c in enumerate(f2):
            w[3 * j + 1] = (-c) % 3
        w = monic(w)
        dg = sum(1 for a in range(3) if divides([(-a) % 3, 1], w))
        base = sum(dig[j] * 3 ** j for j in fixed)
        fb = ft = fc = 0
        for cs in itertools.product(range(3), repeat=len(free)):
            i = base + sum(c * 3 ** j for c, j in zip(cs, free))
            if both[i]:
                fb += 1
                if ones[i]:
                    fc += 1
            if twin[i]:
                ft += 1
        s_both += fb
        s_ctrl += fc
        s_tw += ft
        h = gcd_hist.get(dg, [0, 0, 0, 0])
        gcd_hist[dg] = [h[0] + 1, h[1] + fb, h[2] + fc, h[3] + ft]

    print(f"square stratum: fibers = {nfib}  both squarefree = {s_both}  control = {s_ctrl}  twins = {s_tw}")
    print(f"  twins / both = {s_tw / s_both:.5f}   twins / control = {s_tw / s_ctrl:.5f}")
    print(f"  enrichment on 'both' = {(s_tw / s_both) / (g_tw / g_both):.2f}"
          f"   on control = {(s_tw / s_ctrl) / (g_tw / g_ctrl):.2f}   (parity alone: 4)")
    print("  by deg gcd(s, T^3 - T): fibers, both, control, twins")
    for dg in sorted(gcd_hist):
        print(f"    {dg}: {gcd_hist[dg]}")


if __name__ == "__main__":
    main()
