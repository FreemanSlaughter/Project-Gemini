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
        if red and X==[n//8,2*n//5,19*n//40]:continue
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
    assert off and all(x[1]==2*n//5 and n//10<=x[0]<=n//8 for x,h,w in off)
    assert all(x>=n//10 for X,h,w in arm['rows'] for x in X)
    g=gcd(C,P,W)
    lo=Q(C-W,P); deficit=Q(4*(C-W)-P,4*W)
    return dict(count=len(arm['rows']),types=len(coeff)-1,C=C,P=P,W=W,normalized=[i//g for i in (C,P,W)],
                off=off,positive_floor=rat(lo),quarter_deficit=rat(deficit))
if __name__=='__main__':
    arms=json.loads(Path(__file__).with_suffix('.json').read_text())
    assert [arm['n'] for arm in arms]==[80,160]
    for arm in arms:
        n=arm['n']
        d=check(arm,('--red' in sys.argv and n==80) or '--red-'+str(n) in sys.argv)
        assert d==arm['summary']
        print('PASS',n,d['count'],d['types'],d['normalized'],d['positive_floor'])
    a,b=[arm['summary'] for arm in arms]
    assert a['normalized']==[5458,20025,394]
    assert a['off']==[[[8,32,40],[100,10,-110],-100880],[[10,32,38],[-110,100,10],-1560]]
    assert 100880==260*388 and 1560==260*6
    assert b['normalized']==[5345524,19609729,386518]
    assert len(b['off'])==7 and {X[0] for X,h,w in b['off']}=={16,17,19,20}
    lo=Q(4959006,19609729)
    hi=Q(8851622960,35002130829)
    assert b['positive_floor']==rat(lo)
    assert Q(351,1388)<Q(1688,6675)<lo<hi
    assert a['positive_floor']==rat(Q(1688,6675))
    assert (5064-20025*Q(351,1388))/6==Q(19,2776)
    assert hi-lo<Q(314,10**8)
    if '--red-gap' in sys.argv:
        assert hi-lo<Q(313,10**8),('gap',hi-lo)
    print('gap',hi-lo)
    import importlib.util
    spec=importlib.util.spec_from_file_location('quarter',Path(__file__).with_name('r31_echo_quarter.py'))
    v=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(v)
    for arm in arms:
        n=arm['n']
        p=arm['binary']
        assert len(p['U'])==n//2
        got=v.evaluate(p)
        assert json.loads(json.dumps(got))==p['result']
        costs={k:Q(z['num'],z['den']) for k,z in got['max_error'].items()}
        center=costs.pop('centers4')
        price=max(costs.values())
        assert rat(price)==arm['summary']['positive_floor']
        assert center>price
        if n==160:assert center==Q(355885513,882437805)
        assert all(z['num']>=0 for z in got['minimum_density'].values())
        if n==80:
            assert center==Q(823,2225)
            idx,(_,bits),amt=got['examples']['centers4']
            assert idx[:4]==[1,18,25,34] and bits==(1,0,0) and amt>0
        if '--red-center' in sys.argv:
            assert center<=price,('center',center,price)
        print('PASS binary vertices',n,price,'center',center)
