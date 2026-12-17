"""Test Golfer's R5 006 claims on derivative fibers of the twin sum.

usage: python3 twin_fiber_coherence.py n      (3 must not divide n)

For each fiber (f_1, f_2): w = f' = g^3 w_0, g = gcd(f_1, f_2).
Odd-exponent primes of w: P with v_P(g) + v_P(w_0) odd.
r = degree of the product of odd-exponent primes.
Claim A: if the free length m of f_0 is >= deg rad w, the fiber is
  coherent (all nonzero products one sign) iff all odd primes are linear,
  with sign (-1)^(number of odd primes).
Claim B: sum over fibers with given r of |S| is at most 3^((n+r)/2+o(n)).
"""
import sys
import numpy as np

sys.path.insert(0, "/home/brand/Repos/math/conference/studios/littlewood-3/scratch")
from twin_chowla_fibers import irreducibles, multiples, pmul, pgcd, trim, divides


def monic(a):
    a = trim(a)
    if a and a[-1] == 2:
        a = [(2 * x) % 3 for x in a]
    return a


def pdiv(a, b):
    """Exact quotient a / b, b monic."""
    r = trim(a)
    db = len(b) - 1
    q = [0] * max(len(r) - db, 1)
    for i in range(len(r) - 1, db - 1, -1):
        c = r[i]
        if c:
            q[i - db] = c
            for j in range(db + 1):
                r[i - db + j] = (r[i - db + j] - c * b[j]) % 3
    assert not any(r), "inexact division"
    return trim(q)


def fiber_arith(f1, f2, irr):
    g = monic(pgcd(f1, f2))
    if not g:
        return None
    a = pdiv(f1, g) if trim(f1) else []
    b = pdiv(f2, g) if trim(f2) else []
    w0 = [0] * (3 * max(len(a), len(b)) + 2)
    for j, c in enumerate(a):
        w0[3 * j] = (w0[3 * j] + c) % 3
    for j, c in enumerate(b):
        w0[3 * j + 1] = (w0[3 * j + 1] - c) % 3
    w0 = monic(w0)
    # factor g
    rest = list(g)
    exps = []
    for P in irr:
        if len(P) > len(rest):
            break
        e = 0
        while len(rest) >= len(P) and divides(P, rest):
            rest = pdiv(rest, P)
            e += 1
        if e:
            exps.append((P, e))
    assert len(rest) == 1, "g not fully factored"
    r = len(w0) - 1
    degrad = len(w0) - 1
    rest0 = list(w0)
    n_odd = 0
    linear = True
    for P, e in exps:
        k = len(P) - 1
        in_w0 = divides(P, w0)
        if not in_w0:
            degrad += k
        if e % 2:
            if in_w0:
                r -= k
                rest0 = pdiv(rest0, P)
            else:
                r += k
                n_odd += 1
                linear &= (k == 1)
    # remaining odd primes are those of rest0 (squarefree)
    if len(rest0) > 1:
        linear &= divides(rest0, [0, 2, 0, 1])   # rest0 | T^3 - T
        n_odd += len(rest0) - 1                   # only meaningful if linear
    return r, degrad, linear, n_odd


def main():
    n = int(sys.argv[1])
    assert n % 3, "3 must not divide n"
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

    idx = np.arange(N, dtype=np.int64)
    d0 = idx % 3
    idx1 = idx - d0 + (d0 + 1) % 3
    m = mu.astype(np.int64)
    prod1 = m[idx] * m[idx1]
    key = idx.copy()
    mfree = 0
    for j in range(0, n, 3):
        key -= ((idx // 3 ** j) % 3) * 3 ** j
        mfree += 1
    keys, inv = np.unique(key, return_inverse=True)
    S = np.bincount(inv, weights=prod1.astype(np.float64))
    Z = np.bincount(inv, weights=(prod1 != 0).astype(np.float64))

    tally = {}
    sign_bad = 0
    by_r = {}
    covering = 0
    for i, k in enumerate(keys):
        dig = [(int(k) // 3 ** j) % 3 for j in range(n)] + [1]
        r, degrad, linear, n_odd = fiber_arith(dig[1::3], dig[2::3], irr_all)
        s, z = int(S[i]), int(Z[i])
        cnt, tot, sg = by_r.get(r, (0, 0, 0))
        by_r[r] = (cnt + 1, tot + abs(s), sg + s)
        if z == 0 or degrad > mfree:
            continue
        covering += 1
        coherent = (abs(s) == z)
        tally[(coherent, linear)] = tally.get((coherent, linear), 0) + 1
        if coherent and linear and (s > 0) != (n_odd % 2 == 0):
            sign_bad += 1

    print(f"n = {n}  fibers = {len(keys)}  free length m = {mfree}")
    print(f"Claim A on {covering} covering fibers (deg rad w <= m, some nonzero term):")
    print(f"  coherent and all odd primes linear: {tally.get((True, True), 0)}")
    print(f"  coherent, some odd prime nonlinear: {tally.get((True, False), 0)}")
    print(f"  incoherent, all odd primes linear:  {tally.get((False, True), 0)}")
    print(f"  incoherent, some odd prime nonlinear: {tally.get((False, False), 0)}")
    print(f"  sign differs from (-1)^(odd primes): {sign_bad}")
    print("Claim B: r, fibers, sum |S|, sum |S| / 3^((n+r)/2)")
    for r in sorted(by_r):
        cnt, tot, sg = by_r[r]
        print(f"  r = {r:2d}  fibers = {cnt:6d}  sum|S| = {tot:8d}  ratio = {tot / 3 ** ((n + r) / 2):.3f}"
              f"  sum S = {sg:7d}  sum S / sqrt(3^n) = {sg / 3 ** (n / 2):.3f}")


if __name__ == "__main__":
    main()
