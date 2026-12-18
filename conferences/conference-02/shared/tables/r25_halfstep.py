"""Replay next to r24_mobius_linear_exact.py. --red uses the symmetric odd score."""
import json
import sys
from fractions import Fraction
from r24_mobius_linear_exact import gen_parts, part_weight

def check(n):
    h = n // 2
    mean = square = absolute = charge = Fraction()
    for parts in gen_parts(n):
        p = [1] + [0]*h
        for x in parts:
            for i in range(h, x-1, -1):
                p[i] -= p[i-x]
        c = sum(p)
        w = part_weight(parts)
        mean += w*c
        square += w*c*c
        absolute += w*abs(c)
        if len(parts)%2 == 0:
            assert c == 0
        elif len(parts)>1:
            q = sum((h-i)*x for i,x in enumerate(p))
            assert 2*q == -c
            charge += w*max(0, 0 if '--red' in sys.argv else q)
    assert mean == 0 and square == 1
    if 4*charge != absolute:
        sys.exit(f'n={n} odd charge {charge} differs from E|c_h|/4 = {absolute/4}')
    return dict(n=n,num=charge.numerator,den=charge.denominator)

print(json.dumps(dict(quantity='n-weighted faithful odd composite positive part',rows=[check(n) for n in (11,15,21,25)]),indent=2))
