"""Translation and rank tests using audit.py arithmetic."""
from concurrent.futures import ProcessPoolExecutor
from itertools import combinations, product
from sys import argv
import audit as f

f.p = 3
red = "--red" in argv


def primes(d):
    return [b for b in f.monics(d) if len(f.factors(b)) == 1]


def aux():
    # a=10, r=1. At two distinct linear multipliers the determinant is a unit.
    cols = {}
    for pi, b in product(primes(1), primes(3)):
        out = []
        for i in range(10):
            x = (0,)*i + (1,)
            y = f.plus(f.mul(pi, f.deriv(x)), x, -1)
            y = f.div(f.mul((0, 0, 1), y), b)[1]
            out.append(y + (0,)*(3-len(y)))
        cols[pi, b] = out
    same = total = 0
    for pi, pj in combinations(primes(1), 2):
        for b, c in product(primes(3), repeat=2):
            m = f.rank(x+y for x, y in zip(cols[pi, b], cols[pj, c]))
            assert m == 6, ("aux", m)
            total += 1
            same += b == c
    return total, same


def bin_test():
    # X in V_5, even prime degree 2, odd prime degree 1, witness degree 3.
    e, b, w = primes(2)[0], f.T, primes(3)[0]
    modulus = f.mul(b, e)
    steps = [f.mul(b if red else modulus, f.norm(x))
             for x in product(range(3), repeat=2)]

    def local(x):
        even = int(bool(f.div(f.plus(x, f.one), e)[1]))
        return (even, f.chi(x, b), f.chi(f.plus(x, f.T), b))

    collisions = sum(not f.div(u, w)[1] for u in steps)
    assert collisions == 1
    count = 0
    for v in product(range(3), repeat=5):
        x = f.norm(v)
        origin = local(x)
        for u in steps:
            shifted = local(f.plus(x, u))
            assert origin == shifted, ("even bin", origin, shifted)
            count += 1
    return count, collisions, len(steps)


def run(fn):
    return fn()


if __name__ == "__main__":
    assert __debug__
    with ProcessPoolExecutor(max_workers=2) as pool:
        for ans in pool.map(run, (bin_test, aux)):
            print(ans)
