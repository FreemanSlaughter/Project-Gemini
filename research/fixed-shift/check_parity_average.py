"""Checks for A moving multiplicative cutoff at distance two.

The analytic estimates and the open parity hypotheses are not tested here.
Run with Python 3.9+ and assertions enabled. No third-party packages.
"""
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from math import comb, prod


def exp_bounds(x):
    """Positive Taylor series with a geometric majorant on the tail."""
    assert 0 <= x <= 5
    x = F(x)
    term = total = F(1)
    for j in range(1, 41):
        term *= x / j
        total += term
    return total, total + term * x / 41 / (1 - x / 42)


def enclosure(x, places=8):
    scale = 10**places
    lo = int(x[0] * scale)
    hi = int(x[1] * scale) + 1

    def fixed(n):
        return f"{n // scale}.{n % scale:0{places}d}"

    return f"[{fixed(lo)}, {fixed(hi)}]"


def parameters():
    h, B, beta, delta, t = 3, 24, F(3, 2), F(1, 40), F(9, 10)
    a0, a1 = (1 / x for x in reversed(exp_bounds(h * (1 + delta))))
    b0, b1 = (1 / x for x in reversed(exp_bounds(h * beta)))
    r0 = B * b0 * exp_bounds(1 + B * b0)[0]
    r1 = B * b1 * exp_bounds(1 + B * b1)[1]
    z0, z1 = ((1 - a + t * a)**B / t for a in (a1, a0))
    assert B * a0 > F("1.1085")
    assert r1 < F(".947")
    assert z1 < F(".995")
    assert max(r1, z1, t**(B - 1)) * exp_bounds(F(1, 200))[1] < 1
    assert h * B < 80
    # The error 3^(Bm) times a polyloglog factor divided by log Z
    # is smaller than (log Z)^(-1/16000) if B*log(3)/80 < 1-1/16000.
    assert exp_bounds(F(11, 10))[0] > 3
    assert B * F(11, 10) / 80 < 1 - F(1, 16000)
    print("h=3 B=24 beta=3/2 delta=1/40 t=9/10")
    print("Ba", enclosure((B * a0, B * a1)))
    print("r ", enclosure((r0, r1)))
    print("(1-a+ta)^B/t", enclosure((z0, z1)))
    print("c=1/200 and conditional log exponent 1/16000 verified")
    for ceiling, target in [("0.9827", 1), ("0.9227", F(".94"))]:
        gap = 1 - F(ceiling) - (F("1.017277") - target)
        assert gap == F(23, 10**6)
    print("both endpoint implications have margin 0.000023")


def coeff(m, N, j):
    return (-1)**(j - m) * comb(N, j) * comb(j - 1, m - 1)


def coefficients():
    for m in range(1, 7):
        N = 24 * m
        terms = []
        for j in range(m, N + 1):
            c = sum((-1)**(j-i) * comb(N, i) * comb(N-i, j-i)
                    for i in range(m, j + 1))
            assert c == coeff(m, N, j)
            assert abs(c) <= comb(N, m) * comb(N-m, j-m)
            terms.append(c)
        assert sum(terms) == 1 and sum(map(abs, terms)) <= 3**N
    print("exact coefficient expansion and majorants for m=1,...,6")


def factors(n):
    answer = []
    p = 2
    while p * p <= n:
        while n % p == 0:
            n //= p
            answer.append(p)
        p += 1
    if n > 1:
        answer.append(n)
    return answer


def close(lhs, rhs):
    assert abs(lhs - rhs) < D("1e-65"), (lhs, rhs)


def finite():
    # No asymptotic substitutions here. Use the exact radical correction,
    # omega rather than Omega, and the dyadic denominator throughout.
    X = 1024
    L = D(X).ln()
    h, m, N = 3, 2, 48
    moments = [D(0)] * (N + 1)
    # Expand the second primitive in the binomial basis independently
    # of the closed form in coeff(). Affine terms disappear in the sum.
    primitive = [D(0)] * (N + 1)
    for i in range(m, N + 1):
        for j in range(i, N + 1):
            primitive[j] += (D(comb(N, i) * comb(N-i, j-i) * (-1)**(j-i))
                             / (h * j)**2)
    direct = D(0)
    prime_pairs = power_pairs = squareful = count = 0
    quadratic = D(0)
    for n in range(X + 1, 2 * X - 1, 2):
        fac = factors(n) + factors(n + 2)
        primes = sorted(set(fac))
        count += 1
        squareful += len(fac) != len(primes)
        divs = [(1, 1)]
        for p in primes:
            divs += [(p * d, -mu) for d, mu in divs]
        logs = [(D(d).ln() / L, mu) for d, mu in divs]
        assert sum(mu for u, mu in logs) == 0
        close(sum(mu * u for u, mu in logs), 0)
        q = sum(mu * u**2 / 2 for u, mu in logs)
        if len(primes) == 2:
            power_pairs += 1
            prime_pairs += len(fac) == 2
            close(q, prod(D(p).ln() / L for p in primes))
        else:
            close(q, 0)
        quadratic += q
        bases = [(-h * D(p).ln() / L).exp() for p in primes]
        sign = (-1)**len(primes)
        correction = (h * (D(prod(primes)).ln() / L - 2)).exp()
        for j in range(m, N + 1):
            moments[j] += (sign * correction**j
                           * prod(1 - w**j for w in bases) / (h*j)**2)
        reflected = D(0)
        for u, mu in logs:
            y = (h * (u - 2)).exp()
            reflected += mu * y**m
            value = D(0)
            for c in reversed(primitive):
                value = value * y + c
            direct += mu * value
        close(reflected, sign * correction**m * prod(1 - w**m for w in bases))
    recovered = sum(coeff(m, N, j) * moments[j] for j in range(m, N + 1))
    close(recovered, direct)
    assert 0 < prime_pairs < power_pairs and squareful > 0
    print(f"X={X} odd pairs={count} squareful={squareful} "
          f"prime-power pairs={power_pairs} twins={prime_pairs}")
    print(f"quadratic coefficient before normalization {quadratic:.12f}")
    print(f"interpolated sum before normalization {direct:.12f}")
    print("finite reflection and double primitive agree within 1e-65")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    parameters()
    coefficients()
    with localcontext() as ctx:
        ctx.prec = 110
        finite()
