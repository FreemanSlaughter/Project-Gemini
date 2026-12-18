"""Strict packing with two label masses. Python 3, integer and Fraction only."""
from fractions import Fraction as Q
from pathlib import Path
import json
import sys

if not __debug__:
    raise RuntimeError("Assertions required")

def rat(q):
    return dict(num=q.numerator,den=q.denominator)

def parts(n,b):
    if n==0:
        yield ()
    for h in range(min(n,b),0,-1):
        for a in parts(n-h,h):
            yield (h,)+a

def solve(g,x,n,limit,slots,profiles):
    # A nonempty slot with h heavy labels accepts every integer light count
    # in [int(h==0), floor((limit-h*x)/2)]. Add these integer intervals.
    opts=[]
    for H in profiles:
        if len(H)>slots:
            continue
        counts=H+(0,)*(slots-len(H))
        low=slots-len(H)
        highs=[(limit-h*x)//2 for h in counts]
        if min(highs)<0 or limit<2:
            continue
        if low<=g*n<=sum(highs):
            opts.append((len(H)*x+2*low,counts))
    return sorted(opts)

def check(g,r,profiles):
    x=2*r+1
    n=x*x
    C=x+2*n
    assert x>2 and (g-1)*(C+1)<g*C
    locked=solve(g,x,n,C,g,profiles)
    assert locked==[(g*x,(1,)*g)]
    extra=solve(g,x,n,C,g+1,profiles)
    slack=solve(g,x,n,C+1,g,profiles)
    assert extra[0][0]==x+2*g<g*x and slack[0][0]==x+2*(g-1)
    assert all(h>0 for h in locked[0][1])
    assert (-1)**sum(locked[0][1])==(-1)**g
    def p(a):
        return min(a,Q(a*a,C+1-a))
    bound=x+g*p(x)+g*n*p(2)
    assert bound < x+Q(5*g,2)
    if '--red' in sys.argv:
        assert slack[0][0]==g*x, "lock failed one unit later"
    if '--red-slot' in sys.argv:
        assert extra[0][0]>=g*x, "lock failed with an extra slot"
    if '--red-factor' in sys.argv:
        assert locked[0][0] <= (g-1)*extra[0][0], "g-1 is too small"
    return dict(g=g,r=r,x=rat(x),twos_per_original_slot=n,strict_capacity=rat(C+1),
                lock=rat(g*x),free=rat(extra[0][0]),raised=rat(slack[0][0]),
                heavy_profiles=len(profiles),free_charge=rat(bound),sign=rat((-1)**g),
                ratio_to_free=rat(Q(g*x,extra[0][0])),ratio_to_charge=rat(g*x/bound))

rows=[]
for g in range(2,25):
    profiles=tuple(parts(g,g))
    for r in (g,g*g,g**3):
        rows.append(check(g,r,profiles))
obj=dict(instances=rows, count=len(rows),profiles_visited=3*sum(r['heavy_profiles'] for r in rows))
p=Path(__file__).with_suffix('.json')
raw=json.dumps(obj,indent=2,sort_keys=True)+'\n'
if '--write' in sys.argv:
    p.write_text(raw)
assert p.read_text()==raw
print("PASS",len(rows),obj['profiles_visited'],rows[-1])
