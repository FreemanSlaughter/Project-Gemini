"""Exact gates and a dependent example for backward selection."""
import json,sys
from fractions import Fraction as F
from itertools import combinations

def rat(x):return dict(num=str(x.numerator),den=str(x.denominator))
def log_bounds(x):
    s=(x-1)/(x+1)
    a=sum(2*s**j/j for j in range(1,24,2))
    return a,a+2*s**25/(25*(1-s*s))
def bound(d):
    n=d.bit_length()-1
    return tuple(F(d,d-1)*(n*a+b) for a,b in zip(log_bounds(F(2)),log_bounds(F(d,2**n))))
def fits(D,k):
    masks=[[sum(1<<j for j in range(i,D//2+1,p)) for i in range(p)]
           for p in [3,5,7,11,13,17] if p<=k]
    def visit(a,start):
        if a.bit_count()<k:return None
        for j in range(start,len(masks)):
            if all(a&h for h in masks[j]):
                for h in masks[j][1:]:
                    t=visit(a&~h,j+1)
                    if t:return t
                return None
        return [2*i for i in range(D//2+1) if a>>i&1][:k]
    return visit((1<<(D//2+1))-1,0)
def sample():
    # A dependent prefix law with an atom containing six consecutive ones.
    # The next active bit has probability 1/2 after a one and 1/4 after a zero.
    # Slots at 0,...,5. Distance at most 5 forbidden.
    k=6
    law={0:F(1)}
    for i in range(k):
        nxt={}
        for a,w in law.items():
            p=F(1,2) if i==0 or (a>>(i-1))&1 else F(1,4)
            nxt[a]=w*(1-p)
            nxt[a|1<<i]=w*p
        law=nxt
    joint={(a,0):w for a,w in law.items()}
    low=F(1)
    for i in reversed(range(k)):
        mask=(2<<i)-1
        total,free={},{}
        for (a,s),w in joint.items():
            t=a&mask
            total[t]=total.get(t,0)+w
            if not s:free[t]=free.get(t,0)+w
        nxt={}
        for (a,s),w in joint.items():
            t=a&mask
            if t>>i and not s:
                u=free[t]/total[t]
                low=min(low,u)
                assert u>=F(1,4)
                q=F(1,4)/u
                nxt[a,s|1<<i]=q*w
                nxt[a,s]=(1-q)*w
            else:nxt[a,s]=w
        joint=nxt
    assert sum(joint.values())==1
    for (a,s),w in joint.items():assert w>=0 and not s&~a and s.bit_count()<=1
    for i in range(k):
        for t in range(2<<i):
            mask=(2<<i)-1
            mass=sum(w for a,w in law.items() if a&mask==t)
            selected=sum(w for (a,s),w in joint.items() if a&mask==t and s>>i&1)
            assert selected==mass*(t>>i)/4
    return dict(all_six=rat(law[63]),min_free=rat(low),prefix_checks=126)
a=bound(16)[1]
b=bound(17)[0]
assert a<F(74,25)<3<F(301,100)<b
assert fits(68,18)==None
t=fits(68,17)
red=fits(70,18)
assert t and red
for x in [t,red]:
    for p in (2,3,5,7,11,13,17):assert len({i%p for i in x})<p
if '--red' in sys.argv:
    assert b<=3,'at span 70 the Corollary 37 bound fails this gate'
print(json.dumps(dict(cap17=t,red18=red,upper16=rat(a),lower17=rat(b),
    free_lower=rat(F(13,50)),max_coin=rat(F(25,26)),example=sample()),indent=2))
