"""Replay the fifths split on integers with multiplicities. --red omits the triple correction."""
from fractions import Fraction as Q
from collections import Counter
from math import prod
import sys,json
def factors(n):
    f=[]
    d=2
    while d*d<=n:
        while n%d==0:
            f.append(d)
            n//=d
        d+=1
    if n>1:f.append(n)
    return f

def cut(n,f):
    p=f[-1]
    if p**5>n**3:return 'dominant',None
    if p**5>=n**2:return 'middle',p
    lo=[q for q in f if q**5<=n]
    if len(f)-len(lo)==4:return 'four',p*f[-2]
    m=p
    if p**5<=n:lo.pop()
    for q in lo:
        m*=q
        if m**5>=n**2:return 'prefix',m
    assert len(f)-len(lo)==3 and p**5>n
    return 'three',None

def mob(n,f):
    ds=[1]
    for p in sorted(set(f)):ds+=[-p*d for d in ds]
    return sum(1 if d>0 else -1 for d in ds if abs(d)**5<=n**2)
count=Counter()
first=None
for n in range(2,100001):
    f=factors(n)
    case,m=cut(n,f)
    count[case]+=1
    if m:
        assert n%m==0 and n**2<=m**5<=n**3
    g=mob(n,f)
    extra=int(case=='three' and len(f)==3)*(len(set(f))-1)
    if extra==2 and first is None:first=n
    rhs=g-int(m is not None)*g+(0 if '--red' in sys.argv else extra)
    assert rhs==int(len(f)==1),(n,f,case,g,extra,rhs)
area=Q(1,5)**2/2
minimum=Q(1,5)*Q(2,5)**2
loss=2*area/6/minimum
assert loss==Q(5,24)
print(json.dumps(dict(tier='Elementary finite identity',framework='Multiplicities counted, cutoff d^5 <= n^2, through 100000',cases=count,first_distinct_missed=first,red='--red suppresses correction, must fail',
    rationals={s:dict(num=v.numerator,den=v.denominator) for s,v in [('area',area),('min_product',minimum),('loss',loss),('threshold',1-loss)]}),indent=1))
