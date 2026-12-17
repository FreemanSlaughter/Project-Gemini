"""Exact small-degree certificates for letter 19. Coefficients run low first."""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import comb
import sys
import warnings

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import coo_matrix
from sympy import Poly, divisors, mobius, symbols


def shifted(h, b, p):
    return tuple(sum(comb(j, i)*b**(j-i)*h[j] for j in range(i, len(h))) % p
                 for i in range(len(h)))


def scaled(h, a, p):
    return tuple(x*a % p for x in h)


def primes(p, n):
    """Sieve one low block per high prefix per small monic prime."""
    mask = np.ones(p**n, dtype=bool)
    for d in range(1, n//2+1):
        small = primes(p, d)
        powers = p**np.arange(d)
        digits = np.arange(p**d)[:, None] // powers % p
        for i in np.flatnonzero(small):
            div = digits[i]
            times_t = (np.roll(digits, 1, axis=1) - digits[:, -1:] * div) % p
            times_t[:, 0] = -digits[:, -1]*div[0] % p
            transition = times_t @ powers
            prefix = np.array([1], dtype=np.int32)
            for _ in range(n-d):
                base = transition[prefix]
                prefix = (base[:, None] - base[:, None]%p +
                          (base[:, None]+np.arange(p))%p).astype(np.int32).ravel()
            low = (-digits % p) @ powers
            for _ in range(d):
                low = low[transition]
            mask.reshape(-1, p**d)[np.arange(len(prefix)), low[prefix]] = False
    assert mask.sum() == sum(int(mobius(k))*p**(n//k) for k in divisors(n))//n
    return mask


def mu(g):
    factors = g.factor_list()[1]
    return 0 if any(e > 1 for _, e in factors) else (-1)**len(factors)


def converse():
    t = symbols("t")
    for term, twist in [(1, (t-1)**2), (t, t*t+3)]:
        phi = Poly(t**3+term, t, modulus=7)
        D = Poly(twist, t, modulus=7)
        count = 0
        for n in (1, 2, 3):
            for v in product(range(7), repeat=n):
                f = Poly.from_list([1]+list(v), t, modulus=7)
                sign = mu(f)
                if sign:
                    residue = int(f.resultant(D)) % 7
                    char = {0: 0, 1: 1, 6: -1}[pow(residue, 3, 7)]
                    assert mu(f.compose(phi)) == sign*char
                    count += 1
        print("cubic law", phi.as_expr(), count)


def arithmetic():
    for p, m in [(3, 2), (3, 4), (5, 2)]:
        counts = []
        for n in [m, p*m]:
            rows = primes(p, n).reshape(-1, p)
            counts.append([int((rows & np.roll(rows, -c, axis=1)).sum())
                           for c in range(1, p)])
        for a, b in zip(*counts):
            assert a % p == 0 and (b+a//p) % p == 0
        print("scale", p, m, counts, flush=True)
    t = symbols("t")
    for p in (3, 5):
        f = Poly(t**2+t**p+t**(p*p), t, modulus=p)
        assert f.gcd(f.diff()).degree() == 1
        print("diagonal gcd", p, f.gcd(f.diff()).as_expr())
        for lead in (1, 2):
            linear = Poly(t+t**p+lead*t**(p*p), t, modulus=p)
            sign = 1 if pow(lead, (p-1)//2, p) == 1 else -1
            for m in (1, 2):
                for v in product(range(p), repeat=m):
                    f = Poly.from_list([1]+list(v), t, modulus=p)
                    assert mu(f.compose(linear)) == sign**m * mu(f)
    from sympy.polys.galoistools import gf_pow_mod
    from sympy import ZZ
    for n in (4, 8):
        rows = primes(3, n).reshape(-1, 3)
        for j in np.flatnonzero((rows & np.roll(rows, -1, axis=1)).ravel()):
            v = [int(j)//3**i % 3 for i in range(n)]
            pair = [Poly.from_list([1]+v[:0:-1]+[(v[0]+i)%3], t, modulus=3)
                    for i in (0, 1)]
            residues = [gf_pow_mod([1, 0], (3**n-1)//5,
                                    g.all_coeffs(), 3, ZZ) for g in pair]
            if all(r != [1] for r in residues):
                assert all(g.is_irreducible for g in pair)
                print("seed", pair[0].as_expr(), residues)
                return
    raise AssertionError("no seed")


def bootstrap(p, n, target_w=False):
    """Eliminate G1 cells by their termwise definitions and equal twin cells by union."""
    shifts = list(product(range(p), repeat=n))
    cells = [(h, a) for h in shifts[1:] for a in range(1, p) if (a+h[0]) % p]
    parent = {c: c for c in cells}
    def root(c):
        while c != parent[c]:
            parent[c] = parent[parent[c]]
            c = parent[c]
        return c
    for h, a in cells:
        c = root((h, a))
        forms = [(scaled(h, -1, p), (a+h[0]) % p)]
        for u in range(2, p):
            forms.append((tuple(x*pow(u, i-n, p)%p for i, x in enumerate(h)),
                          a*pow(u, -n, p)%p))
        if h[0] == 0:
            forms.append(((0,)+scaled(h[:0:-1], pow(a, -1, p), p), pow(a, -1, p)))
        for form in forms:
            parent[root(form)] = root(c)
    ids = {r: i for i, r in enumerate(sorted({root(c) for c in cells}))}
    def cell(h, a):
        return ids[root((h, a))]
    def total(h):
        return Counter(cell(h, a) for a in range(1, p) if (a+h[0]) % p)
    rows, rhs = [], []
    def equation(left, right, value=0):
        line = left.copy()
        line.subtract(right)
        if any(line.values()):
            rows.append(line)
            rhs.append(value)
        else:
            assert value == 0
    mean = Counter()
    fixed = {}
    for h in shifts[1:]:
        s = total(h)
        mean.update(s)
        k = shifted(h, 1, p)
        if h != k:
            equation(s, total(k))
            continue
        f = 0
        if n % p == 0:
            m = n//p
            # In these cases m<=2. h=b+u*(T^p-T).
            b, u = h[0], h[p] if p < n else 0
            for coeff in product(range(p), repeat=m):
                other = list(coeff)
                other[0] = (other[0]+b)%p
                if m == 2:
                    other[1] = (other[1]+u)%p
                def good(v):
                    return v[-1] != 0 and (m == 1 or pow((v[1]**2-4*v[0])%p,
                                                         (p-1)//2, p) == p-1)
                f += int(good(coeff) and good(other))
        fixed[h] = f % p
    # Identify translated Goldbach totals at distinct rational roots of A.
    @lru_cache(None)
    def gold(A, alpha):
        g = A[:0:-1]
        return Counter(cell(scaled(g, u, p), -alpha*u % p) for u in range(1, p))
    for tail in product(range(p), repeat=n-1):
        A = (0,)+tail+(1,)
        for b in range(1, p):
            k = shifted(A, b, p)
            if k[0] == 0 and k < A:
                for alpha in range(2, p):
                    equation(gold(A, alpha), gold(k, alpha))
    N = sum(int(mobius(k))*p**(n//k) for k in divisors(n))//n
    equation(mean, Counter(), N*(N-1))
    width = len(ids)
    for h, r in fixed.items():
        equation(total(h), Counter({width: p}), r)
        width += 1
    lower = rhs.copy()
    totals = {tuple(sorted(total(h).items())) for h in shifts[1:]}
    for entries in sorted(totals):
        rows.append(dict(entries))
        rhs.append(N)
        lower.append(0)
    ii, jj, vv = zip(*[(i, j, v) for i, row in enumerate(rows)
                          for j, v in row.items() if v])
    matrix = coo_matrix((vv, (ii, jj)), shape=(len(rhs), width)).tocsc()
    obj = np.zeros(width)
    target_shift = (1,)+(0,)*(n-1)
    if target_w:
        target_shift = tuple((int(i == p)-int(i == 1)) % p for i in range(n))
    for i, v in total(target_shift).items():
        obj[i] = v
    # Seek the smallest residue first. An integer point there proves optimality.
    target = fixed[target_shift]
    constraints = [LinearConstraint(matrix, lower, rhs), LinearConstraint(obj, target, target)]
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        result = milp(np.zeros(width), integrality=np.ones(width),
                      bounds=Bounds(0, N), constraints=constraints,
                      options={"threads": 1, "mip_rel_gap": 0})
    if not result.success:
        raise RuntimeError(result.message)
    point = np.rint(result.x).astype(np.int64)
    values = matrix @ point
    assert np.all(values >= lower) and np.all(values <= rhs) and int(obj @ point) == target
    assert point.min() >= 0 and point.max() <= N
    print("minimum", p, n, target, "columns", width, "rows", len(rhs), flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "arithmetic":
        arithmetic()
    elif sys.argv[1] == "converse":
        converse()
    elif sys.argv[1] == "census":
        for p, ns in [(3, range(4, 8)), (5, range(3, 6))]:
            for n in ns:
                rows = primes(p, n).reshape(-1, p)
                print(p, n, [int((rows & np.roll(rows, -c, axis=1)).sum())
                             for c in range(1, p)])
                if (p, n) == (3, 6):
                    grid = rows.reshape((p,)*n)
                    translated = np.roll(grid, (-1, 1), axis=(n-1-p, n-2))
                    print("W actual", int((grid & translated).sum()))
    else:
        bootstrap(*map(int, sys.argv[1:3]), target_w=sys.argv[3:] == ["W"])
