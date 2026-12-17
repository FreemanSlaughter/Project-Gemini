"""Twin Chowla sum over F_3[T] and its split into derivative fibers.

usage: python3 twin_chowla_fibers.py n

mu on all monic f of degree n by a sieve. Then
  T_1 = sum_f mu(f) mu(f + 1),   T_T = sum_f mu(f) mu(f + T).
f and f + 1 share the derivative. A fiber fixes the coefficients of f at
exponents 1, 2 mod 3 and varies those at exponents 0 mod 3 below n, so it
fixes f' and is closed under f -> f + 1. S(fiber) = sum over the fiber of
mu(f) mu(f + 1). R = sum_fibers S^2 / #{f : mu(f) mu(f+1) != 0}.
R = 1 is white noise. R = L (fiber length) is full coherence.

Sanity checks asserted: sum mu = 0, squarefree count 3^n - 3^(n-1),
irreducible count against the necklace formula.
"""
import sys
import numpy as np


def divides(p, c):
    r = list(c)
    dp = len(p) - 1
    for i in range(len(r) - 1, dp - 1, -1):
        q = r[i]
        if q:
            for j in range(dp + 1):
                r[i - dp + j] = (r[i - dp + j] - q * p[j]) % 3
    return not any(r[:dp])


def irreducibles(kmax):
    irr = []
    for k in range(1, kmax + 1):
        new = []
        for i in range(3 ** k):
            c = [(i // 3 ** j) % 3 for j in range(k)] + [1]
            if not any(divides(p, c) for p in irr if 2 * (len(p) - 1) <= k):
                new.append(c)
        irr.extend(new)
    return irr


def monic_digits(e):
    N = 3 ** e
    x = np.arange(N, dtype=np.int64)
    D = np.empty((N, e + 1), dtype=np.int16)
    for j in range(e):
        D[:, j] = x % 3
        x //= 3
    D[:, e] = 1
    return D


def multiples(P, n, pow3):
    """Indices (low n digits) of P * g over monic g of degree n - deg P."""
    k = len(P) - 1
    G = monic_digits(n - k)
    F = np.zeros((G.shape[0], n + 1), dtype=np.int16)
    for i, pi in enumerate(P):
        if pi:
            F[:, i:i + n - k + 1] += pi * G
    F %= 3
    return F[:, :n].astype(np.int64) @ pow3


def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] = (r[i + j] + x * y) % 3
    return r


def trim(a):
    a = list(a)
    while a and a[-1] == 0:
        a.pop()
    return a


def prem(a, b):
    a = trim(a)
    db = len(b) - 1
    inv = b[-1]
    while a and len(a) - 1 >= db:
        q = (a[-1] * inv) % 3
        s = len(a) - 1 - db
        for j in range(db + 1):
            a[s + j] = (a[s + j] - q * b[j]) % 3
        a = trim(a)
    return a


def pgcd(a, b):
    a, b = trim(a), trim(b)
    while b:
        a, b = b, prem(a, b)
    return a


def necklace(n):
    def mob(d):
        m, p, x = 1, 2, d
        while p * p <= x:
            if x % p == 0:
                x //= p
                if x % p == 0:
                    return 0
                m = -m
            p += 1
        return -m if x > 1 else m
    return sum(mob(d) * 3 ** (n // d) for d in range(1, n + 1) if n % d == 0) // n


def main():
    n = int(sys.argv[1])
    N = 3 ** n
    pow3 = np.array([3 ** j for j in range(n)], dtype=np.int64)
    irr = irreducibles(n // 2)
    mu = np.ones(N, dtype=np.int8)
    rem = np.full(N, n, dtype=np.int16)
    for P in irr:
        k = len(P) - 1
        idx = multiples(P, n, pow3)
        mu[idx] *= -1
        rem[idx] -= k
    for P in irr:
        if 2 * (len(P) - 1) <= n:
            mu[multiples(pmul(P, P), n, pow3)] = 0
    mu[(rem > 0) & (mu != 0)] *= -1

    assert int(mu.sum()) == 0, "sum mu != 0"
    assert int(np.count_nonzero(mu)) == N - N // 3, "squarefree count"
    irr_mask = (rem == n)
    assert int(irr_mask.sum()) == necklace(n), "irreducible count"

    idx = np.arange(N, dtype=np.int64)
    d0 = idx % 3
    idx1 = idx - d0 + (d0 + 1) % 3
    d1 = (idx // 3) % 3
    idxT = idx - 3 * d1 + 3 * ((d1 + 1) % 3)
    m = mu.astype(np.int64)
    prod1 = m[idx] * m[idx1]
    prodT = m[idx] * m[idxT]
    T1 = int(prod1.sum())
    TT = int(prodT.sum())
    nz1 = int(np.count_nonzero(prod1))

    key = idx.copy()
    mfree = 0
    for j in range(0, n, 3):
        key -= ((idx // 3 ** j) % 3) * 3 ** j
        mfree += 1
    L = 3 ** mfree
    keys, inv = np.unique(key, return_inverse=True)
    S = np.bincount(inv, weights=prod1.astype(np.float64))
    Z = np.bincount(inv, weights=(prod1 != 0).astype(np.float64))
    nfib = len(S)

    # split by g = gcd(f_1, f_2). f' = f_1^3 - T f_2^3 is squarefree iff g = 1.
    degg = np.empty(nfib, dtype=np.int64)
    thirds = []
    for i, k in enumerate(keys):
        dig = [(int(k) // 3 ** j) % 3 for j in range(n)] + [1]
        f1 = dig[1::3]
        f2 = dig[2::3]
        thirds.append((f1, f2))
        degg[i] = len(pgcd(f1, f2)) - 1
    for name, sel in (("gcd(f_1, f_2) = 1", degg == 0), ("gcd(f_1, f_2) != 1", degg != 0)):
        if sel.any():
            print(f"  {name}: fibers = {int(sel.sum())}  "
                  f"R = {float((S[sel] ** 2).sum()) / float(Z[sel].sum()):.4f}  "
                  f"max |S| = {int(np.abs(S[sel]).max())}")
    for i in np.argsort(-np.abs(S))[:3]:
        print(f"  top fiber: S = {int(S[i])}  nonzero = {int(Z[i])}  "
              f"f_1 = {thirds[i][0]}  f_2 = {thirds[i][1]}  deg gcd = {int(degg[i])}")
    R = float((S ** 2).sum()) / nz1
    twins = int((irr_mask[idx] & irr_mask[idx1]).sum())

    print(f"n = {n}  N = 3^n = {N}  irreducibles = {int(irr_mask.sum())}")
    print(f"T_1 = {T1}  T_1/N = {T1 / N:.5f}  T_1/sqrt(N) = {T1 / N ** 0.5:.3f}")
    print(f"T_T = {TT}  T_T/N = {TT / N:.5f}  T_T/sqrt(N) = {TT / N ** 0.5:.3f}")
    print(f"nonzero products (shift 1) = {nz1}  density = {nz1 / N:.4f}")
    print(f"fibers = {nfib}  length L = {L}")
    print(f"R = sum S^2 / nonzero = {R:.4f}   (white noise 1, coherent {L})")
    print(f"max |S| = {int(np.abs(S).max())}  max |S|/sqrt(L) = {np.abs(S).max() / L ** 0.5:.3f}")
    print(f"twin irreducible f, f+1: {twins}   N/n^2 = {N / n ** 2:.1f}")


if __name__ == "__main__":
    main()
