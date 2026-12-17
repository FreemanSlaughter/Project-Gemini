"""Every monic split, including singular and empty restrictions."""
import os
import sys
from concurrent.futures import ThreadPoolExecutor
from math import sqrt

for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[name] = "1"
import numpy as np


def product(a, b):
    z = 0
    for i in range(17):
        z ^= ((a >> i) & 1) * (b << i)
    return z


def sieve():
    mu = np.ones(1 << 17, dtype=np.int64)
    omega = np.zeros_like(mu)
    primes = []
    for p in range(2, len(mu)):
        if omega[p]:
            continue
        primes.append(p)
        d = p.bit_length() - 1
        mu[p] = -1
        omega[p] = 1
        if d == 16:
            continue
        x = p
        for e in range(1, 16 // d + 1):
            t = np.arange(2 if e == 1 else 1, 2 << (16-e*d))
            z = product(t, x) if d <= 8 else np.array([product(int(i), x) for i in t])
            omega[z] += 1
            if e == 1:
                mu[z] *= -1
            elif e == 2:
                mu[z] = 0
            if (e+1)*d <= 16:
                x = product(x, p)
    return mu, omega, primes


def certify(g, vals, u, corrupt=False):
    # Bound ||G U - U D||_F and sigma_min(U) by integer arithmetic.
    m = len(g)
    scale = 1 << 45
    v = np.rint(u * scale).astype(np.int64)
    w = np.rint(vals * scale).astype(np.int64).astype(object)
    if corrupt:
        w[-1] += scale
    a = np.rint(u * (1 << 25)).astype(np.int64)
    assert abs(a.T @ a - (1 << 50)*np.eye(m,dtype=np.int64)).sum(1).max() < 1 << 48
    # G has row 1-norm at most 65536, so Gv fits int64.
    r = (g @ v).astype(object)*scale - v.astype(object)*w
    err2 = sum((r*r).ravel())
    assert 4*err2*10**14 < scale**4, "spectral residual too large"
    return sqrt(w[-1]/scale)


def translate(a):
    t = 0
    for i in range(17):
        t = t ^ (t << 1) ^ ((a >> (16-i)) & 1)
    return t


def units(x):
    return (x % 2 == 1) & (translate(x) % 2 == 1)


def split(job):
    n, h, a = job
    b = n-a
    x = np.arange(1 << a, 2 << a)
    y = np.arange(1 << b, 2 << b)
    f = product(x[:, None], y) ^ h
    m = mu[f]
    assert np.array_equal(m, m[np.ix_(translate(x)-(1<<a), translate(y)-(1<<b))])
    g = m @ m.T
    vals, u = np.linalg.eigh(g)
    top = certify(g, vals, u)
    v = u[:, -1]
    parity = v @ v[translate(x)-(1 << a)]
    assert abs(abs(parity)-1) < 1e-6 or vals[-1]-vals[-2] < 1e-6
    gu = m[np.ix_(units(x), units(y))]
    if len(gu):
        sub = gu @ gu.T
        z, t = np.linalg.eigh(sub)
        restricted = f"{certify(sub,z,t):.6f}"
    else:
        restricted = "-"
    edge = sqrt(len(x)) + sqrt(len(y))
    p = np.mean(m*m)
    mask = np.array([i & 0xaaaa == 0 for i in x])
    mass = sum(v[mask]**2)
    # Top 3 digits, projected onto the whole space of functions of them.
    digit = np.mean(v.reshape(min(8,len(v)), -1),axis=1)
    proj = digit @ digit * len(v)/len(digit)
    return (f"{a} {top:.6f} {restricted} {top/2**(n/2):.3f} "
            f"{top/edge:.3f} {top/(edge*sqrt(p)):.3f} {parity:+.1f} "
            f"{mass:.3f} {proj:.3f} {sqrt(max(0,vals[-2]))/top:.3f}")


if __name__ == "__main__":
    if "--red" in sys.argv:
        certify(np.array([[1]]), np.ones(1), np.eye(1), True)
    mu, omega, primes = sieve()
    print("a full unit full/triv full/edge adj parity sq top3 s2/s1")
    with ThreadPoolExecutor(max_workers=2) as pool:
        jobs = [(n,h,a) for h in (20,1) for n in (10,12,14,16)
                for a in range(1,n//2+1)]
        for (n,h,a), line in zip(jobs, pool.map(split,jobs)):
            if a == 1:
                p = np.array([i for i in primes if i >> n == 1])
                m = mu[p^h]
                j = (m != 0) & (omega[p^h] <= 2)
                assert mu[1<<n:2<<n].sum() == 0
                assert (mu[1<<n:2<<n]**2).sum() == 1 << (n-1)
                print("n h primes allSign N S twins", n,h,len(p),m.sum(),
                      j.sum(),m[j].sum(),sum(omega[p^h] == 1))
            print(line)
