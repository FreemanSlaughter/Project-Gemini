"""Shared giant G for the fitted pair price. Exact integer box sums."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import sys,json
assert __debug__
D=Q(11682942846271,24000000000000000)
E=Q(896160690587,10000000000000000)
B=10**12
def rat(x):return dict(num=x.numerator,den=x.denominator)
def sqrtup(x):return Q(isqrt(x.numerator*10**24//x.denominator)+1,10**12)
def logup(x):
    r=(x-1)/(x+1)
    assert 0<=r<1
    v=2*(sum(r**(2*i+1)/(2*i+1) for i in range(30))+r**61/(61*(1-r*r)))
    return Q(-((-v*B)//1),B)
def weights(m):
    w=[0]*m+[(B+i-1)//i for i in range(m,5*m)]
    A=[0]*(13*m+1);F=A[:]
    for i in range(m,5*m):
        for j in range(i,min(5*m,7*m-i)):
            v=w[i]*w[j]
            t=i+j
            l=max(8*m,t+m)
            h=min(12*m,t+2+5*m,7*m+i+1)
            if l<h:
                c=v*(1 if i==j else 2)
                F[l]+=c;F[h]-=c
            for k in range(j,min(5*m,7*m-j)):
                s=t+k
                if 7*m<=s and s+3<=8*m:continue
                l=max(8*m,s+m,2*k+m)
                h=min(13*m,s+3+5*m,7*m+t+2,2*s+6-m)
                if l>=h:continue
                c=v*w[k]*(1 if i==k else 3 if i==j or j==k else 6)
                for x in (i,j,k):
                    end=min(h,7*m+x+1)
                    if l<end:
                        A[l]+=c;A[end]-=c
                    l=max(l,8*m+x)
                    if l>=h:break
                if l<h:A[l]+=c;A[h]-=c
    for g in range(8*m,13*m):
        A[g]+=A[g-1];F[g]+=F[g-1]
        s=Q(15*m-g,m)
        r=max(s-2,((s-2)/2)**2,1)
        b=logup(Q(r))
        yield g,Q(A[g],6*B**3),Q(F[g],2*B**2),b
def result(m):
    rows=list(weights(m))
    a,g1=max((x,g) for g,x,y,b in rows)
    f,g2=max((y*b,g) for g,x,y,b in rows)
    assert g1==g2==8*m
    split=sqrtup(D*a)+sqrtup(E*f)
    print(m,g1,g2,split,flush=True)
    return dict(mesh=m,max_g=g1,p4=rat(a),fused_with_split=rat(f),original_cost=rat(sqrtup(D*a)),fused_cost=rat(sqrtup(E*f)),cost=rat(split)),split
if __name__=='__main__':
    fine,x=result(80)
    coarse,y=result(20)
    goal=Q(23312,10**6)
    assert x<goal<y
    doc=dict(scope="CB26 030, 034, 037. Continuum pair norm coefficient only, same five cells. Width counts both possible splits.",scale=B,D=rat(D),E=rat(E),fine=fine,coarse=coarse)
    target=Path(__file__).with_suffix('.json')
    if '--generate' in sys.argv:target.write_text(json.dumps(doc,indent=1)+'\n')
    assert doc==json.loads(target.read_text())
    if '--red' in sys.argv:assert y<goal,'1/20 mesh misses .023312'
