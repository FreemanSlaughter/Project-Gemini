"""Run with python3 -B check17.py from astra-x17. No scratch files."""
import sys
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from math import log

sys.path.insert(0, "../astra-x12")
from binary import deg, der, div, inv, mul, sieve, sq

red = "--red" in sys.argv


def mon(d):
    return range(1 << d, 2 << d)


def mod(x, m):
    return div(x, m)[1]


def odd(x):
    return sum(((x >> j) & 1) << (j // 2) for j in range(1, deg(x)+1, 2))


def rank(xs):
    pivots = {}
    for x in xs:
        while x and deg(x) in pivots:
            x ^= pivots[deg(x)]
        if x:
            pivots[deg(x)] = x
    return len(pivots)


def algebra():
    _, ps = sieve(8)
    count = 0
    same = 0
    for h, r, m in [(1, 1, 13), (1, 3, 15), (6, 3, 19), (6, 4, 22)]:
        pis = sorted(p for p in ps if deg(p) == r)
        test = sorted(p for p in ps if r+deg(h) < deg(p) <= (m-r-2*deg(h))//2)
        for i, j in product(pis, repeat=2):
            if i >= j:
                continue
            f, g = mul(h, i), mul(h, j)
            det = mul(odd(f), odd(g << 1)) ^ mul(odd(g), odd(f << 1))
            assert sq(det) << int(red) == der(mul(f, g)), (f, g, det)
            for p, q in product(test, repeat=2):
                cols = [mod(odd(f << k), p) ^ (mod(odd(g << k), q) << deg(p))
                        for k in range(m-deg(h))]
                assert rank(cols) == deg(p)+deg(q)
                count += 1
                same += p == q
    assert same and count > same
    print("rank", count, "equal", same, flush=True)
    for m, i, j in [(8, 2, 3), (9, 11, 13), (10, 19, 25)]:
        u, v, w, z = odd(i << 1), odd(i), odd(j << 1), odd(j)
        det = mul(u, z) ^ mul(w, v)
        images = {(odd(mul(i, a)), odd(mul(j, a))) for a in range(1 << m)}
        assert len(images) == 1 << m
        for x, y in product(range(1 << ((m+deg(i))//2)), repeat=2):
            a, c = div(mul(w, x) ^ mul(u, y), det)
            b, d = div(mul(z, x) ^ mul(v, y), det)
            assert ((x, y) in images) == (c == d == 0 and
                                          deg(a) < (m+1)//2 and deg(b) < m//2)
        print("image", m, deg(i), len(images), flush=True)
    primes = sorted(p for p in ps if deg(p) == 4)
    raw = cut = zeros = 0
    for a in range(1 << 11):
        x, y = (odd(mul(i, a ^ 1)) for i in (11, 13))
        t = sum(mod(x, p) == 0 for p in primes)*sum(mod(y, p) == 0 for p in primes)
        raw += t
        cut += t if x*y else 0
        zeros += x*y == 0
    assert 0 < cut < raw == len(primes)**2 * 8 and zeros
    print("moments /2048", raw, cut, "zero union", zeros, flush=True)
    mu, ps = sieve(12)
    cases = 0
    for i, c, d, a, h in product((11, 13), (7, 19), (1, 2), mon(5), (1, 20, 97)):
        b, e = mul(c, sq(d)), mul(c, d)
        f = mul(a, b) ^ h
        if not inv(h, b):
            continue
        w = mul(e, odd(mul(i, a))) ^ odd(mul(mul(i, c), h))
        assert sq(w) == der(mul(mul(i, c), f))
        assert (mod(w, i) == 0) == (mod(f, i) == 0)
        cases += 1
    print("freeze", cases, flush=True)
    for s in (0, 1):
        fs = [f for f in mon(12) if not s or (f & 2048) == 0]
        pairs = [mul(p, q) for p in ps if 4 < deg(p) <= 6 for q in ps
                 if p <= q and deg(p)+deg(q) == 12 and
                 (not s or not (mul(p, q) & 2048))]
        rough = [f for f in fs if all(mod(f, p) for p in ps if deg(p) <= 4)]
        assert sorted(pairs + [p for p in fs if p in ps]) == rough
        sf = sum(mu[f ^ 20]**2 for f in pairs)
        terms = [sum(mu[r] for f in pairs for r in mon(k) if not mod(f ^ 20, sq(r)))
                 for k in range(7)]
        assert sum(terms) == sf
        print("rough", s, len(pairs), sf, terms, flush=True)


def dispersion():
    mu, ps = sieve(10)
    # U,V monic octics, P=T^3+T+1. Fix Y mod T optionally.
    for twist in (0, 1):
        m = 10 + twist
        size = 1 << m
        ss = main = rows = spike = 0
        for b in mon(10):
            if not mu[b] or not inv(b, 22):
                continue
            q = b << twist
            a = mul(odd(b << 1) ^ (b if twist else 0), inv(11, q))
            a = mod(a, q)
            direct = complete = units = 0
            for x in range(1, size):
                z = inv(x, q)
                if not z:
                    continue
                units += 1
                y = mod(mul(a, z), q)
                direct += deg(x) == deg(y) == 8
                # Sum the dual rectangles before summing over units.
                def fourier(v):
                    return sum((-1)**(mod(mul(v ^ 256, f), q) >> (m-1))
                               for f in range(1 << (m-8)))
                complete += fourier(x)*fourier(y)
            assert complete == (direct + int(red))*2**(2*m-16), (b, direct, complete)
            err = direct - units*2.0**(16-2*m)
            ss += err*err
            main += (units*2.0**(16-2*m))**2
            rows += 1
            spike = max(spike, abs(err))
        assert rows and ss
        print("dispersion", twist, rows, ss, main, spike, flush=True)


def constants():
    # Solve (s f exp(-gamma))'=F(s-1) exp(-gamma), and the two companions.
    # Taylor expansion about the left endpoint. Split each unit into halves.
    def solve(x, steps):
        t = 1/steps
        def value(a, y):
            z = 0
            for v in reversed(a):
                z = z*y + v
            return z
        data = [([0.], [2.], [1.])]*steps
        for j in range(steps, int((x-1)*steps)+1):
            new = []
            for i in (0, 1, 2):
                a = [value(data[-1][i], t)]
                src = data[j-steps][(1, 0, 2)[i]]
                if i != 1 or j >= 2*steps:
                    c = 0
                    for k in range(36):
                        c = ((src[k] if k < len(src) else 0)-c)/(j*t)
                        a.append(c/(k+1))
                new.append(a)
            data.append(new)
        return [value(a, x-1-int((x-1)*steps)*t) for a in data[-1]]
    x, z = .331, .056
    for step in (4, 8):
        loss = solve(1/z, step)[2]-solve(x/z, step)[0]/x
        def tail(y):
            return log((1-y)/y)+sum(log((1-2*u)/u)/(u*(1-u))
                for u in [y+(k+.5)*(1/3-y)/4096 for k in range(4096)])*(1/3-y)/4096
        print("sieve", step, loss, tail(x), loss+tail(x), tail(1/3-.001), flush=True)
        assert tail(1/3-.001) < .70514


def run(task):
    task()


if __name__ == "__main__":
    with ProcessPoolExecutor(max_workers=2) as pool:
        list(pool.map(run, (algebra, dispersion) if red else (algebra, dispersion, constants)))
