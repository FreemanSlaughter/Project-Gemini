"""Rational envelope check for the alternating polynomials in r32_alternate.md."""
from fractions import Fraction as Q
from math import factorial, comb
from pathlib import Path
import sys, json

def conv(a,b):
    c=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return c

def rat(x):
    return {'num':x.numerator,'den':x.denominator}

def bern(a,n=16):
    assert len(a)<=n+1
    return [sum(v*Q(comb(j,i),comb(n,i)) for i,v in enumerate(a) if i<=j)
            for j in range(n+1)]

def verify(red):
    eps=Q(1,10**12)
    p=[Q(a,10**14) for a in [104227897639125,4307168121807,80159078513,895322709,6763733,37008,154,1]]
    if red:p=p[:6]
    gap=p[0]-sum(map(abs,p[1:]))
    derivative=sum(j*abs(x) for j,x in enumerate(p))
    assert gap>derivative
    # T_j(2z-1)
    ts=[[1],[-1,2]]
    for j in range(2,len(p)):
        t=conv([-2,4],ts[-1])
        for i,a in enumerate(ts[-2]):t[i]-=a
        ts.append(t)
    square=[Q(0)]*len(p)
    for j,x in enumerate(p):
        for k,y in enumerate(p):
            for i,a in enumerate(ts[abs(j-k)]):
                square[i]+=a*x*y
    S=[Q(2,factorial(2*j+2)) for j in range(9)]
    tail=Q(4,factorial(20))
    U=S.copy()
    U[0]+=tail
    lb=[x-(1-eps)**2*y for x,y in zip(bern(square),bern(conv(U,U)))]
    ub=[(1+eps)**2*y-x for x,y in zip(bern(square),bern(conv(S,S)))]
    if min(lb+ub)<=0:
        raise SystemExit('FAIL squared envelope, margin at z=1 = '+str(lb[-1]))
    assert (1+eps)/(1-eps)<1+3*eps
    return dict(tier="Elementary polynomial and rational bounds",
                framework="Worst-case normalized interpolation noise, no arithmetic transfer",
                p=list(map(rat,p)),eps=rat(eps),real_part_floor=rat(gap),
                derivative_bound=rat(derivative),tail_bound=rat(tail),
                lower_bernstein=list(map(rat,lb)),upper_bernstein=list(map(rat,ub)),
                bracket_ratio=rat((1+eps)/(1-eps)))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('assertions required')
    doc=verify('--red' in sys.argv)
    f=Path(__file__).with_suffix('.json')
    if '--write' in sys.argv:f.write_text(json.dumps(doc,indent=2)+'\n')
    assert json.loads(f.read_text())==doc
    print('PASS',doc['bracket_ratio'])
