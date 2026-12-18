"""Integer verification of separated-scale cancellations. Use Python 3 -I."""
import itertools as it, json,sys
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
from math import gcd
assert __debug__
def rat(q):return dict(num=q.numerator,den=q.denominator)
def lead(v):
    return next((j,1 if t>0 else -1) for j,t in enumerate(v) if t)
def key(z):
    if not z:return ()
    if len(z)==1:
        x,t=z[0]
        return ('one',x,lead(t)[1])
    assert len(z)==2
    (x,t),(y,u)=z
    i,a=lead(t); j,b=lead(u)
    if i!=j:
        return ('two',x,a,y,b) if i<j else ('two',y,b,x,a)
    assert a==-b
    total=[k+l for k,l in zip(t,u)]
    h,c=lead(total)
    assert h>i and abs(total[h])==1
    return ('sum',x,y,c) if a>0 else ('sum',y,x,c)
def det(A):
    if not A:return 1
    return sum((-1)**j*v*det([r[:j]+r[j+1:] for r in A[1:]]) for j,v in enumerate(A[0]))
vectors={100*a+10*b+c:(a,b,c) for a,b,c in it.product((-1,0,1),repeat=3)}
def check(arm,red=False):
    n=arm['n']
    coeff=Counter()
    P=W=0
    off=[]
    for j,(X,h,w) in enumerate(arm['rows']):
        if red and j==0:w+=1
        k=len(X)
        assert 2<=k<=4 and sum(X)==n and min(X)>0 and len(h)==k and w and type(w)==int
        assert all(type(t)==int for t in X+h)
        V=[vectors[t] for t in h]
        assert all(sum(v)==0 for v in zip(*V))
        assert all(all(c==0 for c in v[k-1:]) for v in V)
        assert abs(det([v[:k-1] for v in V[:-1]]))==1
        hit=False
        for r in range(k+1):
            for z in it.combinations(zip(X,V),r):
                m=sum(x for x,v in z)
                t=tuple(sum(v) for v in zip(*(v for x,v in z)))
                s=lead(t)[1] if 0<r<k else 0
                if (4*m-n,s)>(0,0) and (10*m-3*n,s)<(0,0):hit=True
                if (2*m-n,s)<(0,0):
                    coeff[key(z)]+=(-1)**k*w
        if hit:P+=abs(w)
        else:
            assert k==3 and w<0 and all((2*x-n,lead(v)[1])<(0,0) for x,v in zip(X,V))
            W-=w;off.append([X,h,w])
    res={k:v for k,v in coeff.items() if k and v}
    assert not res,('nonzero sublist coefficient',res)
    C=coeff[()]
    assert off==[[[4,16,20],[100,10,-110],-W]]
    g=gcd(C,P,W)
    lo=Q(C-W,P); deficit=Q(4*(C-W)-P,4*W)
    return dict(count=len(arm['rows']),types=len(coeff)-1,C=C,P=P,W=W,normalized=[i//g for i in (C,P,W)],
                off=off,positive_floor=rat(lo),quarter_deficit=rat(deficit))
if __name__=='__main__':
    arms=json.loads(Path(__file__).with_suffix('.json').read_text())
    for i,arm in enumerate(arms):
        d=check(arm,('--red' in sys.argv and i==0) or '--red-'+str(i) in sys.argv)
        assert d==arm['summary']
        print('PASS',d)
    assert arms[0]['summary']['quarter_deficit']==rat(Q(1,6))
    assert len(arms)==2 and all(a['n']==40 for a in arms)
    assert arms[0]['summary']['normalized']==[4419,17144,114]
    assert arms[1]['summary']['normalized']==[378,1388,27]
    assert arms[1]['summary']['positive_floor']==rat(Q(351,1388))
    assert 0<Q(2528941006143,10**13)-Q(351,1388)<Q(123,10**7)
