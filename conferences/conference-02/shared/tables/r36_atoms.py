"""Minimum pure point masses grouped by reduced frequency denominator at the 026 base caps."""
from collections import Counter
from fractions import Fraction as Q
from math import gcd,factorial,prod
from pathlib import Path
import json
D=json.loads(Path(__file__).with_name("r36_lag_exact.json").read_text())
def W(v):
    h=[1,0,0,0,0]
    for i in v:
        for k in range(4,i-1,-1):h[k]-=h[k-i]
    z=prod(i**j*factorial(j) for i,j in Counter(v).items())
    return Q(sum((5-i)*a for i,a in enumerate(h))**2*v[0]**2,375*z)
def normalize(w):
    return next(w[:k] for k in range(1,len(w)+1) if k* (len(w)//k)==len(w) and w[:k]*(len(w)//k)==w)
def pos(w):return {(x,w[i-1]):i for i,x in enumerate(w)}
def phase(w,g,origin):
    return [Q(sum(w[(origin+j)%g::g])*g,len(w)) for j in range(g)]
def power(w):return Q(sum(x*x for x in w),len(w))
def run(degree):
    mass=Counter()
    def add(weight,w):
        # Project onto periods dividing k, then subtract proper divisors.
        local={}
        for k in range(1,len(w)+1):
            if len(w)%k:continue
            local[k]=power(phase(w,k,0))-sum(v for j,v in local.items() if k%j==0)
            assert local[k]>=0
            mass[k]+=weight*local[k]
    total=Q(); types=Counter(); remainder=Counter()
    for v,_,mix in D['rows']:
        w=W(v)
        if not w:continue
        law=[([i**degree for i in normalize(x)],Q(*p)) for x,p in mix]
        t=sum(power(x)*p for x,p in law)
        total+=w*t
        if len(law)==2:
            (x,p),(y,q)=law
            shared=set(pos(x))&set(pos(y))
            if shared:
                node=min(shared)
                g=gcd(len(x),len(y))
                types[g]+=1
                u=phase(x,g,pos(x)[node]);v2=phase(y,g,pos(y)[node])
                m=[p*a+q*b for a,b in zip(u,v2)]
                add(w,m)
                remainder[tuple(v)]=w*(t-power(m))
                continue
        types[0]+=1
        for x,p in law:add(w*p,x)
    res=total-sum(mass.values())
    assert res==sum(remainder.values())
    print(types)
    for k,v in sorted(mass.items()):print(k,float(v))
    print('total, forced, forced nonzero, optional',*(float(x) for x in (total,sum(mass.values()),sum(mass.values())-mass[1],res)))
    print('forced share away from zero >=',float(1-res/(total-mass[1])))
    for v,x in remainder.most_common(5):print(v,float(x),float(x/res))
    return mass,res
linear,res=run(1)
squared,_=run(2)
assert linear[18]==linear[14]==linear[10]==linear[6]==0
assert squared[18]>Q(8346,10**6)
assert sum(linear.values())-res>Q(207097,100000)
