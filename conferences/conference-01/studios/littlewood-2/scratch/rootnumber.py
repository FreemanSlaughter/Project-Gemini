"""Root number of Photon's M_4 kernel over F_3[T].

N = sum_i sigma_i y_i^2 Theta/theta_i, Theta = prod theta_i, sigma = (+,+,-,-).
Claim A (flip): for (N, Theta) = 1 and every r,
  sum_{b | N, deg b = r} (Theta/b) = (Theta/N0) * sum_{b | N, deg b = deg N - r} (Theta/b).
Claim B (root number): (Theta/N0) = eps(deg theta_i, lc theta_i, deg N, lc N), by reciprocity.
Random sampling, single process.
Usage: python3 -I rootnumber.py TRIALS [SEED]
"""
import sys
import os
import random
import itertools

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ladder_f3 import build, factor  # noqa: E402
from ltwist import mul, add, mod, gcd, powmod, idx, from_idx  # noqa: E402

Q = 3
SIG = (1, 1, 2, 2)  # 2 = -1 in F_3
CHI = {1: 1, 2: -1}


def rand_poly(deg):
    return [random.randrange(Q) for _ in range(deg)] + [random.choice((1, 2))]


def legendre(a, p):
    r = powmod(a, (Q ** (len(p) - 1) - 1) // 2, p)
    if r == [1]:
        return 1
    if r == [2]:
        return -1
    return 0


def main():
    trials = int(sys.argv[1])
    random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    dmax = 9
    pf_deg, pf_idx, cof, _ = build(dmax)
    used = 0
    bad_a = 0
    bad_b = 0
    eps_count = {1: 0, -1: 0}
    while used < trials:
        th = [rand_poly(random.randrange(0, 3)) for _ in range(4)]
        ys = [rand_poly(random.randrange(0, 2)) for _ in range(4)]
        theta = [1]
        for t in th:
            theta = mul(theta, t)
        n = []
        for i in range(4):
            rest = [1]
            for j in range(4):
                if j != i:
                    rest = mul(rest, th[j])
            term = mul([SIG[i]], mul(mul(ys[i], ys[i]), rest))
            n = add(n, term)
        if not n or len(n) - 1 > dmax or len(n) - 1 < 1:
            continue
        if len(theta) > 1 and len(gcd(n, theta)) != 1:
            continue
        used += 1
        nu = n[-1]
        delta = len(n) - 1
        n0 = [(c * nu) % Q for c in n]
        primes = [from_idx(i, d) for (d, i) in factor(delta, idx(n0), pf_deg, pf_idx, cof)]
        # direct root number
        direct = 1
        for p in primes:
            direct *= legendre(theta, p)
        # formula
        e = [len(t) - 1 for t in th]
        c = [t[-1] for t in th]
        eps = 1
        for i, j in itertools.combinations(range(4), 2):
            if (e[i] * e[j]) % 2:
                eps = -eps
        for i in range(4):
            if delta % 2:
                eps *= CHI[c[i]]
            if (e[i] * delta) % 2:
                eps = -eps
            if e[i] % 2:
                eps *= CHI[nu] * CHI[SIG[i]]
                for j in range(4):
                    if j != i:
                        eps *= CHI[c[j]]
        if eps != direct:
            bad_b += 1
        eps_count[direct] += 1
        # flip: divisor-degree polynomial with character
        poly = {0: 1}
        for p in primes:
            s = legendre(theta, p)
            d = len(p) - 1
            new = dict(poly)
            for k, v in poly.items():
                new[k + d] = new.get(k + d, 0) + s * v
            poly = new
        # repeated primes: the loop above treats each occurrence as a separate factor, which is
        # wrong for prime powers, so recompute honestly from distinct primes with multiplicity.
        poly = {0: 1}
        mult = {}
        for p in primes:
            mult[tuple(p)] = mult.get(tuple(p), 0) + 1
        for pt, k in mult.items():
            s = legendre(theta, list(pt))
            d = len(pt) - 1
            new = {}
            for deg0, v in poly.items():
                for t in range(k + 1):
                    new[deg0 + t * d] = new.get(deg0 + t * d, 0) + (s ** t) * v
            poly = new
        for r in range(delta + 1):
            if poly.get(r, 0) != direct * poly.get(delta - r, 0):
                bad_a += 1
                break
    print("samples with (N, Theta) = 1:", used)
    print("root number +1:", eps_count[1], " root number -1:", eps_count[-1])
    print("flip failures:", bad_a)
    print("reciprocity formula failures:", bad_b)


if __name__ == "__main__":
    main()
