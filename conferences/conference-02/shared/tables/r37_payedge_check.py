"""W = 1 plus sum of entries divided by den, in binomial cycle marks."""
from collections import Counter
from fractions import Fraction as Q
from math import comb, factorial, prod
from pathlib import Path
import json

def parts(n,k):
    if not n:
        yield ()
    for i in range(min(n,k),0,-1):
        for v in parts(n-i,i):
            yield (i,)+v

for row in json.loads(Path(__file__).with_name('r37_payedge.json').read_text()):
    L,n,d=(row[t] for t in ('L','n','den'))
    assert n==2*L+3 and d>0 and L%2==0
    assert all(p and min(p)>0 and (sum(p)<=L or p==[L+1]) for p,v in row['entries'])
    coeff=[(list(Counter(p).items()),v) for p,v in row['entries']]
    def num(c):
        return d+sum(v*prod(comb(c[j],k) for j,k in ps) for ps,v in coeff)
    assert min(num(Counter(p)) for p in parts(n,n))>=0
    A=n*(1+sum(Q(v,d*prod(j**k*factorial(k) for j,k in ps)) for ps,v in coeff))
    gain=Q(2*n,L+2)-A
    assert gain>Q(8,100)
    print(L,gain,float(gain))
