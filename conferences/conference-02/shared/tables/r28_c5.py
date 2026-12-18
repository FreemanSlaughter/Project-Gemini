"""Cellwise polynomial proof of the four-mode C5 positive bound. See r28_c5.md."""
from math import comb, factorial, lcm, prod
from itertools import combinations,permutations
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
import json, hashlib
from pathlib import Path
import sys
def vec(s):return [tuple(map(int,v)) for v in s.split()]
cells=[vec(s) for s in [
'11111 11110 22211 33222 21111',
'11110 22211 11000 33222 21111',
'11110 22211 11000 21111 21100',
'11110 11000 21111 31110 21100',
'11000 41111 21111 31110 21100',
'11110 11100 22211 11000 21100',
'20000 11000 10100 10010 10001']]
weights=[1,5,15,20,10,15,30]
@lru_cache(None)
def idx(n,r=5):
 if r==1:return [(n,)]
 return [(j,)+z for j in range(n+1) for z in idx(n-j,r-1)]
def form(V):
 L=lcm(*map(sum,V))
 X=[[L*x//sum(v) for x in v] for v in V]
 linear=defaultdict(int)
 for k in range(3):
    for S in combinations(range(5),k):
        Z=tuple(L-2*sum(v[i] for i in S) for v in X)
        assert min(Z)>=0 or max(Z)<=0
        s=-1 if min(Z)<0 else 1
        linear[tuple(s*t for t in Z)]+=s*(-1)**k
 den={(0,)*5:1}
 for col in zip(*X):
    d=defaultdict(int)
    for i,v in enumerate(col):
        if not v: continue
        for key,r in den.items():d[key[:i]+(key[i]+1,)+key[i+1:]]+=r*v
    den=d
 return L,{z:m for z,m in linear.items() if m},den
assert __debug__
N=24
S=10**10
S2=10**36
c=[19,-21,4,-2]
def atan_inv(x):
    r=sum(F((-1)**j,(2*j+1)*x**(2*j+1)) for j in range(32))
    return r,r+F(1,65*x**65)
a,b=atan_inv(5)
d,e=atan_inv(239)
pi0,pi1=16*a-4*e,16*b-4*d
assert 3<pi0<pi1<F(22,7)
def rat(x):return dict(num=x.numerator,den=x.denominator)
def ceil(x):return -(-x.numerator//x.denominator)
def det(v):
    return sum((-1)**sum(p[i]>p[j] for i,j in combinations(range(5),2))*prod(v[i][p[i]] for i in range(5)) for p in permutations(range(5)))
def verify_cells():
    codes=set()
    assert sum(weights)==96
    for j,V in enumerate(cells):
        w=(120 if j<6 else 5)*F(abs(det(V)),prod(map(sum,V)))
        assert w==F(weights[j],96)
        if j==6:
            assert all(2*v[0]>=sum(v) for v in V)
            continue
        assert all(tuple(sorted(v,reverse=True))==v and 2*v[0]<=sum(v) for v in V)
        code=[]
        for a,b in combinations(range(5),2):
            signs=[2*(v[a]+v[b])-sum(v) for v in V]
            assert min(signs)*max(signs)>=0 and sum(signs)!=0
            code.append(sum(signs)>0)
        codes.add(tuple(code))
    assert len(codes)==6
def bounds(L):
    ans=[]
    for j in range(2,N+1,2):
        q=F((-1)**(j//2)*sum(co*(2*i+1)**j for i,co in enumerate(c)),factorial(j)*comb(N,j)*(4*L)**j)
        # factor L^N avoids loss in high-degree terms
        q*=S2*L**N
        l,r=sorted([q*pi0**j,q*pi1**j])
        ans.append((l.numerator//l.denominator,ceil(r)))
    return ans
@lru_cache(None)
def elem(key):
    # e_j of multiset with given value-count pairs
    v=[1]
    for z,n in key:
        p=[comb(n,i)*z**i for i in range(n+1)]
        u=[0]*(len(v)+n)
        for i,t in enumerate(p):
            for j,r in enumerate(v):u[i+j]+=t*r
        v=u
    return tuple((v+[0]*(N+1-len(v)))[2::2])
def test(cell):
    L,lin,den=form(cells[cell])
    T=bounds(L)
    fact=prod(range(N-4,N+1))
    groups=[]
    for z,m in lin.items():
        groups.append((m,[(u,tuple(i for i,v in enumerate(z) if v==u)) for u in sorted(set(z)) if u]))
    # Bound the positive coefficient requirements in units S.
    need={}
    divisor=2880*S2*L**(N-5)
    for a in idx(N):
        E=[0]*(N//2)
        for m,grp in groups:
            key=tuple((z,sum(a[i] for i in g)) for z,g in grp)
            w=elem(key)
            for j,t in enumerate(w):E[j]+=m*t
        r=sum(t*T[j][t>0] for j,t in enumerate(E))
        if r>0:need[a]=-((-r*fact*S)//divisor)
    elem.cache_clear()
    if not need:return dict(count=0,mean=rat(F(0)))
    # Entries of the multiplication matrix, scaled by L^5 (N)_5.
    covers={a:[] for a in need}
    basis=idx(N-5)
    fa=list(map(factorial,range(N+1)))
    for k,b in enumerate(basis):
        bf=prod(fa[i] for i in b)
        for g,coef in den.items():
            a=tuple(i+j for i,j in zip(b,g))
            if a in need:
                covers[a].append((k,coef*prod(fa[i] for i in a)//bf))
    constraints=[(v,sum(t for _,t in v),need[a]) for a,v in covers.items()]
    assert all(h>0 for v,h,r in constraints)
    out=[0]*len(basis)
    for _ in range(7):
        inc=[-t for t in out]
        for v,h,r in constraints:
            extra=-((sum(t*out[k] for k,t in v)-r)//h)
            for k,t in v:
                if extra>inc[k]:inc[k]=extra
        out=[t+e for t,e in zip(out,inc)]
    assert min(out)>=0
    assert all(sum(t*out[k] for k,t in v)>=r for v,h,r in constraints)
    if '--red' in sys.argv and cell==3:
        assert all(sum(t*(out[k]//2) for k,t in v)>=r for v,h,r in constraints),'halving majorant fails'
    return dict(count=len(need),mean=rat(F(sum(out),S*len(out))),sum=sum(out),digest=hashlib.sha256(str(out).encode()).hexdigest())
if __name__=='__main__':
    verify_cells()
    total=F()
    rows=[]
    for i,w in enumerate(weights):
        row=test(i)
        q=F(row["mean"]["num"],row["mean"]["den"])
        total+=q*w/96
        print(i,row['count'],ceil(q*w*10**8/96),flush=True)
        rows.append(dict(cell=i,volume=rat(F(w,96)),**row))
    err=sum(abs(co)*(F(11,14)*(2*i+1))**(N+2) for i,co in enumerate(c))/(180*factorial(N-3))
    print('total,err,upper in 1e-8',*[ceil(z*10**8) for z in (total,err,total+err)])
    assert total+err<F(2078156,1000000)
    doc=dict(c=c,degree=N,scale=S,rows=rows,polynomial=rat(total),error=rat(err),upper=rat(total+err))
    path=Path(__file__).with_suffix('.json')
    if '--write' in sys.argv:path.write_text(json.dumps(doc,indent=1)+'\n')
    assert doc==json.loads(path.read_text())
