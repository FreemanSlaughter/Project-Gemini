"""Compute the three conditional quotients from divided-power orbits."""
from fractions import Fraction as Q
from itertools import permutations
from math import comb, factorial, prod
from pathlib import Path
import json


def quotient(k):
    src = Path(__file__).with_name(f'r22_divided_k{k}_d10.json')
    doc = json.loads(src.read_text())
    coeff = doc['coefficients']
    assert len(coeff) == len(doc['exponents'])
    groups = [(set(permutations(v)), x) for v, x in zip(doc['exponents'], coeff) if x]
    scale = factorial(k+21)
    I = J = 0
    for group, x in groups:
        a = next(iter(group))
        for orbit, y in groups:
            t = k+1+sum(a)+sum(next(iter(orbit)))
            weight = x*y*len(group)*(scale//factorial(t))
            for b in orbit:
                factors = [comb(u+v, u) for u, v in zip(a,b)]
                base = prod(factors)
                I += weight*base*t
                J += weight*sum((base//w)*comb(u+v+2, u+1)
                                for u, v, w in zip(a, b, factors))
    ratio = Q(J,I)
    saved = doc['rationals']['ratio']
    assert I > 0 and ratio == Q(int(saved['num']), int(saved['den']))
    return ratio


for k, q, level in [(2,13859332,721536), (3,16464404,607371), (4,18454078,541886)]:
    assert quotient(k) > Q(q,10**7) > Q(10**6,level)
    print(k, q*level-10**13)
