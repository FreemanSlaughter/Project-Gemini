"""Directed enclosures for cap two with rough half census, t=9.
Units of 1/9. See s5_lacuna_drift.md. --red omits the quadruple repair."""
from fractions import Fraction as Q
from pathlib import Path
import sys,json
assert __debug__
G=1000
S=10**11
H=9*G//2
def up(n,d):return (n+d-1)//d
def pair(v):
    if v<=2*G or v>=9*G:return 0,0
    # log(v/max(1,v-4.5)-1) via twice atanh
    m=max(G,v-H)
    z=Q(v-2*m,v)
    assert 0<=z<=Q(7,11)
    a=2*sum(z**j/j for j in range(1,59,2))
    b=a+2*z**59/(59*(1-z*z))
    return int(S*a),int(S*b)+1
P=[pair(v) for v in range(9*G+3)]
def bounds(v): # v-1 to v+1, includes the turning point
    if v<=G:return 0,0
    return min(P[v-1][0],P[v+1][0]),max(P[v-1][1],P[v][1],P[v+1][1])
R=[bounds(v) for v in range(9*G+1)]
L=U=0
for x in range(G,H):
    l,u=R[9*G-x]
    L+=l*9*G//((x+1)*(9*G-x))
    U+=up(u*9*G,x*(9*G-x-1))
# 3 * mass in [L/S,U/S]
assert 3*S<2*L
def rat(x):
    return dict(num=x.numerator,den=x.denominator)
a,b=Q(3*S,2*U),Q(3*S,2*L)
c=Q(0) if '--red' in sys.argv else Q(3,5)
mn,mx=1,0
for t in range(H,8*G):
    # T in [t,t+1]/G, integral u from 1 to 4.5
    A=B=C=D=0
    for i in range(G,H):
        v=t-i
        l,w=R[v]
        if not w:continue
        lo=t*l//((i+1)*(v+1))
        hi=up((t+1)*w,i*(v-1))
        A+=lo
        B+=hi
        if i+1<=t-H:C+=lo
        if i<t+1-H:D+=hi
    l,w=R[t]
    mn=min(mn,(a*l+c*(C-Q(B,3)))/S)
    mx=max(mx,(b*w+c*(D-Q(A,3)))/S)
print('triple attenuation, semiprime min/max',*[float(x) for x in (a,b,mn,mx)])
assert mn>0 and mx<1
m3=c*max(p[1] for p in P)/S
assert m3<1
doc=dict(framework='Continuum rough ninth, exact half-prefix equalities, cap two, no sign constraint',mesh=G,triple_attenuation=[rat(a),rat(b)],quadruple=rat(c),pair_perturbation=[rat(mn),rat(mx)],dominant_triple_absolute_upper=rat(m3))
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(doc,indent=1)+'\n')
assert doc==json.loads(p.read_text())
