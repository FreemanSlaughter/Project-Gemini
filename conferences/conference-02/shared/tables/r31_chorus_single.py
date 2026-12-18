"""Exact weighted pinning certificate. Use --red or --red-327 to break one cancellation."""
from fractions import Fraction as Q
from collections import Counter
from itertools import combinations
import json,sys,math
from pathlib import Path
assert __debug__

def rat(x):
    return dict(num=x.numerator,den=x.denominator)

def check(a,red=False):
    c=Counter()
    n=a['n']
    price=0
    outside=[]
    for index,(X,w) in enumerate(a['rows']):
        assert type(w)==int and w and all(type(v)==int and v>0 for v in X)
        assert X==sorted(X) and sum(X)==n and 2<=len(X)<=4
        if red and index==0:w-=1
        hit=False
        for h in range(len(X)+1):
            for S in combinations(X,h):
                t=sum(S)
                assert 2*t!=n and 4*t!=n and 10*t!=3*n
                if 4*t>n and 10*t<3*n:hit=True
                if 2*t<n:c[S]+=(-1)**len(X)*w
        if hit:price+=abs(w)
        else:
            assert len(X)==3 and 2*X[-1]<n and w<0
            outside.append((X,-w))
    res={k:v for k,v in c.items() if k and v}
    assert not res,('nonzero coefficient',res)
    ((X,loss),)=outside
    g=math.gcd(c[()],price,loss)
    row=[v//g for v in (c[()],price,loss)]
    q=Q(c[()]-loss,price)
    b=Q(c[()]-loss,loss)-Q(price,4*loss)
    if n==267:assert q<Q(2526,10000)
    else:assert q>Q(2526,10000) and b==Q(1,8)
    if n==447:
        assert row==[51,186,4] and X==[45,179,223]
        assert q==Q(47,186)>Q(3438933,13613314)
    return dict(count=len(a['rows']),off_band=X,divisor=g,normalized=row,
                floor=rat(q),required_deficit_at_quarter=rat(b))

if __name__=='__main__':
    data=json.loads(Path(__file__).with_suffix('.json').read_text())
    assert [a['n'] for a in data]==[267,327,447]
    for a in data:
        d=check(a,'--red-'+str(a['n']) in sys.argv or ('--red' in sys.argv and a['n']==447))
        assert d==a['summary']
        print('PASS',a['n'],d)
