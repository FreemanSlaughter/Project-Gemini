"""Exact rank of the forced prefix rows, and the optimal alternating exchange.
No LP. Run --red to drop the second prefix at u=5."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import prod, factorial
from pathlib import Path
import sympy as sp
import sys,json
assert __debug__
def rat(x):
    x=F(x)
    return dict(num=x.numerator,den=x.denominator)
@lru_cache(None)
def parts(n,i=1):
    if n==0:return ((),)
    return tuple((j,)+C for j in range(i,n+1) for C in parts(n-j,j))
def w(L):return F(1,prod(i**m*factorial(m) for i,m in Counter(L).items()))
def poly(L):
    c=[1]+[0]*sum(L)
    for i in L:
        for j in range(len(c)-1,i-1,-1): c[j]-=c[j-i]
    for j in range(1,len(c)): c[j]+=c[j-1]
    assert c.pop()==0
    return c
def rankrow(u):
    # A basis of completions avoiding (u,1)
    basis=[(u+1,),(u-1,2)]+[(u+1-i,)+(1,)*i for i in range(2,u+1)]
    assert len(set(basis))==u+1 and all(u not in C for C in basis)
    rows=[poly((u-1,)+C) for C in basis]
    one=sp.polys.matrices.DomainMatrix.from_list_sympy(len(rows),2*u,rows).to_field().rank()
    assert one==u+1
    if u>3 and not ('--red' in sys.argv and u==5):
        rows.extend(poly((1,1,u-3)+C) for C in basis)
    cut=sp.polys.matrices.DomainMatrix.from_list_sympy(len(rows),2*u,rows).to_field().rank()
    rows.append(poly((2*u,)))
    rank=sp.polys.matrices.DomainMatrix.from_list_sympy(len(rows),2*u,rows).to_field().rank()
    assert rank==2*u-(u%2),('residual dimension',u,2*u-rank)
    assert rank==cut+1
    if u%2:assert all(sum(x*(-1)**i for i,x in enumerate(row))==0 for row in rows)
    return dict(u=u,one=one,two=cut,with_singleton=rank)
def test(u,s):
    h=u*s
    A=(2*u+1 if s==1 else 1)*(2*s)**(2*u)//2
    B=2*s*s*(u-1)
    t=F(4*h,A+B)
    val=t*A
    assert 2*h<val<4*h
    changes={}
    for k in [2*u,u]:
        for C in parts(k):
            if not all(i%2 for i in C): continue
            R=C if k==2*u else tuple(sorted(C+(u,)))
            L=tuple(sorted((1,)+tuple(i*s for i in R)))
            changes[L]=changes.get(L,0)+(1 if k==2*u else -1)*w(C)*2**(len(C)-1)
    for L,dm in changes.items():
        m=L.count(h)
        assert dm/w(L)==L.count(1)*F((2*s)**(len(L)-1),2)*(1-F(u*m,2))
        d=2*h*m+t*dm/w(L)
        assert 0<=d<=val
        if L==(1,h,h) or len(L)==2*u+1:assert d==val
    assert changes[1,h,h]*2*h*h==-B
    return dict(u=u,s=s,h=h,A=A,B=B,theta=rat(t),peak=rat(val),support=len(changes))
doc=dict(tier='Exact prefix ranks and endpoint checks',framework='Residual 2u hook polynomials and arbitrary u withdrawals',
         ranks=[rankrow(u) for u in range(3,21)],
         tests=[test(u,s) for u in range(3,16,2) for s in (1,2,3)])
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(doc,indent=2)+'\n')
assert doc==json.loads(p.read_text())
print('ranks',len(doc['ranks']),'endpoint rows',len(doc['tests']),'changed entries',sum(t['support'] for t in doc['tests']))
