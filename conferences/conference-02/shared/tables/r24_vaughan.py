"""Exact prime-log coefficients. With --red deliberately reverse the bilinear sign."""
from math import isqrt
import json,sys
def divs(n):
    return [d for d in range(1,n+1) if n%d==0]
mu={1:1}
def val(n,p):
    e=0
    while n%p==0:
        e+=1
        n//=p
    return e
for n in range(2,258):
    mu[n]=-sum(mu[d] for d in divs(n) if d<n)
def pp(n,p):
    return int(n>1 and p**val(n,p)==n)
cases=0
first=None
for n in range(1,258):
    for p in divs(n)[1:]:
        if any(p%j==0 for j in range(2,isqrt(p)+1)):continue
        for U,V in ((1,1),(2,4),(3,3),(5,2),(7,11)):
            D=[d for d in divs(n) if d<=U]
            main=sum(mu[d]*val(n//d,p) for d in D)
            small=sum(mu[d]*pp(k,p) for d in D for k in divs(n//d) if k<=V)
            tail=sum(sum(mu[d] for d in divs(m) if d<=U)*pp(n//m,p)
                for m in divs(n) if m>U and n//m>V)
            if first is None and tail:first=(n,p,U,V,tail)
            rhs=main-small+int(n<=V)*pp(n,p)+(1 if '--red' in sys.argv else -1)*tail
            assert pp(n,p)==rhs,(n,p,U,V,pp(n,p),rhs)
            cases+=1
assert first==(4,2,1,1,1)
print(json.dumps(dict(tier='Exact finite divisor identities',framework='Coordinates of log primes, n through 257',cases=cases,first=first,
    rationals={s:dict(num=v,den=1) for s,v in [('true_n4',1),('reversed_n4',3)]}),indent=1))
