"""Exact F_3 census. Coefficients and polynomial codes are low digit first."""
from itertools import product
from math import comb
from concurrent.futures import ThreadPoolExecutor
import numpy as np


def digits(x, n):
    return [(x // 3**i) % 3 for i in range(n)]


def rem(f, p):
    f = f.copy()
    d = len(p) - 1
    for i in range(len(f)-1, d-1, -1):
        for j in range(d):
            f[i-d+j] = (f[i-d+j] - f[i]*p[j]) % 3
    return f[:d]


def primes(h):
    ps = []
    for d in range(1, h+1):
        for v in product(range(3), repeat=d):
            p = [*v, 1]
            if all(any(rem(p, q)) for q in ps if 2*(len(q)-1) <= d):
                yield p
                ps.append(p)


def mul(p, q):
    return (np.convolve(p, q) % 3).tolist()


def multiples(p, n, active):
    # Free high coefficients determine the low d digits for a multiple.
    d = len(p)-1
    assert active[:d] == list(range(d))
    high = active[d:]
    lo = np.array(rem([0]*n+[2], p), dtype=np.int32)[None, :]
    for j in high:
        step = rem([0]*j+[2], p)
        lo = np.concatenate([lo, (lo+step)%3, (lo+np.multiply(2, step))%3])
    return np.arange(len(lo))*3**d + lo @ (3**np.arange(d))


def census(n):
    k = n//3
    M = 2*k-1
    active = [i for i in range(n) if i <= M+1 or i%3 == 0]
    size = 3**len(active)
    count = np.zeros(size, np.int8)
    deg = np.zeros_like(count)
    sq = np.zeros_like(count)
    lam = np.zeros_like(count)
    Qs = [(0, np.arange(size), [1])]
    for p in primes(n//2):
        d = len(p)-1
        ix = multiples(p, n, active)
        count[ix] += 1
        deg[ix] += d
        if d <= k-1:
            Qs += [(e+d, np.intersect1d(ix, b, assume_unique=True), mul(q,p))
                   for e, b, q in Qs if e+d <= k-1]
        if 2*d <= M+2:
            sq[multiples(mul(p, p), n, active)] = 1
        else:
            # Large square: test the quotient by p on the multiples.
            a = np.zeros((n+1, len(ix)), dtype=np.int16)
            a[active] = digits(ix, len(active))
            a[n] = 1
            for j in range(n, 2*d-1, -1):
                for h, c in enumerate(mul(p, p)[:-1]):
                    if c:
                        a[j-2*d+h] = (a[j-2*d+h]-c*a[j]) % 3
            sq[ix[~a[:2*d].any(axis=0)]] = 1
        if n%d == 0:
            power = [1]
            for _ in range(n//d):
                power = mul(power, p)
            if all(i in active or not power[i] for i in range(n)):
                lam[sum(power[i]*3**j for j, i in enumerate(active))] = d
    lam[count == 0] = n
    mu = (1-sq)*(1-2*((count+(deg<n))%2))
    i = np.arange(size)
    shift = i+1-3*(i%3 == 2)
    prev = i-1+3*(i%3 == 0)
    D = sum(((i//3**active.index(h))%3)*3**j
            for j,h in enumerate(t for t in active if t%3))
    assert np.all(mu[lam == n] == -1)
    assert np.all(mu[(lam > 0) & (lam < n)] == 0)
    assert np.all(np.bincount(D) == 3**k)
    positions = [h for h in active if h%3]
    row = np.arange(size//3**k)
    coeff = digits(row,len(positions))
    trans = sum(3**j*(sum(comb(l,h)*c for l,c in zip(positions,coeff))%3)
                for j,h in enumerate(positions))
    assert np.array_equal(trans[trans[trans]],row)
    fixed = trans == row
    out = [f'n M size slices primes Lambda twins sumMu pair Jprime',
           f'{n} {M} {size} {size//3**k} {sum((lam==n).astype(int).tolist())} '
           f'{lam.sum()} {np.sum((lam==n)&(lam[shift]==n))} {mu.sum()} '
           f'{(mu*mu[shift]).sum()} {mu[shift][lam==n].sum()}',
           'd #Q sumJ L1 triangle sumJ^2 sumJD^2 sumTerms^2 ratio orbitEnergy orbitRatio']
    for d in range(k):
        N = S = L = T = E = B = C = O = 0
        for e, b, q in Qs:
            if e != d:
                continue
            a = prev[b]
            t = (lam[a]*mu[b]).astype(np.int64)
            u = np.bincount(D[a], weights=t).astype(np.int64)
            J = int(u.sum())
            N += 1
            S += J
            L += abs(J)
            T += abs(u).sum()
            E += J*J
            B += u@u
            C += t@t
            O += u@u
            if d == 0 or (d == 3 and q[1:] == [2,0,1]):
                assert np.array_equal(u[trans],u)
                O += 2*(u[~fixed]@u[~fixed])
        assert N == (1 if d == 0 else 3 if d == 1 else 2*3**(d-1))
        out.append(f'{d} {N} {S} {L} {T} {E} {B} {C} {(E/B)**0.5:.4f} {O} {(E/O)**0.5:.4f}')
    return '\n'.join(out)


if __name__ == '__main__':
    with ThreadPoolExecutor(max_workers=2) as pool:
        for report in pool.map(census, (15, 12, 9)):
            print(report)
