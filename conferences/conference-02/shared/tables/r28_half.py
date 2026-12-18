"""Finite tests for r28_half.md. The general proof is on paper."""
from fractions import Fraction as Q
from itertools import combinations
from collections import Counter
from math import comb,prod,factorial
from pathlib import Path
import json,sys
if not __debug__:raise RuntimeError("assertions required")
def rat(x):return dict(num=x.numerator,den=x.denominator)
def parts(n):
    if not n:yield ();return
    for p in parts(n-1):
        yield p+(1<<(n-1),)
        for i,b in enumerate(p):
            yield p[:i]+(b|(1<<(n-1)),)+p[i+1:]
def wt(p):return prod(factorial(x.bit_count()-1) for x in p)
def subs(p):
    for i in range(len(p)+1):yield from combinations(p,i)
def cycle(N,T,n):
    # Exact symbolic rows of sum(1-density). Keys record block masks, j and buffer bit.
    R=len(T); L=1<<R; rem=N-sum(T)-n
    mass=[sum(x for i,x in enumerate(T) if u>>i&1) for u in range(L)]
    raw=Counter();rhs=Counter()
    for p in parts(R):
        for marked in subs(p):
            for b in (0,1):
                room=(N-1)//2-mass[sum(marked)]-b*rem
                for j in range(min(room,n)+1):
                    raw[marked,j,b]+=wt(p)*(-1)**(n+len(p))*(-2)**(len(marked)+b+j)*comb(n,j)
            omissions=R-sum(marked).bit_count()
            if omissions<=1:
                room=(N-1)//2-mass[sum(marked)]
                for j in range(min(room,n)+1):
                    rhs[marked,j,0]=wt(marked)*(-1)**(n+omissions)*2**len(marked)*(-2)**j*comb(n,j)
    assert raw==rhs
    return sum(x!=0 for x in rhs.values())
def dif(fs,j):return sum((-1)**(j-i)*comb(j,i)*fs[i] for i in range(j+1))
def weights(d,N,wrong=False):
    a=(N+7)//8
    a+=int(a%2==int(wrong))
    s=N//(12*d)
    s-=int(s%2==0)
    u=[a+i*s for i in range(d+1)]
    assert s*24*d>=N and 4*u[-1]<=N and 8*u[0]>=N
    L=[[Q(prod(t-v for v in u if v!=x),prod(x-v for v in u if v!=x)) for t in range(d+1)] for x in u]
    assert sum(abs(l[0]) for l in L)<=36**d
    for j in range(1,d+1):
        w=[Q((-1)**j,2**j)*dif(l,j) for l in L]
        if wrong:return (-1)**u[0]*w[0]
        assert all((-1)**x*v<0 for x,v in zip(u,w))
        assert sum(abs(v) for v in w)<=36**d*Q(4*d,N)**j
        for k in range(d+1):
            assert sum(v*comb(x,k)*(-2)**k for x,v in zip(u,w))==int(k==j)
    return rat(sum(abs(v) for v in w))
rows=[cycle(201,(15,15,15,15,15,10),n) for n in (0,9,20,49,50)]
bounds=[weights(d,4097) for d in (1,2,4,7,12,17)]
assert weights(4,4097,True)>0
if '--red' in sys.argv:assert weights(4,4097,True)<0,'even first node prices the wrong side'
if '--red-buffer' in sys.argv:cycle(201,(15,15,15,15,15,10),98)
doc=dict(scope='finite illustrations of cycle-buffer identity and one-sided interpolation',
    symbolic_rows=rows,weights=bounds)
path=Path(__file__).with_suffix('.json')
if '--make' in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(path.read_text())==doc
print('PASS',rows,len(bounds))
