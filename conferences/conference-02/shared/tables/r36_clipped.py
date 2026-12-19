"""Symposium 7 Hall 040, 042. Gaps and smoothing on the 571 long rows."""
from collections import Counter
from itertools import product
from pathlib import Path
import numpy as np

def score(d):
    h=sum(d)
    pairs = [sum(x*(x-1) for x in d)] + [sum(x*y for x,y in zip(d,d[j:])) for j in (1,2,3)]
    q=sum(c*v for c,v in zip((4,7,4,1),pairs))
    return 10*h-3*len(d)-q
cost = {n:max(map(score,product(range(3),repeat=n))) for n in range(1,6)}
print(cost)
root=next(p for p in Path(__file__).resolve().parents if (p/'.cache/shifted_primes_3e7.npz').exists())
with np.load(root/'.cache/shifted_primes_3e7.npz') as data:
    primes=data['p'].astype(int)
X=15_000_000
isp=np.zeros(2*X+1,bool)
isp[primes]=True
rows=[]
for p in primes[(primes>104)&(primes**2<=X//103)].tolist():
    for r in primes[(primes>p)&(primes<=X//(103*p))].tolist():
        a=p*r
        lo=max(int(X**.125)+1,(X+2)//a+1)
        hi=min((2*X+2)//a,p-1)
        if hi-lo<103: continue
        q=np.arange(lo,hi+1)
        rows.append((len(q),np.flatnonzero(isp[q]&isp[a*q-2])))
print('rows,length,hits',len(rows),sum(L for L,h in rows),sum(len(h) for L,h in rows))
for B in (52,104):
    hist=Counter()
    totals=np.zeros(6,dtype=int)
    for L,hits in rows:
        for phase in range(B):
            n=(L-1+phase)//B+1
            d=np.bincount((hits+phase)//B,minlength=n)
            a=score(d)
            hist[n,a]+=1
            u=np.convolve(d,[1,2,1])
            totals += [n,10*len(hits)-3*n,10*len(hits)-3*n-a,cost[n],u@u,u[1:]@u[:-1]]
    print('B',B,'sum n, rhs, lhs, correction, energy, product',totals)
    for n in sorted(set(i for i,j in hist)):
        print('n,all,fail,worst,at worst',n,sum(v for (i,j),v in hist.items() if i==n),sum(v for (i,j),v in hist.items() if i==n and j>0),max(j for i,j in hist if i==n),hist[n,cost[n]])
