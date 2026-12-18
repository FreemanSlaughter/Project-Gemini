"""Half-level prefix pair bound. --red asks for one more degree than the rows allow.
The conditional odd permutation on 2R+2 saturates the moment bound locally.
It need not extend to a grid law on the original total.
"""
from math import comb,factorial,prod
from collections import Counter
from fractions import Fraction as F
from pathlib import Path
import sys,json
assert __debug__
def q(x): return dict(num=x.numerator,den=x.denominator)
def parts(n,u=1):
    if not n: yield ()
    for j in range(u,n+1):
        for p in parts(n-j,j): yield (j,)+p
def check(r):
    n=2*r+2
    gram=[[F() for j in range(r+1)] for i in range(r+1)]
    atom=F()
    for p in parts(n):
        if len(p)%2==0: continue
        mass=F(2,prod(i**k*factorial(k) for i,k in Counter(p).items()))
        if len(p)==1: atom+=mass
        coeff=[1]*(r+1)
        for i in p:
            for j in range(r,i-1,-1): coeff[j]-=coeff[j-i]
        for i,x in enumerate(coeff):
            for j,y in enumerate(coeff): gram[i][j]+=mass*x*y
    assert all(gram[i][j]==(i==j) for i in range(r+1) for j in range(r+1))
    assert atom==F(1,r+1)
    degree=r+int('--red' in sys.argv)
    assert atom*(degree+1)<=1, f'R={r}, atom={atom}, claimed cap={F(1,degree+1)}'
    return dict(r=r,atom=q(atom),forbidden=q(F(1,r+2)))
def row(h,d):
    upper=sum(F(1,1+(h-1-u)//2) for u in range(1,d+1))
    crude=F(2*d,h-d)
    assert upper<=crude
    return dict(n=2*h+1,d=d,log2_times_V_upper=q(upper),simple=q(crude))
data=dict(local_gram=[check(r) for r in range(1,9)],
    windows=[row(h,d) for h in range(2,20) for d in range(1,h)])
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv: p.write_text(json.dumps(data,indent=2)+'\n')
assert data==json.loads(p.read_text())
print(len(data['local_gram']),'local Gram matrices and',len(data['windows']),'pair windows passed')
