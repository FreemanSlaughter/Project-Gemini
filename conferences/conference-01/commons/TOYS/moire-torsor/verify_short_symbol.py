"""Test mu(D) = eps * (d2/e2) * (e1/e2) on hits D E = G^3 + a T U^6.

D, E in thirds: X = x0^3 + T x1^3 + T^2 x2^3. R = d1 e2 - d2 e1.
Symbols are chi(Res(., .)). Tallies mu(D) * chi(Res(d2, e2)) *
chi(Res(e1, e2)) by degrees and leading coefficients of d1, d2, e1, e2, R.
Also asserts R | a d2^2 U^2 + e2 D'.

Usage: verify_short_symbol.py n d [a]
"""
import itertools
import sys

sys.path.insert(0, "/home/brand/Repos/math/conference/cages/littlewood-3/scratch")
from signed_spacing import nullity_frob_minus_one
from spacing import cube_root, pgcd, pmod, pmul, trim
from verify_kloosterman import gdivmod, padd
from verify_salie import chi, resultant

P = 3


def lead(x):
    return (len(x) - 1, x[-1]) if x else (-1, 0)


def main(n, d, a):
    k, u = n // 3, n // 6
    c0 = trim([0, (-a) % P])
    tally = {}
    hits = zero = 0
    for low in itertools.product(range(P), repeat=d):
        D = list(low) + [1]
        der = trim([(i * x) % P for i, x in enumerate(D)][1:])
        if not der or len(pgcd(D, der)) > 1:
            continue
        cols = []
        r = [1]
        for _ in range(d):
            cols.append(r)
            r = pmod([0, 0, 0] + r, D)
        mu = -1 if nullity_frob_minus_one(cols, d) % 2 else 1
        t = cube_root(c0, D, cols)
        d1, d2 = trim(D[1::3]), trim(D[2::3])
        for Ulow in itertools.product(range(P), repeat=u):
            U = trim(list(Ulow))
            if not U:
                continue
            U2 = pmul(U, U)
            G = pmod(pmul(t, U2), D)
            if len(G) != k + 1 or G[-1] != 1:
                continue
            U6 = pmul(U2, pmul(U2, U2))
            F = padd(pmul(G, pmul(G, G)), [0] + [(a * x) % P for x in U6])
            E, rem = gdivmod(F, D)
            assert not rem
            E = trim(E)
            hits += 1
            e1, e2 = trim(E[1::3]), trim(E[2::3])
            R = padd(pmul(d1, e2), pmul(d2, e1), 2)
            if R:
                lhs = padd([(a * x) % P for x in pmul(pmul(d2, d2), U2)],
                           pmul(e2, der))
                assert not gdivmod(lhs, R)[1], (D, E, U)
            s = (chi(resultant(d2, e2)) * chi(resultant(e1, e2))
                 * chi(resultant(d1, d2)))
            if s == 0 or not R or len(pgcd(R, pmul(d2, U))) > 1:
                zero += 1
                continue
            key = (lead(d1), lead(d2), lead(e1), lead(e2), lead(R))
            tl = tally.setdefault(key, [0, 0])
            tl[0 if mu * s == 1 else 1] += 1
    mixed = sum(1 for p, q in tally.values() if p and q)
    minority = sum(min(p, q) for p, q in tally.values())
    used = sum(p + q for p, q in tally.values())
    print(f"n={n} d={d} a={a} hits={hits} skipped={zero} used={used} "
          f"classes={len(tally)} mixed={mixed} minority_total={minority}")
    sys.stdout.flush()


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]),
         int(sys.argv[3]) if len(sys.argv) > 3 else 1)
