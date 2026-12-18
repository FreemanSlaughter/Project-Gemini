"""Integer rectangles for the three-length census. Replay with --red to falsify a higher refund."""
from array import array
from fractions import Fraction as F
from pathlib import Path
from math import comb
import json,sys
assert __debug__
def q(x): return dict(num=x.numerator,den=x.denominator)
# (3,3,3,5,6)/20 has three small parts, two large and all six
# mixed pairs visible. All SS pairs and SSS triples are visible, LL is not.
def trial(g): return 3*(1+g)+3*(1-2*g)+1+2+6*(1-g)
red=trial(F(134,100))
assert (red if '--red' in sys.argv else trial(F(4,3)))>=3, f'mixed five pay {red} below 3'
# m small, j large. Three times the score. If m>=4 and j>=3,
# each LL is visible since the other five parts exceed 1/10 each.
cases=[]
for m in range(2,10):
    for j in range(6):
        if 3*m+5*j>=30: continue
        # All six large parts equal to 1/6 would have m=0.
        lower=7*m-5*comb(m,2)+3*comb(m,3)+min(0,3-m)*j
        if m>=4 and j>=3: lower+=3*comb(j,2)
        assert lower>=3+6*((m+j)%2), (m,j,lower)
        cases.append([m,j,lower])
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
    # All three small implies visible, 1/(3!)=1/6.
    T=F(loghi[n//6],S)**3/6
    A+=F(loghi[n//6],3*S)
    plus=F(lo,S)*R*F(4,3)
    cost=F(hi,S)*(A+T)
    floor=t*(D+plus-cost)/3
    print(t,float(floor),float(F(lo,S)),float(F(hi,S)))
    return {k:q(v) for k,v in dict(t=t,omega_lo=F(lo,S),omega_hi=F(hi,S),mass_lo=D,base_hi=A,refund_lo=R,triples_hi=T,floor_lo=floor).items()}
rows=[row(j*H//100) for j in (900,920,924)]
for r,claim in zip(rows,[F(6528,100000),F(1224,100000),F(162,100000)]):
    assert F(r['floor_lo']['num'],r['floor_lo']['den']) > claim
    r['claim']=q(claim)
    r['refund_scaled_lo']=q(F(4,3)*F(r['refund_lo']['num'],r['refund_lo']['den']))
data=dict(mesh=H,scale=S,red_five=q(red),triple_score_lower=cases,rows=rows)
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv: path.write_text(json.dumps(data,indent=2)+'\n')
assert data==json.loads(path.read_text())
