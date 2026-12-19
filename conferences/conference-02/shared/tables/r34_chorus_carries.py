"""Continuum uniform floor. Run next to r34_chorus_carries.json. No numerical solver."""
from fractions import Fraction as F
from itertools import product
from math import comb, prod
from collections import Counter
from pathlib import Path
import json, sys
if not __debug__: raise RuntimeError("Run without -O")
def parts(d,lo=1):
    if not d: yield ()
    for x in range(lo,d+1):
        for tail in parts(d-x,x): yield (x,)+tail
def worst(p,n):
    k=len(p)
    q=n+1-sum(p)
    # Distinguished first entry on the left. Count every complementary split once.
    c=(-1)**(k-1)*den
    keys,counts=zip(*Counter(p[1:]).items())
    for js in product(*(range(m+1) for m in counts)):
        if js==counts: continue
        A=(p[0],)+sum(((d,)*j for d,j in zip(keys,js)),())
        B=sum(((d,)*(m-j) for d,m,j in zip(keys,counts,js)),())
        mult=prod(comb(m,j) for m,j in zip(counts,js))
        c+=mult*max((-1)**(len(B)-1)*w.get((A,n-sum(A)-v),0)
                    +(-1)**(len(A)-1)*w.get((B,sum(A)+v),0)
                    for v in range(max(0,q-len(B)),min(q,len(A))))
    return c
tables=json.loads(Path(__file__).with_suffix('.json').read_text())
for n in range(3,16):
    tab=tables[str(n)]
    den=tab['den']
    assert type(den)==int and den>0
    w={(tuple(d),r):z for d,r,z in tab['num']}
    assert all(type(z)==int and z>=0 for z in w.values())
    assert all(r>=2 for d,r in w)
    for j in range(1,n-1):
        assert all(w.get((d,n-j),0)>0 for d in parts(j))
    if '--red' in sys.argv: w[((1,),n-1)]+=1
    H=sum(F(1,i) for i in range(1,n))
    rows=0
    for D in range(n,1,-1):
        for p in parts(D):
            if len(p)<=n+1-D: continue
            c=worst(p,n)
            if len(p)==2: assert H*c==-den, ('floor',p)
            elif D==n: assert c==0, ('tight',p)
            else: assert c<0, ('slack',p)
            rows+=1
    print(n,1/H,rows,'digit lists passed')
