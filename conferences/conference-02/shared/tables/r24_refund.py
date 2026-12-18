"""Integer rectangles for the three-length census. Replay with --red to falsify a lower triple cost."""
from array import array
from fractions import Fraction as F
from pathlib import Path
from math import comb
import json,sys
assert __debug__
def q(x): return dict(num=x.numerator,den=x.denominator)
def score(m,c): return 2*m-comb(m,2)+c*comb(m,3)
red=score(7,F(7,25))
assert (red if '--red' in sys.argv else score(7,F(3,10)))>=3, f'seven equal parts have weight {red} below 3'
H=30000
S=10**14
N=10*H
# b_1=1 on [1,infinity), b_k(v) = integral_{k-1}^{v-1} b_{k-1}(u)/u du.
# Lower and upper rounding, adapting Lacuna's r24_nine.py. B is sum b_k.
L=array('q',[S])*(N+1)
U=L[:]
bl=L[:]
bu=U[:]
tot=[(bl,bu)]
for k in range(2,11):
    l=array('q',[0])*(N+1)
    u=l[:]
    for j in range(k*H+1,N+1):
        i=j-H
        l[j]=l[j-1]+bl[i-1]//i
        u[j]=u[j-1]+(bu[i]+i-2)//(i-1)
        L[j]+=l[j]
        U[j]+=u[j]
    bl,bu=l,u
    tot.append((l,u))
# Lower/upper bounds for log(j/H).
loglo=[0]*(N+1)
loghi=[0]*(N+1)
for j in range(H+1,N+1):
    loglo[j]=loglo[j-1]+S//j
    loghi[j]=loghi[j-1]+(S+j-2)//(j-1)
def row(n):
    assert n%6==0
    t=F(n,H)
    lo=min(L[j]*H//(j+1) for j in range(n//2,n))
    hi=max((U[j+1]*H+j-1)//j for j in range(n//2,n))
    # M+2O at t. Divide by t for the common normalization.
    D=F(H*sum((1+2*(k%2))*v[n] for k,(v,_) in enumerate(tot,1)),S*n)
    # Singletons and visible pairs, then the extra small singleton.
    A=F(loghi[n//2]+loghi[n//6]+sum((loghi[j+1-H]+j-1)//j for j in range(2*H,n//2)),S)
    # Ordered pairs with the first small. Each small-small pair refunded twice.
    R=F(sum(loglo[n//2-j-1]//(j+1) for j in range(H,n//6)),S)
    # All three small implies visible, 3/(10*3!)=1/20.
    T=F(loghi[n//6],S)**3/20
    plus=F(lo,S)*R
    cost=F(hi,S)*(A+T)
    floor=t*(D+plus-cost)/3
    print(t,float(floor),float(F(lo,S)),float(F(hi,S)))
    return {k:q(v) for k,v in dict(t=t,omega_lo=F(lo,S),omega_hi=F(hi,S),mass_lo=D,base_hi=A,refund_lo=R,triples_hi=T,floor_lo=floor).items()}
rows=[row(9*H),row(91*H//10)]
for row,claim in zip(rows,[F(3679,100000),F(687,100000)]):
    assert F(row["floor_lo"]["num"],row["floor_lo"]["den"]) > claim
    row['claim']=q(claim)
data=dict(mesh=H,scale=S,red_seven=q(red),rows=rows)
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv: path.write_text(json.dumps(data,indent=2)+'\n')
assert data==json.loads(path.read_text())
