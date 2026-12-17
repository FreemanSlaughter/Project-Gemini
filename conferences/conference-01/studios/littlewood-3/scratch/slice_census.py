"""Census of F = H(T^3) + a T + b over F_3, H monic of degree n/3.

F' = a is a nonzero constant, so every F is squarefree, and Pellet gives
mu(F) = (-1)^n chi(disc F) with disc F = (-1)^{n(n-1)/2} a^n: constant on
the family. Checks that, counts primes and twins (F, F+1), and checks
that rough beyond n/3 forces prime on the odd family.
"""
import itertools
import sys
import time

P = 3


def trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a


def divmod_poly(a, f):
    a = a[:]
    df = len(f) - 1
    inv = f[-1]  # 1 or 2, self-inverse mod 3
    q = [0] * max(len(a) - df, 0)
    for i in range(len(a) - 1, df - 1, -1):
        c = a[i]
        if c:
            c = (c * inv) % P
            q[i - df] = c
            for j in range(df + 1):
                a[i - df + j] = (a[i - df + j] - c * f[j]) % P
    return trim(q), trim(a[:df])


def gcd_poly(a, b):
    a, b = a[:], b[:]
    while b:
        _, r = divmod_poly(a, b)
        a, b = b, r
    if a and a[-1] != 1:
        a = [(x * a[-1]) % P for x in a]
    return a


def cycle_type(F):
    n = len(F) - 1
    # pw[i] = T^{3i} mod F
    pw = []
    cur = [1]
    for i in range(n):
        pw.append(cur)
        for _ in range(3):
            cur = [0] + cur
            if len(cur) > n:
                c = cur[n]
                cur = [(cur[j] - c * F[j]) % P for j in range(n)]
                trim(cur)
    h = [0, 1]
    f = F[:]
    types = []
    d = 1
    while len(f) - 1 >= 2 * d:
        acc = [0] * n
        for i, c in enumerate(h):
            if c:
                row = pw[i]
                for j, x in enumerate(row):
                    if x:
                        acc[j] = (acc[j] + c * x) % P
        h = trim(acc)
        t = h[:] + [0] * max(0, 2 - len(h))
        t[1] = (t[1] - 1) % P
        _, t = divmod_poly(trim(t), f)
        g = gcd_poly(f, t) if t else f[:]
        dg = len(g) - 1
        if dg > 0:
            types += [d] * (dg // d)
            f, _ = divmod_poly(f, g)
        d += 1
    if len(f) - 1 > 0:
        types.append(len(f) - 1)
    return tuple(sorted(types))


def prime_count(n):
    def mob(m):
        r, p = 1, 2
        while p * p <= m:
            if m % p == 0:
                m //= p
                if m % p == 0:
                    return 0
                r = -r
            p += 1
        return -r if m > 1 else r
    return sum(mob(d) * 3 ** (n // d) for d in range(1, n + 1) if n % d == 0) // n


def singular_series(maxdeg=14):
    s = 1.0
    for d in range(1, maxdeg + 1):
        N = 3.0 ** d
        s *= ((1 - 2 / N) / (1 - 1 / N) ** 2) ** prime_count(d)
    return s


def run(n):
    m = n // 3
    dens = prime_count(n) / 3 ** n
    S = singular_series()
    for a in (1, 2):
        t0 = time.time()
        census = {}
        prime = {}
        rough_not_prime = 0
        for tail in itertools.product(range(3), repeat=m):
            for b in range(3):
                F = [0] * (n + 1)
                for i, c in enumerate(tail):
                    F[3 * i] = c
                F[n] = 1
                F[1] = a
                F[0] = (F[0] + b) % P
                ct = cycle_type(F)
                r = len(ct)
                census[r] = census.get(r, 0) + 1
                prime[(tail, b)] = (r == 1)
                if r > 1 and 3 * min(ct) > n:
                    rough_not_prime += 1
        total = 3 ** m * 3
        nprime = sum(prime.values())
        twins = sum(1 for (tail, b), v in prime.items()
                    if v and prime[(tail, (b + 1) % 3)])
        print(f"n={n} a={a} total={total} factor-count census={dict(sorted(census.items()))}")
        print(f"   primes={nprime} generic-expectation={total * dens:.2f} doubled={2 * total * dens:.2f}")
        print(f"   twin pairs (F,F+1)={twins} generic-HL={total * S * dens * dens:.2f} quadrupled={4 * total * S * dens * dens:.2f}")
        print(f"   rough beyond n/3 yet composite={rough_not_prime}  [{time.time() - t0:.1f}s]")
        sys.stdout.flush()


if __name__ == "__main__":
    print(f"singular series S(h=1) ~ {singular_series():.4f}")
    for n in [int(x) for x in sys.argv[1:]]:
        run(n)
