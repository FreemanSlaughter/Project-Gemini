"""Check: digit i+1 of t_D/D equals digit 3i+1 of K_D = c * inv(D d2^3) / D'.

D = d0^3 + T d1^3 + T^2 d2^3 squarefree monic of degree d, t_D^3 = -a T mod D,
D' = d1^3 - T d2^3. Claimed for deg f <= d - 3:
  res(f t_D / D) = res(-a f(T)^3 inv(D d2^3) / D').
Tests every scalar c in {1, 2} and reports which one (if any) matches.

Usage: verify_kloosterman.py d [a]
"""
import itertools
import sys

sys.path.insert(0, "/home/brand/Repos/math/conference/cages/littlewood-3/scratch")
from spacing import cube_root, pgcd, pmod, pmul, trim

P = 3


def gdivmod(a, b):
    """Division by b with any nonzero leading coefficient."""
    a = a[:]
    b = trim(b[:])
    db = len(b) - 1
    inv = b[-1]  # self-inverse mod 3
    q = [0] * max(len(a) - db, 0)
    for i in range(len(a) - 1, db - 1, -1):
        c = (a[i] * inv) % P
        if c:
            q[i - db] = c
            for j in range(db + 1):
                a[i - db + j] = (a[i - db + j] - c * b[j]) % P
    return q, trim(a[:db])


def padd(a, b, sb=1):
    n = max(len(a), len(b))
    out = [0] * n
    for i, x in enumerate(a):
        out[i] = x
    for i, y in enumerate(b):
        out[i] = (out[i] + sb * y) % P
    return trim(out)


def pinv(x, w):
    """Inverse of x mod w, or None."""
    r0, r1 = trim(w[:]), gdivmod(x, w)[1]
    s0, s1 = [], [1]
    while r1:
        q, r2 = gdivmod(r0, r1)
        s2 = padd(s0, pmul(q, s1), 2)
        r0, r1, s0, s1 = r1, r2, s1, s2
    if len(r0) != 1:
        return None
    return gdivmod([(c * r0[0]) % P for c in s0], w)[1]


def digits_of(num, w, count):
    """First `count` Laurent digits of num / w, deg num < deg w."""
    q, _ = gdivmod([0] * count + num, w)
    q = q + [0] * (count - len(q))
    return q[::-1][:count]


def main(d, a):
    c0 = trim([0, (-a) % P])
    tested = skipped = 0
    ok = {1: 0, 2: 0}
    for low in itertools.product(range(P), repeat=d):
        D = list(low) + [1]
        der = trim([(i * x) % P for i, x in enumerate(D)][1:])
        if not der or len(pgcd(D, der)) > 1:
            continue
        d1, d2 = trim(D[1::3]), trim(D[2::3])
        if len(der) - 1 != d - 1 or not d2 or len(pgcd(d1, d2)) > 1:
            skipped += 1
            continue
        cols = []
        r = [1]
        for _ in range(d):
            cols.append(r)
            r = pmod([0, 0, 0] + r, D)
        t = cube_root(c0, D, cols)
        z = digits_of(t, D, d - 2)
        d2c = pmul(pmul(d2, d2), d2)
        inv = pinv(pmul(D, d2c), der)
        if inv is None:
            skipped += 1
            continue
        tested += 1
        for c in (1, 2):
            num = [(c * x) % P for x in inv]
            K = digits_of(num, der, 3 * (d - 2))
            if all(z[i] == K[3 * i] for i in range(d - 2)):
                ok[c] += 1
    print(f"d={d} a={a} tested={tested} skipped={skipped} "
          f"match with c=1: {ok[1]}  match with c=2: {ok[2]}  (-a mod 3 = {(-a) % 3})")
    sys.stdout.flush()


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]) if len(sys.argv) > 2 else 1)
