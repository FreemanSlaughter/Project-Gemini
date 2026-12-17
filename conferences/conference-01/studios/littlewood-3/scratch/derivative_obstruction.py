"""Swan-type test on the bottom stratum of derivative fibers over F_3.

usage: python3 derivative_obstruction.py n      (3 must not divide n)

n odd:  fibers with f' a square (r = 0). Prediction for squarefree f:
        mu(f) = -(-1)^((n-1)/2) * chi_3(n).
n even: fibers with f' = c (T - a) s^2 (r = 1). Prediction:
        mu(f) = (-1)^(n/2) * chi_3(f(a)), so f, f+1 are never both prime.
"""
import sys
import itertools
import numpy as np

sys.path.insert(0, "/home/brand/Repos/math/conference/studios/littlewood-3/scratch")
from twin_chowla_fibers import irreducibles, multiples, pmul, trim, divides
from twin_fiber_coherence import fiber_arith, pdiv, monic

CHI = {0: 0, 1: 1, 2: -1}


def main():
    n = int(sys.argv[1])
    assert n % 3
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

    free = list(range(0, n, 3))
    target_r = 0 if n % 2 else 1
    nfib = 0
    tally = {-1: 0, 0: 0, 1: 0}
    primes = twins = mismatch = checked = 0
    # fiber keys: digits at exponents 1, 2 mod 3
    fixed = [j for j in range(n) if j % 3]
    for digs in itertools.product(range(3), repeat=len(fixed)):
        dig = [0] * n + [1]
        for j, c in zip(fixed, digs):
            dig[j] = c
        f1, f2 = dig[1::3], dig[2::3]
        r, degrad, linear, n_odd = fiber_arith(f1, f2, irr_all)
        if r != target_r:
            continue
        nfib += 1
        a = None
        if target_r == 1:
            w = [0] * (n + 2)
            for j, c in enumerate(f1):
                w[3 * j] = c
            for j, c in enumerate(f2):
                w[3 * j + 1] = (-c) % 3
            w = monic(w)
            for cand in range(3):
                lin = [(-cand) % 3, 1]
                v, rest = 0, list(w)
                while divides(lin, rest):
                    rest = pdiv(rest, lin)
                    v += 1
                if v % 2:
                    a = cand
            assert a is not None
        base = sum(dig[j] * 3 ** j for j in fixed)
        for cs in itertools.product(range(3), repeat=len(free)):
            i = base + sum(c * 3 ** j for c, j in zip(cs, free))
            m = int(mu[i])
            tally[m] += 1
            d0 = i % 3
            i1 = i - d0 + (d0 + 1) % 3
            if irr[i]:
                primes += 1
                if irr[i1]:
                    twins += 1
            if m:
                checked += 1
                if target_r == 0:
                    pred = -(-1) ** ((n - 1) // 2) * CHI[n % 3]
                else:
                    fa = (sum(((i // 3 ** j) % 3) * a ** j for j in range(n)) + a ** n) % 3
                    pred = (-1) ** (n // 2) * CHI[fa]
                if m != pred:
                    mismatch += 1

    kind = "f' a square" if target_r == 0 else "f' = linear times square"
    print(f"n = {n}  bottom stratum ({kind}): fibers = {nfib}")
    print(f"  mu = -1: {tally[-1]}   mu = 0: {tally[0]}   mu = +1: {tally[1]}")
    print(f"  squarefree f checked against the prediction: {checked}   mismatches: {mismatch}")
    print(f"  irreducible f in the stratum: {primes}   twins f, f+1 in the stratum: {twins}")


if __name__ == "__main__":
    main()
