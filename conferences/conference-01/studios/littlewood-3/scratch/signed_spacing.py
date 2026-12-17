"""Raw and Moebius-signed collision energies of t_D/D over F_3[T].

For every squarefree monic D of degree d, bucket by the first j digits of
t_D/D. C_raw(j) = sum_z b_z^2, C_mu(j) = sum_z (sum_{z_D=z} mu(D))^2.
mu(D) = (-1)^(number of irreducible factors), via Berlekamp nullity.

Usage: signed_spacing.py d [a]
"""
import itertools
import sys
from collections import defaultdict

sys.path.insert(0, "/home/brand/Repos/math/conference/cages/littlewood-3/scratch")
from spacing import cube_root, pdivmod, pgcd, pmod, trim

P = 3


def nullity_frob_minus_one(cols, d):
    rows = [[0] * d for _ in range(d)]
    for i, col in enumerate(cols):
        for j, v in enumerate(col):
            rows[j][i] = v
    for i in range(d):
        rows[i][i] = (rows[i][i] - 1) % P
    rank = 0
    for c in range(d):
        piv = None
        for r in range(rank, d):
            if rows[r][c]:
                piv = r
                break
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        inv = rows[rank][c]  # self-inverse mod 3
        rows[rank] = [(x * inv) % P for x in rows[rank]]
        for r in range(d):
            if r != rank and rows[r][c]:
                f = rows[r][c]
                rows[r] = [(x - f * y) % P for x, y in zip(rows[r], rows[rank])]
        rank += 1
    return d - rank


def main(d, a):
    c = trim([0, (-a) % P])
    depths = list(range(1, d + 3))
    raw = {j: defaultdict(int) for j in depths}
    sgn = {j: defaultdict(int) for j in depths}
    nsq = 0
    tot_mu = 0
    for low in itertools.product(range(P), repeat=d):
        D = list(low) + [1]
        der = trim([(i * x) % P for i, x in enumerate(D)][1:])
        if not der or len(pgcd(D, der)) > 1:
            continue
        nsq += 1
        cols = []
        r = [1]
        for _ in range(d):
            cols.append(r)
            r = pmod([0, 0, 0] + r, D)
        mu = -1 if nullity_frob_minus_one(cols, d) % 2 else 1
        tot_mu += mu
        t = cube_root(c, D, cols)
        q, _ = pdivmod([0] * (d + 2) + t, D)
        q = q + [0] * (d + 2 - len(q))
        digits = tuple(q[::-1])
        for j in depths:
            key = digits[:j]
            raw[j][key] += 1
            sgn[j][key] += mu
    print(f"d={d} a={a} squarefree N={nsq} sum_mu={tot_mu}")
    for j in depths:
        cr = sum(v * v for v in raw[j].values())
        cm = sum(v * v for v in sgn[j].values())
        mx = max(abs(v) for v in sgn[j].values())
        print(f"  digits={j:2d} C_raw={cr:8d} ({cr / nsq:7.3f} N) C_mu={cm:8d} "
              f"({cm / nsq:6.3f} N) max|nu|={mx}")
    sys.stdout.flush()


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 1)
