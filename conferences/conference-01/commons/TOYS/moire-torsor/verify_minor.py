"""Check the minor form of t_D/D.

D = d0^3 + T d1^3 + T^2 d2^3 (cubes are T -> T^3), squarefree monic, deg d,
t^3 = -a T mod D. Claim: the first d-2 Laurent digits of t/D equal those of
  c * d2 * inv(d0 d1 - T d2^2) / Delta,  Delta = d0 d2 - d1^2,
inverse mod Delta, expected c = a. Reports the count of moduli where all
d-2 digits match, for c = 1 and c = 2, and the degree of Delta.

Usage: verify_minor.py d [a]
"""
import itertools
import sys

sys.path.insert(0, "/home/brand/Repos/math/conference/cages/littlewood-3/scratch")
from spacing import cube_root, pgcd, pmod, pmul, trim
from verify_kloosterman import digits_of, gdivmod, padd, pinv

P = 3


def main(d, a):
    c0 = trim([0, (-a) % P])
    tested = skipped = 0
    ok = {1: 0, 2: 0}
    degs = {}
    for low in itertools.product(range(P), repeat=d):
        D = list(low) + [1]
        der = trim([(i * x) % P for i, x in enumerate(D)][1:])
        if not der or len(pgcd(D, der)) > 1:
            continue
        d0, d1, d2 = trim(D[0::3]), trim(D[1::3]), trim(D[2::3])
        delta = padd(pmul(d0, d2), pmul(d1, d1), 2)
        minor = padd(pmul(d0, d1), [0] + pmul(d2, d2), 2)
        if len(delta) < 2 or not d2:
            skipped += 1
            continue
        inv = pinv(minor, delta)
        if inv is None:
            skipped += 1
            continue
        cols = []
        r = [1]
        for _ in range(d):
            cols.append(r)
            r = pmod([0, 0, 0] + r, D)
        t = cube_root(c0, D, cols)
        z = digits_of(t, D, d - 2)
        num = gdivmod(pmul(d2, inv), delta)[1]
        tested += 1
        degs[len(delta) - 1] = degs.get(len(delta) - 1, 0) + 1
        for c in (1, 2):
            K = digits_of([(c * x) % P for x in num], delta, d - 2)
            if K == z:
                ok[c] += 1
    print(f"d={d} a={a} tested={tested} skipped={skipped} "
          f"all {d - 2} digits match with c=1: {ok[1]}  c=2: {ok[2]}  "
          f"deg Delta counts: {sorted(degs.items())}")
    sys.stdout.flush()


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 1)
