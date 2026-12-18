"""Cellwise second moments on the simplex. See r32_cellcs.md."""
from math import factorial as fac,prod,comb,isqrt
from fractions import Fraction as F
from functools import lru_cache
from itertools import groupby,product
from collections import defaultdict
from pathlib import Path
import sys,json
def parts(k,n,lo=0):
 if k==1:
    if n>=lo:yield (n,)
    return
 for a in range(lo,n//k+1):
    for b in parts(k-1,n-a,a):yield (a,)+b
def orbit(A):
 return fac(len(A))//prod(fac(len(list(g))) for _,g in groupby(A))
def mult(A,B):
 C=[0]*(len(A)+len(B)-1)
 for j,x in enumerate(A):
    for i,y in enumerate(B):C[i+j]+=x*y
 return C
def poly(k,M,c):
    D=(2*len(c)+1-k)//2
    h=[c[k//2-1+j]*fac(k+2*j)*M**(2*(D-j)) for j in range(D+1)]
    terms={}
    for d in range(2*D+1):
        for a in parts(k,d):
            q=[1]
            for t in a:q=mult(q,[comb(2*t+2,2*i+1) for i in range(t+1)])
            v=sum(q[i]*h[i]*h[d-i] for i in range(max(0,d-D),min(d,D)+1))
            den=prod(fac(2*t+2) for t in a)
            assert v%den==0
            terms[tuple(2*t for t in a)]=v//den
    return terms
@lru_cache(None)
def conv(A):
 if not A:return [[1]]
 H=conv(A[:-1]);a=A[-1]
 B=[[0]*(len(H[0])+a) for j in range(len(H)+1)]
 for j,Z in enumerate(H):
    for i,z in enumerate(Z):
        B[j][i+a]+=fac(a)*z
        for t in range(a+1):B[j+1][i+t]-=z*(fac(a)//fac(a-t))
 return B
@lru_cache(None)
def powers(A,r,d):
    k=len(A)
    return sum(sum(v*(fac(d)//fac(k-1+i))*(r-j)**(k-1+i) for i,v in enumerate(Z)) for j,Z in enumerate(conv(A)) if j<r)
def expand(k,terms,r,d):
    P=defaultdict(int)
    for a,v in terms.items():
        if not v:continue
        v*=orbit(a)
        for e in product(*(range(t+1) for t in a)):
            z=tuple(sorted(t-i for t,i in zip(a,e)))
            P[tuple(sorted(e))]+=v*prod(comb(t,i) for t,i in zip(a,e))*powers(z,r,d)
    for e,v in P.items():
        assert v%orbit(e)==0
        P[e]=v//orbit(e)
    return P
def bound(k,M,c):
    deg=len(c)*2+1
    d=2*deg-k-1
    terms=poly(k,M,c)
    @lru_cache(260000)
    def mon(A,e):
        if len(A)==1:return A[0]**e[0]
        return sum(A[0]**x*mon(A[1:],e[:i]+e[i+1:]) for i,x in enumerate(e) if not i or x!=e[i-1])
    s=q=vtotal=count=0
    for r in range(1,min(k,M+1)):
        P=expand(k,terms,r,d)
        vol=powers((0,)*k,r,d)
        for a in parts(k,M-r):
            count+=1
            a=a[::-1];val=sum(v*mon(a,e) for e,v in P.items())
            assert val>=0
            s+=orbit(a)*(isqrt(val*vol*10**30)+1)
            q+=orbit(a)*val
            vtotal+=orbit(a)*vol
    mon.cache_clear()
    assert vtotal*fac(k-1)==fac(d)*M**(k-1)
    assert q==sum(v*orbit(a)*prod(fac(t) for t in a)*(fac(d)//fac(sum(a)+k-1))*M**(sum(a)+k-1) for a,v in terms.items())
    return F(s*2**(k-1),10**15*fac(k)*fac(d)*M**(deg-1)),count
def rat(x):return dict(num=x.numerator,den=x.denominator)
def run():
    if not __debug__:raise RuntimeError('assertions required')
    c=[79059,-390298,1105149,-1833150,1761819,-908410,194396]
    Ns=[96,48,30,22,14,10,3]
    E=sum(a*b for a,b in zip(c,range(3,16,2)))
    assert E==9999 and sum(c)==8565
    B=[sum(F(comb(i,j),comb(6,j))*v for j,v in enumerate(c) if j<=i) for i in range(7)]
    assert min(B)==8565
    Ry=[]
    for k,N in zip(range(3,16,2),Ns):
        v,n=bound(k,N,c)
        price=F(-(-v*10**6//1),10**6)
        print('k',k,'cells',n,'absolute integral upper, millionths',int(price*10**6),flush=True)
        Ry.append(dict(k=k,N=N,cells=n,absolute=rat(v),up=rat(price)))
    total=sum(F(r['up']['num'],r['up']['den']) for r in Ry)
    cost=(total+E-sum(c))/2
    limit=E/cost
    floor=(E-2*cost)/sum(c)
    print('M and p(2) floors in millionths',limit*10**6//1,floor*10**6//1,flush=True)
    target=F(226 if '--red' in sys.argv else 225,100)
    assert limit>target,f'bound misses {target}, deficit in millionths {(target-limit)*10**6//1}'
    doc=dict(tier='Elementary polynomial integration and rational enclosures',framework='Single odd projection on the full simplex, no shift-two claim',coefficients=c,bernstein=list(map(rat,B)),E=E,P0=sum(c),rows=Ry,positive=rat(cost),cap=rat(limit),p2=rat(floor))
    f=Path(__file__).with_suffix('.json')
    if '--write' in sys.argv:f.write_text(json.dumps(doc,indent=2)+'\n')
    assert json.loads(f.read_text())==doc
    print('PASS')
if __name__=='__main__':run()
