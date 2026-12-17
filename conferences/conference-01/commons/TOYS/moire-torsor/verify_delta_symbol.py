"""Test mu(D) = eps * chi(Res(d1, d2)) * chi(Res(Delta, D')) for all squarefree D.

Tallies the product by (deg, lead) of d0, d1, d2, Delta, D'.

Usage: verify_delta_symbol.py d
"""
import itertools
import sys

sys.path.insert(0, "/home/brand/Repos/math/conference/studios/littlewood-3/scratch")
from signed_spacing import nullity_frob_minus_one
from spacing import pgcd, pmod, pmul, trim
from verify_kloosterman import padd
from verify_salie import chi, resultant

P = 3


def lead(x):
    return (len(x) - 1, x[-1]) if x else (-1, 0)


def main(d):
    tally = {}
    skipped = 0
    for low in itertools.product(range(P), repeat=d):
        D = list(low) + [1]
        der = trim([(i * x) % P for i, x in enumerate(D)][1:])
        if not der or len(pgcd(D, der)) > 1:
            continue
        d0, d1, d2 = trim(D[0::3]), trim(D[1::3]), trim(D[2::3])
        delta = padd(pmul(d0, d2), pmul(d1, d1), 2)
        s = chi(resultant(d1, d2)) * chi(resultant(delta, der)) if delta else 0
        if s == 0:
            skipped += 1
            continue
        cols = []
        r = [1]
        for _ in range(d):
            cols.append(r)
            r = pmod([0, 0, 0] + r, D)
        mu = -1 if nullity_frob_minus_one(cols, d) % 2 else 1
        key = (lead(d0), lead(d1), lead(d2), lead(delta), lead(der))
        t = tally.setdefault(key, [0, 0])
        t[0 if mu * s == 1 else 1] += 1
    mixed = sum(1 for p, q in tally.values() if p and q)
    used = sum(p + q for p, q in tally.values())
    minority = sum(min(p, q) for p, q in tally.values())
    print(f"d={d} used={used} skipped={skipped} classes={len(tally)} "
          f"mixed={mixed} minority_total={minority}")
    sys.stdout.flush()


if __name__ == "__main__":
    main(int(sys.argv[1]))
