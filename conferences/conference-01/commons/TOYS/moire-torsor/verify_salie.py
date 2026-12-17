"""Test mu(D) = eps * chi(Res(M, Delta)) * chi(Res(d1, d2)).

D = d0^3 + T d1^3 + T^2 d2^3, Delta = d0 d2 - d1^2, M = d0 d1 - T d2^2.
Tallies mu(D) * chi(Res(M, Delta)) * chi(Res(d1, d2)) by the class
(deg d0, deg d1, deg d2, lead d0, lead d1, lead d2).

Usage: verify_salie.py d
"""
import itertools
import sys

sys.path.insert(0, "/home/brand/Repos/math/conference/cages/littlewood-3/scratch")
from signed_spacing import nullity_frob_minus_one
from spacing import pgcd, pmod, pmul, trim
from verify_kloosterman import gdivmod, padd

P = 3


def resultant(A, B):
    A, B = trim(A[:]), trim(B[:])
    if not A or not B:
        return 0
    m, n = len(A) - 1, len(B) - 1
    if n == 0:
        return pow(B[0], m, P)
    R = gdivmod(A, B)[1]
    if not R:
        return 0
    r = len(R) - 1
    sign = -1 if (m * n) % 2 else 1
    return (sign * pow(B[-1], m - r, P) * resultant(B, R)) % P


def chi(x):
    return {0: 0, 1: 1, 2: -1}[x % P]


def main(d):
    tally = {}
    for low in itertools.product(range(P), repeat=d):
        D = list(low) + [1]
        der = trim([(i * x) % P for i, x in enumerate(D)][1:])
        if not der or len(pgcd(D, der)) > 1:
            continue
        d0, d1, d2 = trim(D[0::3]), trim(D[1::3]), trim(D[2::3])
        if not d0 or not d1 or not d2:
            continue
        delta = padd(pmul(d0, d2), pmul(d1, d1), 2)
        minor = padd(pmul(d0, d1), [0] + pmul(d2, d2), 2)
        s = chi(resultant(minor, delta)) * chi(resultant(d1, d2))
        if s == 0:
            continue
        cols = []
        r = [1]
        for _ in range(d):
            cols.append(r)
            r = pmod([0, 0, 0] + r, D)
        mu = -1 if nullity_frob_minus_one(cols, d) % 2 else 1
        key = (len(d0) - 1, len(d1) - 1, len(d2) - 1, d0[-1], d1[-1], d2[-1],
               len(delta) - 1)
        t = tally.setdefault(key, [0, 0])
        t[0 if mu * s == 1 else 1] += 1
    print(f"d={d}  key=(deg d0, deg d1, deg d2, leads, deg Delta): [count +1, count -1]")
    mixed = 0
    for key in sorted(tally):
        p, q = tally[key]
        if p and q:
            mixed += 1
        print(key, tally[key])
    print(f"classes={len(tally)} mixed={mixed}")
    sys.stdout.flush()


if __name__ == "__main__":
    main(int(sys.argv[1]))
