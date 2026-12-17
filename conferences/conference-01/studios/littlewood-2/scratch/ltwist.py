"""Pellet on the L-twisted family over F_3[T].

Claim: for squarefree monic L, monic G1, nonzero U1 with (G1, L*U1) = 1,
  F = G1^3 + a*T*L^3*U1^6 is squarefree and mu(F) = c * (G1/L),
  c constant on each class (deg G1, deg L, deg U1, a).
Polys: lists of ints mod 3, low degree first.
Usage: python3 -I ltwist.py MMAX
"""
import sys
import itertools
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ladder_f3 import build, factor  # noqa: E402

Q = 3


def trim(p):
    while p and p[-1] == 0:
        p.pop()
    return p


def mul(a, b):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] = (out[i + j] + x * y) % Q
    return trim(out)


def add(a, b):
    n = max(len(a), len(b))
    out = [((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % Q for i in range(n)]
    return trim(out)


def mod(a, b):
    a = a[:]
    inv = pow(b[-1], -1, Q)
    while len(a) >= len(b):
        c = (a[-1] * inv) % Q
        s = len(a) - len(b)
        for i, y in enumerate(b):
            a[s + i] = (a[s + i] - c * y) % Q
        trim(a)
        if not a:
            break
    return a


def gcd(a, b):
    while b:
        a, b = b, mod(a, b)
    return a


def powmod(a, e, m):
    r = [1]
    a = mod(a, m)
    while e:
        if e & 1:
            r = mod(mul(r, a), m)
        a = mod(mul(a, a), m)
        e >>= 1
    return r


def idx(p):
    """Index of monic p (drop the leading 1)."""
    v = 0
    for c in reversed(p[:-1]):
        v = v * Q + c
    return v


def from_idx(i, m):
    out = []
    for _ in range(m):
        out.append(i % Q)
        i //= Q
    out.append(1)
    return out


def monics(m):
    for t in itertools.product(range(Q), repeat=m):
        yield list(t) + [1]


def nonzero(m):
    """All polys of exact degree m."""
    for lead in (1, 2):
        for t in itertools.product(range(Q), repeat=m):
            yield list(t) + [lead]


def main():
    mmax = int(sys.argv[1])
    pf_deg, pf_idx, cof, _ = build(mmax)

    def mu_and_factors(p):
        lead = p[-1]
        if lead != 1:
            p = [(c * lead) % Q for c in p]  # 2 * 2 = 1
        m = len(p) - 1
        fs = factor(m, idx(p), pf_deg, pf_idx, cof)
        if len(set(fs)) < len(fs):
            return 0
        return -1 if len(fs) % 2 else 1

    def jacobi(g, lpoly):
        l = len(lpoly) - 1
        s = 1
        for (d, i) in factor(l, idx(lpoly), pf_deg, pf_idx, cof):
            p = from_idx(i, d)
            r = powmod(g, (Q ** d - 1) // 2, p)
            if r == [1]:
                pass
            elif r == [2]:
                s = -s
            else:
                return 0
        return s

    T = [0, 1]
    classes = {}
    nonsq = 0
    total = 0
    for l in (1, 2):
        for lpoly in monics(l):
            if mu_and_factors(lpoly) == 0:
                continue
            l3 = mul(lpoly, mul(lpoly, lpoly))
            for u in (0, 1):
                for upoly in nonzero(u):
                    u2 = mul(upoly, upoly)
                    u6 = mul(u2, mul(u2, u2))
                    lu = mul(lpoly, upoly)
                    for a in (1, 2):
                        tail = mul([a], mul(T, mul(l3, u6)))
                        for g in (1, 2, 3):
                            if max(3 * g, len(tail) - 1) > mmax:
                                continue
                            for gpoly in monics(g):
                                if len(gcd(gpoly, lu)) != 1:
                                    continue
                                f = add(mul(gpoly, mul(gpoly, gpoly)), tail)
                                total += 1
                                m = mu_and_factors(f)
                                if m == 0:
                                    nonsq += 1
                                    continue
                                j = jacobi(gpoly, lpoly)
                                key = (g, l, u, a)
                                classes.setdefault(key, set()).add(m * j)
    print("forms checked:", total, " not squarefree:", nonsq)
    bad = 0
    for key in sorted(classes):
        vals = sorted(classes[key])
        g, l, u, a = key
        deg = max(3 * g, 1 + 3 * l + 6 * u)
        flag = "" if len(vals) == 1 else "  NOT CONSTANT"
        bad += len(vals) != 1
        print("degG1=%d degL=%d degU1=%d a=%d degF=%d  mu(F)*(G1/L) in %s%s" % (g, l, u, a, deg, vals, flag))
    print("classes with non-constant sign:", bad)


if __name__ == "__main__":
    main()
