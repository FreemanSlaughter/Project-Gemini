"""Exact finite checks over F_3. Run with Python 3.9 or later."""

from collections import defaultdict
from functools import lru_cache
from itertools import product, zip_longest


# Coefficients run from constant to leading. The zero polynomial is ().
def poly(coefficients):
    out = [c % 3 for c in coefficients]
    while out and out[-1] == 0:
        out.pop()
    return tuple(out)


ONE = (1,)
T = (0, 1)
W = (0, 2, 0, 1)


def scale(f, c):
    return poly(c * a for a in f)


def add(f, g):
    return poly(a + b for a, b in zip_longest(f, g, fillvalue=0))


def sub(f, g):
    return add(f, scale(g, -1))


def mul(f, g):
    out = [0] * (len(f) + len(g))
    for i, a in enumerate(f):
        for j, b in enumerate(g):
            out[i + j] += a * b
    return poly(out)


def power(f, e):
    result = ONE
    for _ in range(e):
        result = mul(result, f)
    return result


def remainder(f, g):
    # Inputs g are monic.
    out = list(f)
    while len(out) >= len(g):
        shift = len(out) - len(g)
        lead = out[-1]
        for i, c in enumerate(g):
            out[shift + i] = (out[shift + i] - lead * c) % 3
        while out and out[-1] == 0:
            out.pop()
    return tuple(out)


@lru_cache(None)
def monics(n):
    return tuple(tail + ONE for tail in product(range(3), repeat=n))


@lru_cache(None)
def primes(n):
    divisors = [d for j in range(1, n // 2 + 1) for d in monics(j)]
    return frozenset(f for f in monics(n) if all(remainder(f, d) for d in divisors))


def reciprocal(f):
    return scale(f[::-1], pow(f[0], -1, 3))


def evaluate(f, t):
    return sum(c * t**i for i, c in enumerate(f)) % 3


def equal(actual, expected, case):
    if actual != expected:
        raise AssertionError(f"{case}: got {actual!r}, expected {expected!r}")


def red_witness(label, mutated, expected):
    """Require the ordinary equality check to reject the changed prediction."""
    try:
        equal(mutated, expected, label)
    except AssertionError:
        print(f"  rejected mutant: {label}")
    else:
        raise AssertionError(f"mutant survived: {label}")


def reciprocity(n):
    # Index actual Goldbach representations independently of inversion.
    sums = defaultdict(set)
    for u, v in product(primes(n), repeat=2):
        sums[add(u, v)].add((u, v))
    for p in primes(n):
        equal(reciprocal(reciprocal(p)), p, ("involution", p))
        equal(reciprocal(p) in primes(n), True, ("reciprocal prime", p))

    checked = 0
    missed_order = None
    for coeffs in product(range(3), repeat=n):
        h = poly(coeffs)
        if not h or not h[0]:
            continue
        target = scale((0,) * (n + 1 - len(h)) + h[::-1], -pow(h[0], -1, 3))
        oriented = {(p, add(p, h)) for p in primes(n) if add(p, h) in primes(n)}
        images = {(reciprocal(p), reciprocal(q)) for p, q in oriented}
        ordered = sums[target]
        equal(images, {(u, v) for u, v in ordered if u[0] * h[0] % 3 == 1},
              ("oriented bijection", h))
        equal(2 * len(oriented), len(ordered), ("ordered counts", h))
        if oriented and len(h) == n and h in primes(n - 1):
            missed_order = (len(oriented), len(ordered))
        checked += 1
    if n == 3:
        red_witness("omit the second Goldbach ordering", *missed_order)
        with_linear_factor = sum(u != 0 and (-u) % 3 != 0 for u in range(3))
        without_linear_factor = sum(u != 0 and (u + 1) % 3 != 0 for u in range(3))
        equal(with_linear_factor, 2 * without_linear_factor, "linear local factor")
    return checked


def substitute(f, matrix):
    a, b, c, d = matrix
    top, bottom = poly((b, a)), poly((d, c))
    n = len(f) - 1
    out = ()
    for i, value in enumerate(f):
        term = mul(power(top, i), power(bottom, n - i))
        out = add(out, scale(term, value))
    equal(len(out), n + 1, ("degree after substitution", f, matrix))
    return scale(out, pow(out[-1], -1, 3))


def projective(n):
    # Take one representative per nonzero scalar multiple.
    matrices = [m for m in product(range(3), repeat=4)
                if (m[0] * m[3] - m[1] * m[2]) % 3
                and next(x for x in m if x) == 1]
    equal(len(matrices), 24, "projective group order")
    checked = 0
    for p in primes(n):
        q = add(p, ONE)
        if q not in primes(n):
            continue
        equal(sum(evaluate(add(p, q), t) == 0 for t in range(3)), 3,
              ("rational sum zeros", p, q))
        for m in matrices:
            diff = sub(substitute(q, m), substitute(p, m))
            monic = scale(diff, pow(diff[-1], -1, 3))
            equal(monic in primes(n - 1), False, ("transformed difference", p, q, m))
            checked += 1
    if n == 3:
        # Counting only distinct rational poles mistakes 3[infinity] for
        # [infinity] plus a quadratic closed point.
        p, q = add(W, ONE), sub(W, ONE)
        equal({p, q} <= primes(3), True, "constant-shift seed")
        diff = sub(q, p)
        rational_zeros = int(len(diff) < 4) + sum(evaluate(diff, t) == 0 for t in range(3))
        red_witness("classify the pole divisor by rational support alone",
                    rational_zeros == 1, len(diff) == 3 and diff in primes(2))
    return checked


def quartics():
    quadratics = {add(power(sub(T, (i,)), 2), ONE) for i in range(3)}
    equal(quadratics, primes(2), "quadratic factors")
    census = {}
    for g in primes(3):
        candidates = {f for f in monics(4)
                      if all(evaluate(f, t) and evaluate(add(f, g), t) for t in range(3))}
        expected = {add(g, mul(add(T, (a,)), W)) for a in range(3)}
        equal(candidates, expected, ("root-free quartics", g))
        census[g] = sum(add(f, g) in primes(4) for f in primes(4))
    equal(sorted(census.values()), [0, 0, 2, 2, 2, 2, 2, 2], "cubic census")
    weights = {power(p, 4 // d): d for d in (1, 2, 4) for p in primes(d)}
    for s in (1, -1):
        g = add(W, (s,))
        target = poly((0, -s, 0, s, -1))
        equal(target, scale(mul(T, reciprocal(g)), -1), ("dual target", s))
        equal(census[g], 0, ("exceptional shift", s))
        equal(sum(sub(target, u) in primes(4) for u in primes(4)), 0, ("dual count", s))
        total = sum(w * weights.get(add(f, g), 0) for f, w in weights.items())
        equal(total > 0, True, ("weighted correlation", s))
        if s == 1:
            for a in range(3):
                y = add(T, (a + 1,))
                f = add(g, mul(add(T, (a,)), W))
                equal(f, power(add(power(y, 2), ONE), 2), ("square", a))
            f = power(add(power(T, 2), ONE), 2)
            mate = add(f, g)
            equal(weights[f] * weights[mate], 8, "weighted witness")
            for i in range(3):
                x = sub(T, (i,))
                modulus = add(power(x, 2), ONE)
                equal(remainder(mate, modulus), add(ONE, scale(x, 1 + i)), ("mate residue", i))
            root_only = sum(all(evaluate(p, t) and evaluate(add(p, g), t) for t in range(3))
                            for p in monics(4))
            red_witness("accept all root-free quartics as primes", root_only, census[g])
            red_witness("discard proper prime powers from the weights",
                        16 * census[g] > 0, total > 0)

    g = add(W, (1, 0, 1))
    for a, i in product(range(3), repeat=2):
        p = add(g, mul(add(T, (a,)), W))
        x = sub(T, (i,))
        modulus = add(power(x, 2), ONE)
        equal(remainder(p, modulus), add((i * i - 1,), scale(x, a + 1)), ("first residue", a, i))
        equal(remainder(add(p, g), modulus), add((-1 - i * i,), scale(x, a - 1 - i)),
              ("second residue", a, i))
    return sorted(census.values())


def divisors(n):
    rows = {f: [sum(not remainder(f, d) for d in monics(j)) for j in range(1, n)]
            for f in monics(n)}
    checked = 0
    for g in primes(n - 1):
        endpoints = [(left, rows[add(f, g)]) for f, left in rows.items()]
        for j, k in product(range(n - 1), repeat=2):
            actual = sum(left[j] * right[k] for left, right in endpoints)
            equal(actual, 2 * 3**(n - 1), ("divisor correlation", g, j + 1, k + 1))
            if n == 4 and j == k == 0 and checked == 0:
                red_witness("assign CRT lifts even to shared linear factors",
                            len(monics(1))**2 * 3**(n - 2), actual)
            checked += 1
    return checked


def main():
    print("Quartic twin counts:", quartics())
    for n in range(3, 6):
        shifts = reciprocity(n)
        transforms = projective(n)
        entries = divisors(n)
        print(f"n={n}: {shifts} reciprocity shifts, {transforms} projective images, "
              f"{entries} divisor entries")
    print("All finite checks passed.")


if __name__ == "__main__":
    main()
