"""Exact one-sided sensitivities. Requires the adjacent r31_chorus_strip.json."""
from itertools import combinations_with_replacement as cr,combinations,product
from fractions import Fraction as Q
from pathlib import Path
from collections import Counter
import json,sys
assert __debug__
here=Path(__file__)
base=json.loads(here.with_name('r31_chorus_strip.json').read_text())[1]
p=base['binary']
S=p['scale']
n=160
m=80
e=Q(4959006,19609729)
def rat(q):return {'num':q.numerator,'den':q.denominator}
assert S% e.denominator==0 and len(p['U'])==m
x=[int(e*S)]+[w for a,b in p['U'] for w in (a,b)]
D={}
for i,j,c,a,b,v in p['D']:
    assert (i,j,c,a,b) not in D
    D[i,j,c,a,b]=D[j,i,c,b,a]=len(x)
    x.append(v)
assert len(x)==9801 and all(type(w)==int for w in x)
def u(i,a):
    return 1+2*i+a
def hit(i):
    return 40<=i<48
def rows():
    # Each row is a list of signed indices for the deviation (constant omitted),
    # followed by its constant, pin flag and unpinned floor bucket.
    for i in range(m):
        for a in (0,1):
            yield (u(i,a),),0,hit(i),0
    for i,j in cr(range(m),2):
        for c,a,b in product(range(2),repeat=3):
            if i+j+c<m and c<=a+b<=1+c:
                yield (D[i,j,c,a,b],),0,any(map(hit,(i,j,i+j+c))),0
        for a,b,c in product(range(2),repeat=3):
            k=n-i-j-a-b-c
            if j<=k<m and 0<a+b+c<3:
                z=sorted([i+a,j+b,k+c])
                bucket=z[0] if z[0] in (16,17,18,19,20) and z[1]==64 else 0
                yield (-u(i,a),-u(j,b),-u(k,c)),2,any(map(hit,(i,j,k))),bucket
    for f in range(1,4):
        pairs=list(combinations(range(4),2))
        chambers=[]
        for bits in product(range(2),repeat=3):
            C=[bits[b-1] if not a else f-1-bits[5-a-b] for a,b in pairs]
            if not set(C)<={0,1}:continue
            R=[r for r in product(range(2),repeat=4) if sum(r)==f and
               all(c<=r[a]+r[b]<=1+c for (a,b),c in zip(pairs,C))]
            chambers.append((C,R))
        for i,j,k in cr(range(m),3):
            l=n-i-j-k-f
            if not k<=l<m:continue
            X=(i,j,k,l)
            for C,R in chambers:
                L=[(a,b,c) for (a,b),c in zip(pairs,C) if X[a]+X[b]+c<m]
                assert len(L)==3
                pin=any(map(hit,X)) or any(hit(X[a]+X[b]+c) for a,b,c in L)
                deg=[1]*4
                for a,b,c in L:
                    deg[a]-=1;deg[b]-=1
                assert sum(map(abs,deg)) in (2,4)
                for r in R:
                    terms=[u(X[t],r[t])*(1 if h>0 else -1) for t,h in enumerate(deg) for _ in range(abs(h))]
                    terms.extend(-D[X[a],X[b],c,r[a],r[b]] for a,b,c in L)
                    yield terms,0,pin,0
def value(v,terms):
    return sum(v[j] if j>0 else -v[-j] for j in terms)
def active():
    out=[]
    small=10*S
    total=0
    for z,constant,pin,bucket in rows():
        total+=1
        d=constant*S+value(x,z)
        for sign in ((1,-1) if pin else (-1,)):
            slack=(x[0] if pin else S)-sign*d
            assert slack>=0
            if slack:
                small=min(small,slack)
            else:out.append((z,sign,pin,bucket))
    return out,small,total
if __name__=='__main__':
    bundle=json.loads(here.with_suffix('.json').read_text())
    data=bundle['directions']
    prices={16:1126690,17:8740,18:0,19:8740,20:15384,0:0}
    den=58829187
    import importlib.util
    spec=importlib.util.spec_from_file_location('strip',here.with_name('r31_chorus_strip.py'))
    vmod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(vmod)
    cert=vmod.check(base)
    assert cert==base['summary'] and cert['positive_floor']==rat(e)
    paid=Counter()
    for X,h,w in cert['off']:
        paid[X[0]]-=w
    assert set(paid)=={16,17,19,20}
    for j,price in prices.items():
        assert Q(paid[j],cert['P'])==Q(price,den)
    assert bundle['prices']=={str(j):rat(Q(price,den)) for j,price in prices.items()}
    assert bundle['radius']==rat(Q(1,4000000))
    if '--red-price' in sys.argv:
        assert paid[17]==0, ('missing triple at 17',Q(paid[17],cert['P']))
    act,least,total=active()
    print('active',len(act),'vertices',total,'min slack',Q(least,S),flush=True)
    assert total==160+9720+3321+481240
    assert len(act)==24379
    assert Q(least,S)==Q(1690,176487561)>Q(36,4000000)
    if '--red-radius' in sys.argv:
        assert Q(least,S)>Q(36,3700000), ('insufficient slack for this test',Q(least,S))
    if '--red-star' in sys.argv:
        assert all(len(z)<=5 for z,_,_,_ in act), 'triangle has seven terms'
    assert sorted((row['center'],row['step']) for row in data)==sorted(product(prices,(-1,1)))
    for row in data:
        j,s,v,L=row['center'],row['step'],row['coeff'],row['scale']
        assert len(v)==len(x) and type(L)==int and L>0
        assert all(type(t)==int and abs(t)<=5*L for t in v)
        assert v[0]*den==-s*L*prices[j]
        for z,sign,pin,k in act:
            cost=v[0] if pin else (L*s if k==j or (j==0 and k==18) else 0)
            if '--red' in sys.argv and j==19 and s==1 and k==19:
                cost=0
            assert sign*value(v,z)<=cost,(j,s,k,z)
    print('directions verified')
