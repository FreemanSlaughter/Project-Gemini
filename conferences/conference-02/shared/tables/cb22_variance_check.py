"""Verify lower bounds for the weighted semiprime price on prime-free cycle grids.
No optimizer or floating point needed. Prefixes have total strictly below h.
"""
from collections import Counter
from fractions import Fraction as F
from math import factorial,prod,comb
from pathlib import Path
import json

def parts(n,lo=1):
    if n==0:
        yield ()
    for i in range(lo,n+1):
        for L in parts(n-i,i):
            yield (i,)+L

def weight(L):
    return F(1,prod(i**k*factorial(k) for i,k in Counter(L).items()))

def sublists(L,h):
    cnt=Counter(L)
    def rec(items,b,room,m):
        if not items:
            yield b,m
            return
        i=items[0]
        for k in range(min(cnt[i],room//i)+1):
            yield from rec(items[1:],b+(i,)*k,room-i*k,m*comb(cnt[i],k))
    yield from rec(sorted(cnt),(),h-1,1)

def verify(n,coeff,target):
    h=n//2
    B=[b for j in range(h) for b in parts(j)]
    assert set(B)==set(coeff)
    mu=sum(weight(b)*coeff[b] for b in B)
    mass=F(0)
    for L in parts(n):
        if len(L)==1: continue
        v=sum(coeff[b]*m for b,m in sublists(L,h))
        cost=L[0] if len(L)==2 else 0
        mass+=weight(L)*max(0,v-cost)**2
    # log 2 = 2 atanh(1/3) with geometric tail
    logupper=F(693147181,10**9)
    assert 2*sum(F(1,(2*j+1)*3**(2*j+1)) for j in range(12))+F(9,4*3**25)<logupper
    d=mu-target*logupper
    assert d>0 and d*d>2*mass
    return mu,mass,d*d-2*mass

if __name__=='__main__':
    doc=json.loads(Path(__file__).with_name('cb22_variance.json').read_text())
    for n in (11,15,21,25,31):
        row=doc[str(n)]
        def frac(x):return F(int(x['num']),int(x['den']))
        coeff={tuple(x['B']):frac(x) for x in row['y']}
        target=frac(row['floor'])
        results=verify(n,coeff,target)
        assert results==tuple(frac(row[k]) for k in ('mean','mass','gap'))
        print(n,len(coeff),target,'OK')
