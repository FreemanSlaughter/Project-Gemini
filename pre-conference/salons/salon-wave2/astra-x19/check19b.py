"""Finite checks for composite matchings and missing derivative digits."""
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from itertools import product
import sys


def binary(red):
    # Residues of T^3 + V_2 at T, T+1, T^2+T+1.
    images = [(u, (1+v+u) % 2, (1+u) % 2 + 2*v)
              for u, v in product(range(2), repeat=2)]
    counts = Counter()
    test = 0
    for xs in product(images, repeat=6):
        e = 0
        for column, degree in zip(zip(*xs), (1, 1, 2)):
            mult = Counter(column).values()
            if all(v % 2 == 0 for v in mult):
                e += degree
                test += degree == 2
        counts[e] += 1
    # Union over the 15 pairings at a single degree-two prime.
    bound = (1 if red else 15)*4**3
    if test > bound:
        return "matching failure", test, bound
    return "matchings", test, bound, sorted(counts.items())


def odd(p, red):
    # h=1, D=T+1. Compute W=DF'-D'F from scratch.
    a = 2*p
    cap = p
    keep = [i for i in range(a) if i % p == 0 or i <= cap+1]
    freq = Counter()
    for vals in product(range(p), repeat=len(keep)):
        x = [0]*(a+1)
        x[a] = 1
        for i, val in zip(keep, vals):
            x[i] = val
        f = [1+x[0]] + [x[i]+x[i-1] for i in range(1, a+1)] + [1]
        fp = [i*f[i] for i in range(1, a+2)]
        w = tuple((u+v-y) % p for u, v, y in zip(fp+[0], [0]+fp, f))
        freq[w] += 1
    expected = p**(cap+1-(0 if red else (cap+1)//p))
    if len(freq) != expected or set(freq.values()) != {p**2}:
        return "image failure", p, len(freq), expected
    return "image", p, len(freq), p**(cap+1), min(freq.values())


if __name__ == "__main__":
    assert __debug__
    red = "--red" in sys.argv
    with ProcessPoolExecutor(max_workers=2) as pool:
        jobs = [pool.submit(binary, red)]
        jobs.extend(pool.submit(odd, p, red) for p in (3, 5))
        results = [j.result() for j in jobs]
    print(results)
    assert all("failure" not in r[0] for r in results), results
