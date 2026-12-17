"""Local transforms, spacing and frozen derivative factor counts."""
import sys
from concurrent.futures import ThreadPoolExecutor
from math import log, sqrt
from type2_svd import np, product, sieve, units


def field(p, d):
    q = p**d
    # Multiplication by T, with a trial relation for T^d.
    h = q//p
    for c in range(1, q):
        if not c % p:
            continue
        digits = [(c//p**i) % p for i in range(d)]
        x = 1
        power = []
        while True:
            power.append(x)
            a, b = divmod(x, h)
            x = p*b
            if a:
                if p == 2:
                    x ^= c
                else:
                    x = sum(((x//p**i+a*t) % p)*p**i for i,t in enumerate(digits))
            if x == 1:
                break
        if len(power) == q-1:
            break
    assert len(power) == q-1
    return np.array(power)


def ternary(d):
    q = 3**d
    chi = np.zeros(q, dtype=int)
    chi[field(3,d)] = (-1)**np.arange(q-1)
    x = chi.reshape(-1,3)
    f = (np.roll(x,1,1)*np.roll(x,-1,1)).reshape((3,)*d)
    a = np.fft.fftn(f)
    z = np.rint(a.real).astype(np.int64).ravel()
    if "--red" in sys.argv:
        z[0] += 1
    assert max(abs(a.ravel()-z)) < 1e-6 and z@z == q*(q-2), "ternary transform"
    return f"Kl {d} {q} {sum(abs(z))} {np.mean(abs(z))/sqrt(q):.7f}"


def binary(d):
    q = 1 << d
    p = field(2,d)
    ind = np.zeros(q, dtype=int)
    ind[p] = np.arange(q-1)
    x = np.arange(q)
    v = x[:,None]
    z = np.ones((q,q),dtype=np.int64)
    out = []
    for j in range(5):
        u = v ^ ((j*3) % q)
        t = p[(3*ind[u]-ind[x^j]) % (q-1)]
        z *= np.where(x == j,0,np.where(u == 0,1,1-2*(t % 2)))
        a = z.copy()
        for i in range(2*d):
            r = a.reshape(-1,2,1 << i)
            r[:,0],r[:,1] = r[:,0]+r[:,1],r[:,0]-r[:,1]
        if "--red" in sys.argv:
            a[0,0] += 1
        assert (a*a).sum() == q**3*(q-j-1), "binary transform"
        out.append(f"{max(abs(a.ravel()))/q:.3f}")
    return f"jets {q} " + " ".join(out)


def remainder(a, b):
    while (i := a.bit_length()-b.bit_length()) >= 0:
        a ^= b << i
    return a


def spacing(primes):
    k, b = 10, 0b100011011
    d = b.bit_length()-1
    rows = []
    for t in range(4,10):
        hits = set()
        n = 0
        for q in primes:
            if q >> t != 1 or not remainder(b,q):
                continue
            y = remainder(product(b,b)<<1,q)
            for _ in range(t-1):
                y = remainder(product(y,y),q)
            m = product(b,b)
            a, c, u, v = q, m, 1, 0
            while a:
                if a.bit_length() < c.bit_length():
                    a,c,u,v = c,a,v,u
                i = a.bit_length()-c.bit_length()
                a ^= c << i
                u ^= v << i
            s = remainder(product(y,v),m)
            assert remainder(product(s,q)^y,m) == 0
            hits.add(s >> (k-t))
            n += 1
        if k+t <= 2*d:
            assert len(hits) == n
        rows.append(f"{t}/{n}/{n-len(hits)}")
    return "spacing " + " ".join(rows)


def frozen(data):
    primes, mu, b = data
    a = 16-b
    length = (a+1)//2
    h = 6
    y = np.arange((1 << (a//2)) if a%2 else 0,1 << ((a+1)//2))
    if a%2 == 0:
        y = np.arange(1 << (a//2))
    cols = np.arange(1 << b, 2 << b)
    cols = cols[units(cols) & (mu[cols] != 0)]
    v = sum(((cols >> (2*i+1)) & 1) << i for i in range(8))
    w = product(y[:,None], cols) ^ product(h,v)
    good = np.zeros(1 << 17, dtype=bool)
    for p in primes:
        t = p.bit_length()-1
        if b < t < length:
            good[product(np.arange(1,2 << (length+b-1-t)),p)] = True
    mask = good[w]
    m = int(mask.sum())
    return f"W {a} {b} {m}/{w.size} {m/w.size:.5f} log={log(length/b):.5f}"


if __name__ == "__main__":
    if "--red" in sys.argv:
        (binary if "binary" in sys.argv else ternary)(4)
    mu, _, primes = sieve()
    with ThreadPoolExecutor(max_workers=2) as pool:
        jobs = [pool.submit(ternary,d) for d in range(1,10)]
        jobs += [pool.submit(binary,d) for d in range(3,9)]
        jobs += [pool.submit(spacing,primes)]
        jobs += [pool.submit(frozen,(primes,mu,b)) for b in range(2,6)]
        for j in jobs:
            print(j.result())
