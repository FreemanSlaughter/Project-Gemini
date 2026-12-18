"""Small-grid exact exchange checks. No linear program."""
from collections import Counter,defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import comb
from math import prod, factorial
from pathlib import Path
import json, sys
assert __debug__
def rat(x):
    x=F(x)
    return dict(num=x.numerator,den=x.denominator)
@lru_cache(None)
def parts(n,k=1):
    if not n:return ((),)
    return tuple((j,)+z for j in range(k,n+1) for z in parts(n-j,j))
def w(L):return F(1,prod(i**m*factorial(m) for i,m in Counter(L).items()))
def exchange(h):
    u=next((i for i in range(3,h+1,2) if h%i==0),8)
    assert h%u==0
    s=h//u
    delta=defaultdict(F)
    def add(L,v):
        key=tuple(sorted((1,)+tuple(i*s for i in L)))
        delta[key]+=F(v)
    if u==8:
        for C,k in [((8,8),-4),((1,1,1,1,4,8),-3),((1,1,6,8),-8),
                    ((1,1,1,1,4,4,4),1),((1,1,1,1,6,6),2),((1,1,14),8),((6,10),4)]:
            add(C,F(k,4))
    else:
        for n in [u,2*u]:
            norm=0
            for L in parts(n):
                if any(i%2==0 for i in L):continue
                t=w(L)*2**(len(L)-1)
                norm+=t
                if n==u:add((u,)+L,-t)
                else:add(L,t)
            assert norm==1
    return u,delta
def run(h):
    u,d=exchange(h)
    n=2*h+1
    def a(L):return 2*h*L.count(h)*(len(L)%2)
    D=max(abs(x)/w(L) for L,x in d.items())
    eps=F(h,4)/D
    peak=(1,h,h)
    assert d[peak]==(-1 if u==8 else F(1-u,u*u))
    assert sum(map(abs,d.values()))<=F(15,2)
    first=sum(x*a(L) for L,x in d.items())
    assert first==(-19*h//2 if u==8 else -2*h*F(u-1,u)),(h,first)
    if '--red' in sys.argv:
        d[peak]=0
    for L,x in d.items():
        assert sum(L)==n and len(L)>=3
        if x<0:assert a(L)>=2*h
    # Direct ordinary prefix rows with relative densities.
    change={L:x/w(L) for L,x in d.items()}
    checks=0
    for b in range(h):
        for B in parts(b):
            total=sum(w(C)*change.get(tuple(sorted(B+C)),0) for C in parts(n-b))
            assert total==0,('prefix failed',h,B,total)
            checks+=1
    new={L:a(L)+eps*change.get(L,0) for L in parts(n)}
    assert min(new.values())==0 and new[(n,)]==0
    assert all(new[(j,n-j)]==0 for j in range(1,h+1))
    assert max(new.values())==new[peak]<4*h
    E2=sum(w(L)*v**2 for L,v in new.items())
    assert E2<2*h+4
    return dict(h=h,u=u,D=rat(D),step=rat(eps),peak=rat(new[peak]),second=rat(E2),
                prefix_checks=checks,first=rat(first),changes=[dict(L=list(L),dm=rat(x)) for L,x in sorted(d.items())])
def small():
    rows=[]
    for h,D in [(2,{():2,(1,):-1}),(4,{():18,(1,):-14,(1,1):10,(2,):-9,(1,1,1):-6,(1,2):3,(3,):-9})]:
        scale=1 if h==2 else 4
        assert sum(w(B)*d for B,d in D.items())==F(2*scale,h)
        vals=[]
        for L in parts(2*h+1):
            if len(L)<3:continue
            val=sum(d*prod(comb(L.count(i),k) for i,k in Counter(B).items()) for B,d in D.items())
            assert val<=scale*(L==(1,h,h))
            vals.append(dict(L=list(L),score=val))
        rows.append(dict(h=h,scale=scale,checks=vals))
    return rows
doc=dict(exceptions=small(),tier='Exact full-class exchange tests',framework='Odd grid n=2h+1, ordinary prefixes b<h, zero price',
         rows=[run(h) for h in (3,*range(5,17))])
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(doc,indent=2)+'\n')
assert doc==json.loads(p.read_text())
print('prefix checks',sum(r['prefix_checks'] for r in doc['rows']))
for r in doc['rows']:print(r['h'],r['u'],r['peak'])
