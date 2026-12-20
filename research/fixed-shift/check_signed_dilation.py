#!/usr/bin/env python3
"""Rational certificates and finite identities for signed-dilation.tex."""
from fractions import Fraction as F
from math import isqrt

# c, A, B, C, with prime weight t(A-Bt) and pair weight Ctu.
ROWS = [
    ("0.50", "1", "0.42", "0"),
    ("0.75", "1", "0.60", "0"),
    ("0.90", "1", "0.60", "0"),
    ("0.99", "1", "0.57", "0"),
    ("0.50", "1.62", "2.10", "-1.23"),
    ("0.75", "1.36", "1.27", "-0.59"),
    ("0.90", "1.28", "1.04", "-0.40"),
    ("0.99", "1.24", "0.93", "-0.30"),
]


def log_est(x):
    v = (x - 1) / (x + 1)
    assert abs(v) <= F(1, 3)
    return 2 * sum(v**j / j for j in range(1, 80, 2))


def gram(c, A, B, C):
    """Evaluate Q using monomial antiderivatives. All arguments rational."""
    lc = log_est(c)

    def power(j):
        return c**(j + 1) / (j + 1)

    def log_power(j):
        return power(j) * (lc - F(1, j + 1))

    def plus(j, x=c):
        # Integral of t^j log(1+t) from 0 to x.
        q = log_est(1 + x)
        r = q
        for i in range(1, j + 2):
            r = x**i / i - r
        return (x**(j+1) * q - r) / (j + 1)

    P = [A, C/2 - B]
    linear = sum(p*(power(j)-power(j+1)) for j, p in enumerate(P))
    disjoint = 2*sum(p*q*(log_power(i+j+1)/(j+1) +
                          power(i+j+1)*plus(j, F(1)))
                     for i, p in enumerate(P) for j, q in enumerate(P))
    diagonal = sum(z*(plus(j)-log_power(j))
                   for j, z in enumerate([0, A*A, -2*A*B, B*B+C*C/12]) if j)
    mixed = 2*C*sum(f*(c*plus(j)-plus(j+1)-c*lc*power(j)+log_power(j+1)
                         + c*power(j)-power(j+1))
                    for j, f in enumerate([A, -B], 1))
    overlap = C*C*(c*plus(2)-plus(3)-log_power(3)/3
                   - power(3)*sum(z*plus(j, F(1)) for j, z in enumerate([1,-2,1])))
    return F(1, 2) - 2*linear - disjoint + diagonal + mixed + overlap


def finite():
    # Direct sums over k and an independent loop over prime successors.
    limit = 30000
    least = list(range(limit+1))
    for p in range(2, isqrt(limit)+1):
        if least[p] == p:
            for i in range(p*p, limit+1, p):
                least[i] = min(p, least[i])
    mu = [0, 1]
    for n in range(2, limit+1):
        v = n//least[n]
        mu.append(0 if v % least[n] == 0 else -mu[v])
    total = 0
    for X in [500, 2311, 15000]:
        for y in [2, 5, 13]:
            K = isqrt(X)+1
            R = (X-1)//K
            H = [0]*(2*X+1)
            for m in range(1, 2*X+1):
                if m > 1 and least[m] <= y:
                    continue
                for k in range((X+1)//m+1, 2*X//m+1):
                    if (k == 1 or least[k] > y) and least[m*k-2] == m*k-2:
                        H[m] += mu[k]
            for d in range(2, R+1):
                left = sum(H[d:K*d+1:d])
                tail = 0
                for p in range(X, 2*X-1):
                    n = p+2
                    if least[p] != p or least[n] <= y or n % d:
                        continue
                    tail += sum(mu[k] for k in range(1, (n-1)//(K*d)+1)
                                if n % (k*d) == 0)
                assert left == -tail, (X, y, K, d)
                total += 1
    print("Exact signed divisor identities passed", total)


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    finite()
    # gamma > H_100 - log(100) - 1/200, using log(100) = 7 log 2 + log(25/32).
    g = sum(F(1, j) for j in range(1, 101)) - 7*log_est(F(2)) - log_est(F(25,32))
    g -= F(1, 200) + F(1,10**30)
    term = value = F(1)
    for j in range(1, 14):
        term = term*g/j
        value += term
    assert value > F("1.7810")
    print("Certified lower bound for exp(gamma) 1.7810")
    print("c A B C    Q upper    gain lower    ceiling for 0.077503    ceiling for 0.018")
    for row in ROWS:
        c, A, B, C = map(F, row)
        Q = gram(c, A, B, C) + F(1,10**25)
        Q = F(int(Q*10**6)+1, 10**6)
        gain = F(1,2)/Q
        def ceiling(target):
            return int(4*F("1.7810")*(1-F(target))**2/Q*100)/100
        print(*row, f"   {float(Q):.6f}    {int(gain*100)/100:.2f}",
              f"          {ceiling('0.077503'):.2f}                  {ceiling('0.018'):.2f}")
    print("Finite tests do not prove any asymptotic moment bound.")


if __name__ == "__main__":
    main()
