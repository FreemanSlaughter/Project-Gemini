"""Binary polynomials in little-endian bit order."""
import sys

def deg(a):
    return a.bit_length() - 1

def div(a, b):
    q = 0
    while a and (i := deg(a) - deg(b)) >= 0:
        q ^= 1 << i
        a ^= b << i
    return q, a

def mul(a, b):
    z = 0
    while b:
        z ^= a << deg(b)
        b ^= 1 << deg(b)
    return z

def sq(a):
    return mul(a, a)

def der(a):
    return (a >> 1) & 0x5555555555555555

def inv(a, b):
    x, y = 1, 0
    while b:
        q, r = div(a, b)
        a, b, x, y = b, r, y, x ^ mul(q, y)
    return x if a == 1 else None

def formula(a, b):
    if not b or (i := inv(a, b)) is None:
        return 0, 0
    k, d = deg(a), deg(b)
    u, v = der(a), der(b)
    f = mul(u, sq(u)) << 1
    g = mul(sq(v), v) << 3
    m = sq(b)
    num = mul(a, f ^ (mul(mul(u, v), b) << 1)) ^ mul(b, g)
    res = div(mul(num, sq(i)), m)[1] >> (2*d-1) if d else 0
    den = mul(a, m)
    top = div(f, den)[1] >> (deg(den)-1)
    const = k*(k-1)//2 + k*d if k > d else 1 + d*(d-3)//2
    return (-1)**((const + res + top) % 2), top

def sieve(n):
    limit = 1 << (n+1)
    primes = []
    mu = [1]*limit
    marks = bytearray(limit)
    for p in range(2, limit):
        if marks[p]:
            continue
        primes.append(p)
        for a in range(1, limit >> deg(p)):
            z = mul(p, a)
            marks[z] = 1
            mu[z] *= -1
        if 2*deg(p) <= n:
            for a in range(1, limit >> (2*deg(p))):
                mu[mul(sq(p), a)] = 0
    return mu, set(primes)

def census(K):
    mu, primes = sieve(2*K)
    print("n count mismatches corr1 corr20 twins1 twins20")
    for n in range(5, 2*K+1):
        k = n//2
        bad = 0
        N = 1 << n
        if n <= 14:
            for a in range(0 if n%2 else 1 << k, 2 << k):
                for b in range((n%2) << k, (1+n%2) << k):
                    z = sq(a) ^ (sq(b) << 1)
                    s, top = formula(a, b)
                    if s != mu[z]:
                        if not bad:
                            print("first", a, b, z, s, top, mu[z])
                        bad += 1
        print(n, N, bad if n <= 14 else "-", *(
            sum(arr[x]*arr[x^h] for x in range(N, 2*N))
            for arr in (mu, marks_from(primes, 2*N)) for h in (1, 20)))

def marks_from(primes, n):
    z = bytearray(n)
    for p in primes:
        if p < n:
            z[p] = 1
    return z

def conductor():
    _, primes = sieve(5)
    print("degB moduli lifts tested_drops necessary_drops")
    for d in range(1,6):
        tested = needed = 0
        for b in range(1<<d,2<<d):
            m = sq(b)
            def finite(a):
                s,i = formula(a,b)
                return s*(-1)**i
            tab = []
            for x in range(1<<(2*d)):
                a = (1<<(2*d+1)) ^ x
                tab.append(finite(a))
                assert tab[-1]==finite(a^m)
            for p in sorted(primes):
                q,r = div(m,p)
                if r:
                    continue
                tested += 1
                seen = {}
                for x,s in enumerate(tab):
                    if s and seen.setdefault(div(x,q)[1],s)!=s:
                        needed += 1
                        break
        print(d,1<<d,1<<(3*d),tested,needed)
        assert tested==needed

if __name__ == "__main__":
    if sys.argv[1]=="conductor":
        conductor()
    else:
        census(int(sys.argv[1]))
