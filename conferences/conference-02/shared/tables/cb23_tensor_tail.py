"""Exact checks of several-prime sign thresholds for admissible pools.
Run next to cb23_tensor_tail.json, Python 3.10+. No imports from discovery.
The pool data and some single-prime polynomials are from cb23_tail.json (Chorus).
"""
from fractions import Fraction
from math import comb, isqrt
from pathlib import Path
import json, sys

def check(ok):
    if not ok:
        raise ValueError("bad certificate")

def prime(q):
    return q>=2 and all(q%i for i in range(2,isqrt(q)+1))

def rational(x):
    return dict(num=x.numerator,den=x.denominator)

def verify_poly(n,b):
    check(0<len(b)<=n+1 and b[0]>0)
    for r in range(50):
        total=0
        for j,v in enumerate(b):
            if v:
                h=sum((-1)**(j-i)*comb(r,i)*comb(n-r,j-i) for i in range(j+1))
                total+=Fraction(v*h,comb(n,j))
        check(total<=0)

def weil(n,j,t):
    # For even j the reciprocal substitution gives (j-2)*sqrt(p)+1.
    return (j-1-(j%2==0))*t + (j%2==0) + n-j

def gap(n,b,r,t):
    return b[0]*(t*t-n)**r-sum(abs(v)*weil(n,j,t)**r for j,v in enumerate(b) if j)

def gate(n,b,r,t):
    g,f=gap(n,b,r,t),gap(n,b,r,t-1)
    check(g>0>=f and (t-1)**2>n)
    return dict(r=r,t=t,q=t*t,green=g,red=f,
                fraction=rational(Fraction(g,(t*t-n)**r*sum(map(abs,b)))))

def consecutive(n,b,d):
    # Worst sequence of r distinct primes > d/2. Evaluate at true lower
    # endpoints and round sqrt up only in the numerator.
    a=b[0]
    v=list(map(abs,b))
    q=d//2
    qs=[]
    while a<=sum(v[1:]):
        before=a-sum(v[1:])
        q+=1
        while not prime(q):q+=1
        qs.append(q)
        a*=q-n
        for j in range(1,len(b)):
            v[j]*=min(q-n,weil(n,j,isqrt(q)+1))
        check(len(qs)<=150)
    return dict(primes=qs,r=len(qs),green=a-sum(v[1:]),red=before)

def verify(data):
    count=extra=0
    for pool in data['rows']:
        H=pool['H']
        n=len(H)
        check(sorted(set(H))==H and H[0]==0 and H[-1]<=486 and 50<=n<=89)
        check(all(h%2==0 for h in H))
        for p in range(2,n+1):
            if prime(p):check(len({i%p for i in H})<p)
        for b in pool['polys']:verify_poly(n,b)
        for i,g in pool['gates']:
            check(g['q']>H[-1]//2 and gate(n,pool['polys'][i],g['r'],g['t'])==g)
            count+=1
        if 'distinct' in pool:
            i,entry=pool['distinct']
            check(consecutive(n,pool['polys'][i],H[-1])==entry)
            extra+=1
    check(len(data['rows'])==13 and count==117 and extra==12)
    print('Verified',count,'equal lower bounds and',extra,'distinct-prime tests.')
if __name__=='__main__':
    data=json.loads(Path(__file__).with_suffix('.json').read_text())
    if '--red' in sys.argv:
        data['rows'][0]['gates'][0][1]['t']-=1
    verify(data)
