"""Symposium 7. Unweighted pairs on each fixed cofactor row. All full sliding origins.
Run from a studio or shared/tables. Read only the prime list from the conference cache.
R35 design uses B0=log(X)^2/(2*S2). Also report the finite B/B0 correction.
"""
from math import ceil, log, isqrt
from pathlib import Path
import numpy as np
S2=1.320323631693739
with np.load(Path(__file__).resolve().parents[2]/'.cache/shifted_primes_3e7.npz') as data:
    primes=data['p'].astype(np.int64)
isp=np.zeros(30000001,dtype=bool)
isp[primes]=True

def count(X,B,m,scale=1):
    W=m*B
    hi=X//(W-1)
    # q <= sqrt(2X+2). If a is composite, q < sqrt(a) <= sqrt(hi).
    least=np.arange(hi+1)
    squarefree=np.ones(hi+1,dtype=bool)
    for p in primes[primes<=isqrt(hi)][::-1]:
        least[p*p::p]=p
        squarefree[p*p::p*p]=False
    stats={}
    for a in range(isqrt(X)+1,hi+1,1):
        if a%2==0 or not squarefree[a]: continue
        low=max((X+2)//a+1,int(X**.125)+1)
        top=min((2*X+2)//a,least[a]-1)
        L=top-low+2-W
        if L<1:continue
        q=np.arange(low,top+1)
        hit=isp[q]&isp[a*q-2]
        cum=np.empty(len(q)+1,dtype=np.int64)
        cum[0]=0
        np.cumsum(hit,out=cum[1:])
        d=cum[B:]-cum[:-B]
        l,r=d[:L],d[-L:]
        pairs=[int(l@(l-1)+r@(r-1))/2]
        for j in range(1,m):
            pairs.append(int(l@d[j*B:j*B+L]+r@d[(m-1-j)*B:(m-1-j)*B+L])/2)
        mu=scale*log(X)/(2*log((2*X+2)/a))
        actual=B*S2/log(X)/log((2*X+2)/a)
        kind='semiprime' if isp[a] else 'longer'
        stats.setdefault(kind,np.zeros(4+m))
        stats[kind]+=np.array([1,L,L*mu**2,L*actual**2,*pairs])
    for kind,row in stats.items():
        n,L,M,N,*pairs=row
        print(X,B,m,kind,int(n),int(L),pairs,M,N)
        for den in [M,N]: print([round(x/den,6) for x in pairs])

for X in (1500000,5000000,10000000,15000000):
    B=ceil(log(X)**2/(2*S2))
    count(X,B,2)
    count(X,B,4)
count(15000000,52,2,0.5)
