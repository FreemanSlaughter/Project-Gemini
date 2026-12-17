"""Check the Salie dual of the incomplete sum H over a shifted box.

M prime monic of degree p over F_3, chi = quadratic character mod M,
e(y) = omega^{coefficient of T^{p-1} of y mod M}.
H_c(t) = sum_{x in c + V_b, x != 0} chi(x) e(t / x).
Claim, for U != 0, t0 != 0:
  H_c(t0 U^2) = 3^{b-p} G chi(t0) sum_{v mod M, deg(v^2/t0) < p-b}
                e(-(v^2/t0) c + 2 U v),   G = sum_x chi(x) e(x).
Reports the largest absolute error over random (M, c, t0) and all U in V_u.

Usage: verify_salie_dual.py p b u trials seed
"""
import cmath
import itertools
import random
import sys

sys.path.insert(0, "/home/brand/Repos/math/conference/studios/littlewood-3/scratch")
from signed_spacing import nullity_frob_minus_one
from spacing import pgcd, pmod, pmul, trim

P = 3
OM = cmath.exp(2j * cmath.pi / 3)


def is_prime(M, p):
    der = trim([(i * x) % P for i, x in enumerate(M)][1:])
    if not der or len(pgcd(M, der)) > 1:
        return False
    cols = []
    r = [1]
    for _ in range(p):
        cols.append(r)
        r = pmod([0, 0, 0] + r, M)
    return nullity_frob_minus_one(cols, p) == 1


def main(p, b, u, trials, seed):
    rng = random.Random(seed)
    elems = [tuple(c) for c in itertools.product(range(P), repeat=p)]
    zero = (0,) * p
    worst = big = wrong = 0.0
    checked = 0
    for _ in range(trials):
        while True:
            M = [rng.randrange(P) for _ in range(p)] + [1]
            if is_prime(M, p):
                break

        def mul(x, y):
            r = pmod(pmul(trim(list(x)), trim(list(y))), M)
            return tuple(r + [0] * (p - len(r)))

        def add(x, y, s=1):
            return tuple((i + s * j) % P for i, j in zip(x, y))

        def e(y):
            return OM ** y[p - 1]

        sq = {}
        for v in elems:
            sq.setdefault(mul(v, v), []).append(v)
        chi = {x: (0 if x == zero else (1 if x in sq else -1)) for x in elems}
        inv = {}
        for x in elems:
            if x == zero or x in inv:
                continue
            # x^(3^p - 2)
            r, base, n = (1,) + (0,) * (p - 1), x, 3 ** p - 2
            while n:
                if n & 1:
                    r = mul(r, base)
                base = mul(base, base)
                n >>= 1
            inv[x] = r
            inv[r] = x
        G = sum(chi[x] * e(x) for x in elems)
        box = [tuple(list(c) + [0] * (p - b)) for c in itertools.product(range(P), repeat=b)]
        c = rng.choice(elems)
        t0 = rng.choice([x for x in elems if x != zero])
        t0inv = inv[t0]
        # dual support: v with deg(v^2 / t0) < p - b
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
                if x != zero:
                    lhs += chi[x] * e(mul(t, inv[x]))
            rhs = 0
            for v, s in dual:
                ph = add(mul(add(U, U), v), mul(s, c), 2)
                rhs += e(ph)
            rhs *= 3.0 ** (b - p) * G * chi[t0]
            worst = max(worst, abs(lhs - rhs))
            big = max(big, abs(lhs))
            wrong = max(wrong, abs(lhs + rhs))
            checked += 1
    print(f"p={p} b={b} u={u} trials={trials} checked={checked} "
          f"max abs error={worst:.2e} max abs lhs={big:.3f} "
          f"max abs (lhs + rhs)={wrong:.3f}")
    sys.stdout.flush()


if __name__ == "__main__":
    main(*(int(x) for x in sys.argv[1:6]))
