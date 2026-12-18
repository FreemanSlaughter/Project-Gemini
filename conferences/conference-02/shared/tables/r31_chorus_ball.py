"""Algebra and rational enclosures for the six probability laws."""
from fractions import Fraction as F
from itertools import combinations
from collections import Counter
from pathlib import Path
import sys,json
assert __debug__

def rat(x):return dict(num=x.numerator,den=x.denominator)

def gram(n,t):
    return (1-t)**(n-1)*(1+(n-1)*t)

def proof(red=False,red2=False):
    # Coordinates are in units 1/70. Covariance factors use Gram matrices
    # before the common radial randomization, not covariance-normalized.
    t=F(-1,3)
    u=F(-1,2) if not red else t
    a=gram(3,t)
    b=1+2*u*t*t-u*u-2*t*t
    c=2+2*u+1+4*t
    assert a==F(16,27) and b>0 and gram(2,u)>0
    assert 2+2*u<=1, 'sum of first two shares in 115 spills past 3/10'
    assert c==F(2,3) and b==F(5,12)
    assert 3+6*t==1
    z=c/2-1
    j=min(gram(2,h) for h in (t,u,z))
    assert j==F(5,9)
    # All singletons move at most two units, and all low pairs keep their side.
    coeff=Counter()
    for name,w in [('1222',-1),('1123',1),('115',1),('124',-1),('223',1),('25',3)]:
        X=tuple(map(int,name))
        assert sum(X)==7 and (2 in X or name=='115')
        for h in range(len(X)+1):
            for S in combinations(X,h):
                assert abs(10*sum(S)-35)>2*h or h>2
                if sum(S)<=3: coeff[S]+=w*(-1)**len(X)
    assert coeff[()]==2 and not any(k and v for k,v in coeff.items())
    # pi/4 = atan(1/2)+atan(1/3)
    pi0=F(157,50)
    assert 4*sum((-1)**i*F(1,(2*i+1)*k**(2*i+1)) for i in range(6) for k in (2,3))>pi0
    vol=3*70**3/(4*pi0)
    p4=6*F(11,70)*F(59,210)**3
    q4=2*(F(3,20)*F(7,20))**2
    sq=[(vol*p4)**2/a,(vol*q4)**2/b,(3*70**2/(2*pi0)*F(2,27))**2/j,F(3*70,16)**2]
    C=[2220 if red2 else 2226,700,233,14]
    assert all(s<d*d for s,d in zip(sq,C)), 'density envelope'
    H=max(C[0],C[1],C[2],3*C[3])
    J=C[0]+C[1]+3*C[2]+9*C[3]
    assert H==2226 and J==3751 and J<4*31**2
    return dict(gram=list(map(rat,(a,b,c,j))),upper_squared=list(map(rat,sq)),
                ceilings=C,linfty=H,L2_squared=J,L1_floor=rat(F(2,H)),L2_floor=rat(F(1,31)))

if __name__=='__main__':
    x=proof('--red' in sys.argv,'--red-density' in sys.argv)
    assert x==json.loads(Path(__file__).with_suffix('.json').read_text())
    print('PASS',x)
