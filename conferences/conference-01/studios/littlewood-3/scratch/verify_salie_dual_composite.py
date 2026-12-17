"""Salie dual of the incomplete sum H for composite squarefree M = P1 P2.

chi = Jacobi symbol mod M, e(y) = omega^{coefficient of T^{p-1} of y mod M}.
H_c(t) = sum_{x in c + V_b, x unit} chi(x) e(t / x).
Claim, for t0 a unit:
  H_c(t0 U^2) = 3^{b-p} G chi(t0) sum_{v mod M, deg(v^2/t0) < p-b}
                e(-(v^2/t0) c + 2 U v),   G = sum_x chi(x) e(x).
Reports the largest absolute error separately for U a unit mod M and for
U sharing a prime with M.

Usage: verify_salie_dual_composite.py deg1 deg2 b u trials seed
"""
import cmath
import itertools
import random
import sys

sys.path.insert(0, "/home/brand/Repos/math/conference/studios/littlewood-3/scratch")
from spacing import pgcd, pmod, pmul, trim
from verify_salie_dual import is_prime

P = 3
OM = cmath.exp(2j * cmath.pi / 3)


def rand_prime(deg, rng):
    while True:
        M = [rng.randrange(P) for _ in range(deg)] + [1]
        if is_prime(M, deg):
            return M


def main(deg1, deg2, b, u, trials, seed):
    rng = random.Random(seed)
    p = deg1 + deg2
    elems = [tuple(c) for c in itertools.product(range(P), repeat=p)]
    zero = (0,) * p
    stats = {"unit U": [0, 0.0, 0.0], "nonunit U": [0, 0.0, 0.0]}
    for _ in range(trials):
        while True:
            P1, P2 = rand_prime(deg1, rng), rand_prime(deg2, rng)
            if P1 != P2:
                break
        M = pmul(P1, P2)

        def mul(x, y):
            r = pmod(pmul(trim(list(x)), trim(list(y))), M)
            return tuple(r + [0] * (p - len(r)))

        def add(x, y, s=1):
            return tuple((i + s * j) % P for i, j in zip(x, y))

        def e(y):
            return OM ** y[p - 1]

        def legendre(Q):
            dq = len(Q) - 1
            sq = set()
            for v in itertools.product(range(P), repeat=dq):
                r = pmod(pmul(trim(list(v)), trim(list(v))), Q)
                sq.add(tuple(r + [0] * (dq - len(r))))
            z = (0,) * dq

            def f(x):
                r = pmod(trim(list(x)), Q)
                r = tuple(r + [0] * (dq - len(r)))
                return 0 if r == z else (1 if r in sq else -1)
            return f

        l1, l2 = legendre(P1), legendre(P2)
        chi = {x: l1(x) * l2(x) for x in elems}
        units = [x for x in elems if chi[x] != 0]
        inv = {}
        for x in units:
            if x in inv:
                continue
            for y in units:
                if mul(x, y) == (1,) + (0,) * (p - 1):
                    inv[x] = y
                    inv[y] = x
                    break
        G = sum(chi[x] * e(x) for x in elems)
        box = [tuple(list(c) + [0] * (p - b)) for c in itertools.product(range(P), repeat=b)]
        c = rng.choice(elems)
        t0 = rng.choice(units)
        t0inv = inv[t0]
        dual = []
        for v in elems:
            s = mul(mul(v, v), t0inv)
            if all(s[i] == 0 for i in range(p - b, p)):
                dual.append((v, s))
        for Ulow in itertools.product(range(P), repeat=u):
            U = tuple(list(Ulow) + [0] * (p - u))
            if U == zero:
                continue
            t = mul(t0, mul(U, U))
            lhs = 0
            for y in box:
                x = add(c, y)
                if chi[x] != 0:
                    lhs += chi[x] * e(mul(t, inv[x]))
            rhs = 0
            for v, s in dual:
                rhs += e(add(mul(add(U, U), v), mul(s, c), 2))
            rhs *= 3.0 ** (b - p) * G * chi[t0]
            key = "unit U" if chi[U] != 0 else "nonunit U"
            st = stats[key]
            st[0] += 1
            st[1] = max(st[1], abs(lhs - rhs))
            st[2] = max(st[2], abs(lhs))
    for key, st in stats.items():
        print(f"degs=({deg1},{deg2}) b={b} u={u} trials={trials} {key}: "
              f"checked={st[0]} max abs error={st[1]:.2e} max abs lhs={st[2]:.3f}")
    sys.stdout.flush()


if __name__ == "__main__":
    main(*(int(x) for x in sys.argv[1:7]))
