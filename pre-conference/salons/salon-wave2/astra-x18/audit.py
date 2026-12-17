"""Finite witnesses over prime fields. Tuples store low coefficients first."""
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from itertools import combinations, product
from sys import argv

one = (1,)
T = (0, 1)
red = "--red" in argv


def norm(f):
    a = list(f)
    while a and not a[-1]:
        a.pop()
    return tuple(a)


def plus(f, g, c=1):
    a = list(f) + [0] * max(0, len(g)-len(f))
    for i, x in enumerate(g):
        a[i] = (a[i]+c*x) % p
    return norm(a)


def mul(f, g):
    a = [0]*(len(f)+len(g))
    for i, b in enumerate(f):
        if b:
            for j, c in enumerate(g):
                a[i+j] = (a[i+j]+b*c) % p
    return norm(a)


def deriv(f):
    return norm(i*f[i] % p for i in range(1, len(f)))


def div(f, g):
    a = list(f)
    q = [0]*(len(f)-len(g)+1)
    for i in reversed(range(len(q))):
        b = q[i] = a[i+len(g)-1]
        if b:
            for j, c in enumerate(g):
                a[i+j] = (a[i+j]-b*c) % p
    return norm(q), norm(a)


def monics(d):
    return (a+one for a in product(range(p), repeat=d))


@lru_cache(30000)
def factors(f):
    assert f and f[-1] == 1
    u = T
    for i in range(1, (len(f)-1)//2+1):
        u = power(u, p, f)
        a, b = f, plus(u, T, -1)
        while b:
            b = mul((pow(b[-1], -1, p),), b)
            a, b = b, div(a, b)[1]
        if len(a) == 1:
            continue
        if a != f:
            return factors(a) + factors(div(f, a)[0])
        for b in monics(i):
            q, r = div(f, b)
            if not r:
                return (b,)+factors(q)
    return (f,) if len(f) > 1 else ()


def mu(f):
    b = factors(f)
    return (-1)**len(b) if len(set(b)) == len(b) else 0


def power(x, e, b):
    z = one
    while e:
        if e % 2:
            z = div(mul(z, x), b)[1]
        x = div(mul(x, x), b)[1]
        e //= 2
    return z


def chi(x, b):
    return {(): 0, one: 1, (p-1,): -1}[power(x, (p**(len(b)-1)-1)//2, b)]


def wd(d, h, r):
    return plus(plus(mul(mul(d, d), deriv(r)), mul(d, deriv(h))), mul(deriv(d), h), -1)


def frozen(prime):
    global p
    p = prime
    factors.cache_clear()
    n = 2*p+2
    counts = Counter()
    for h in [one, plus(T, one), (1,)+(0,)*(n-2)+(p-1,)]:
        hm = mul((pow(h[-1], -1, p),), h)
        ds = [d for d in monics(2) if mu(d) and not set(factors(hm)) & set(factors(d))]
        for d, b in combinations(ds, 2):
            assert mul(mul(b, b), wd(d, h, ())) != mul(mul(d, d), wd(b, h, ()))
            counts["delta"] += 1
        for d in ds:
            res = 1
            for b in factors(d):
                res *= chi(h, b)
            for j, t in product(range(p), range(2)):
                r = norm([0, j, t])
                w = wd(d, h, r)
                w0 = mul((pow(w[-1], -1, p),), w)
                assert not set(factors(d)) & set(factors(w0))
                eps = (-1)**n * res * chi(((-1)**(n*(n-1)//2+n*(len(w)-1+2))*w[-1]**n % p,), T)
                local = []
                for b, e in Counter(factors(w0)).items():
                    u = p**(len(b)-1)
                    s = power(plus(r, mul(h, power(d, u-2, b))), u//p, b)
                    eps *= chi(d, b)**e
                    local.append((b, e, s))
                    counts["even"] += int(e % 2 == 0)
                for g in monics(2):
                    a = plus(r, norm(x if i % p == 0 else 0
                                     for x in g for i in range(p)))
                    f = plus(mul(d, a), h)
                    value = eps
                    for b, e, s in local:
                        value *= chi(plus(g, s), b)**e
                    if red:
                        value = -value
                    assert value == mu(f), ("frozen sign", p, d, h, g, value, mu(f))
                    counts["tested"] += 1
                    for b, e in Counter(factors(f)).items():
                        if e >= 2:
                            assert not div(w, b)[1]
                            counts["squares"] += 1
    return p, dict(counts)


def families():
    global p
    p = 3
    factors.cache_clear()
    for m in (7, 5):
        fibers = Counter()
        for d in monics(3):
            if mu(d):
                for a in monics(6):
                    if len(deriv(mul(d, a))) <= 9-m:
                        fibers[a] += 1
        assert (max(fibers.values()) == 1) == (m == 7)
        if m == 7:
            thin = len(fibers)
    x = [f for f in monics(6) if len(deriv(f)) <= 4]
    assert len(x) == 3**(6-1)
    signs = {f: mu(f) for f in x}
    primes = {f for f in x if len(factors(f)) == 1}
    totals = [0, 0]
    for h in x:
        target = plus(h, h)
        for f in x:
            b = plus(target, f, -1)
            assert b in signs
            totals[0] += (f in primes and b in primes)
            totals[1] += signs[f]*signs[b]
    assert totals == [len(primes)**2, sum(signs.values())**2]
    return "families", thin, dict(Counter(fibers.values())), len(x), len(primes), totals


def rank(cols):
    pivots = {}
    for c in cols:
        c = norm(c)
        while c:
            if len(c) not in pivots:
                pivots[len(c)] = mul(c, (pow(c[-1], -1, p),))
                break
            c = plus(c, pivots[len(c)], -c[-1])
    return len(pivots)


def windows():
    global p
    p = 3
    factors.cache_clear()
    checked = 0
    for x in product(range(3), repeat=7):
        if rank(x[i:i+4] for i in range(3)) < 3:
            continue
        for b in monics(2):
            if (0, 1) in factors(b):
                continue
            y = [0, 1]
            for j in range(5):
                y.append((-x[j+2]-b[0]*y[j]-b[1]*y[j+1]) % 3)
            assert rank([x[:5], x[1:6], y[:5], y[1:6]]) > 2
            checked += 1
    return "rank", checked


def local(prime):
    global p
    p = prime
    factors.cache_clear()
    d = plus(mul(T, T), T)
    d2 = mul(d, d)
    roots = {b for b in map(norm, product(range(p), repeat=4))
             if div(mul(b, b), d2)[1] == one}
    assert len(roots) == len({div(b, d)[1] for b in roots}) == 4
    image = [tuple(int((i+1) % p != 0 and i == j) for i in range(7))
             for j in range(7)]
    checked = 0
    for b in monics(3):
        if mu(b) and not set(factors(b)) & set(factors(d)):
            assert rank(div(mul(d2, v), b)[1] for v in image) == 3
            checked += 1
    a, m = 2*p, 3
    s = a-m-2-(a-m-2)//p
    assert sum(len(deriv((0,)*i+one)) > m+1 for i in range(a)) == s
    return "local", p, checked, len(roots), s


def run(job):
    fun, *args = job
    return fun(*args)


if __name__ == "__main__":
    assert __debug__
    jobs = [(frozen, 3), (frozen, 5), (families,), (local, 3), (local, 5), (windows,)]
    with ProcessPoolExecutor(max_workers=2) as pool:
        for result in pool.map(run, jobs[:2] if red else jobs):
            print(result, flush=True)
