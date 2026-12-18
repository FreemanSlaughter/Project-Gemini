"""Replay the fixed-cut insertion identity. --red forgets multiplicities."""
import json, sys
from fractions import Fraction as Q

X = 10000
def factors(m):
    a, q = [], 2
    while q*q <= m:
        while m % q == 0:
            a.append(q)
            m //= q
        q += 1
    return a + ([m] if m > 1 else [])

counts = [0]*4
insert = [0]*3
for p in range(X+1, 2*X+1):
    if len(factors(p)) != 1:
        continue
    a = factors(p+2)
    if min(a)**9 <= X**2:
        continue
    counts[len(a)-1] += 1
    for q in set(a):
        b = factors((p+2)//q)
        if b and q <= max(b):
            copies = 1 if '--red' in sys.argv else a.count(q) - int(q == max(a))
            insert[len(b)-1] += copies

def pair(x):
    return dict(num=x.numerator, den=x.denominator)
d = sum(v*Q(1,2)**j for j,v in enumerate(insert))
expected = sum(k*v*Q(1,2)**(k-1) for k,v in enumerate(counts))
if d != expected:
    sys.exit(f'insertion mismatch at 1/2: {d} != {expected}')
assert insert == [k*counts[k] for k in range(1,4)]
margin = sum(counts)-2*sum(v*(1-Q(1,2)**k)/k for k,v in enumerate(insert,1))
assert margin == counts[0]-Q(1,2)*counts[2]-Q(3,4)*counts[3]
print(json.dumps(dict(X=X, counts=list(map(pair,counts)), insertion=list(map(pair,insert)), derivative_half=pair(d), margin=pair(margin)),indent=2))
