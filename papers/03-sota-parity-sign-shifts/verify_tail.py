"""Exact degree-ten moments, Dickman majorant and divisibility tail margins."""
from fractions import Fraction as Q
from itertools import permutations
from math import factorial as fac, perm, prod, lcm
from pathlib import Path
import json
import sys


def moments():
    doc = json.loads(Path(__file__).with_name('r22orbit5_10.json').read_text())
    orbit = [set(permutations(v)) for v in doc['basis']]
    assert len(doc['coeff']) == len(orbit) == 113
    terms = [(b, y) for group, y in zip(orbit, doc['coeff']) for b in group if y]
    sc = lcm(*range(1, 12))
    I = J = 0
    for a, x, group in zip(doc['basis'], doc['coeff'], orbit):
        for b, y in terms:
            c = tuple(u+v for u, v in zip(a, b))
            t = 6 + sum(c)
            base = x*y*len(group)*prod(map(fac, c))*(fac(26)//fac(t))
            I += base*t*sc**2
            J += base*sum((w+1)*(w+2)*(sc//(u+1))*(sc//(v+1))
                          for u, v, w in zip(a, b, c))
    assert I > 0 and Q(J, I) == Q(doc['M']['num'], doc['M']['den'])
    return Q(J, I)


def pair(q):
    return dict(num=q.numerator, den=q.denominator)


M = Q(20071443, 10**7)
ratio = moments()
assert ratio > M
m = 50
scale = 10**13
a = [scale]*(m+1)
for i in range(m+1, 5*m+1):
    a.append((a[i-m] + 2*sum(a[i-m+1:]) + 2*i-2)//(2*i-1))
assert a[-1] == 3549596134 and Q(a[-1], scale) < Q(355, 10**6)
assert sum(Q(1, (2*j+1)*4**j) for j in range(5)) > Q(1098, 1000)
loss = Q(2*355, 3*1098*1000)
out = dict(tier="Exact integers and fractions", framework="Ordinary weight, paired divisors at square root",
           J_over_I=pair(ratio), M=pair(M), mesh=m, scale=scale, upper=a,
           loss=pair(loss), rows=[])
for t, k, hundredths in [(3588,15,750), (3589,14,750), (3596,13,750),
                         (3644,12,751), (4029,11,761)]:
    theta = Q(1,2)-Q(6,t)-Q(1,10**8)
    A = Q(hundredths, 100)
    assert sum(A**j/fac(j) for j in range(36)) > Q(t,2)
    den = perm(2*k+1, k)
    cost = 4*(1+Q(3,10000))*A**k/den
    gap = theta*M-1-loss-cost
    assert gap > 0
    print(t, k, 2*k-1, A, float(gap))
    out['rows'].append(dict(t=t, k=k, b=2*k-1, A=pair(A), theta=pair(theta),
                            falling=den, cost=pair(cost), gap=pair(gap)))
if len(sys.argv) == 2:
    Path(sys.argv[1]).write_text(json.dumps(out, indent=2)+'\n')
