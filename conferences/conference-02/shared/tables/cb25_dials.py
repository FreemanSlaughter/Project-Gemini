"""Extension of s5_lacuna_drift to the drift and the two-dial correction.
The rational boxes bound the continuum integrals and limiting Taylor coefficients.
--red tries to meet the necessary slope with weighted degree five.
"""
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
c=Q(3,5)
vol_lo=vol_hi=0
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
    # 12 V4 = integral 9 I(t,4.5) / [t(9-t)] dt from 4.5 to 8
    vol_lo+=9*G*A//((t+1)*(9*G-t))
    vol_hi+=up(9*G*B,t*(9*G-t-1))
    l,w=R[t]
    mn=min(mn,(a*l+c*(C-Q(B,3)))/S)
    mx=max(mx,(b*w+c*(D-Q(A,3)))/S)
print('triple attenuation, semiprime min/max',*[float(x) for x in (a,b,mn,mx)])
assert mn>0 and mx<1
m3=c*max(p[1] for p in P)/S
assert m3<1
vols=[Q(v,12*S) for v in (vol_lo,vol_hi)]
ds=[3+6*c*v for v in vols]
assert 4<ds[0]<=ds[1]<Q(9,2)
print('V4, D',*[float(x) for x in vols+ds])
# n times the ordinary expectations of Z(m1/n), m1 Z(m1/n), Z(2m2/n)
# as polynomials in 1/n. The latter is unchanged on multiplying by m1.
from math import comb
def moment(k,j):
    if not k:return Q(1)
    return sum(comb(k-1,i)*moment(i,j) for i in range(k))/j
def column(j,extra):
    return [coef*j**k*moment(k+extra,j) for k,coef in enumerate((0,9,-24,16)) if k]
matrix=[column(1,0),column(1,1),column(2,0)]
assert matrix==[[9,-48,80],[18,-120,240],[9,-72,176]]
assert 0<ds[1]/9<2*ds[1]/9<1
# Restrict to one axis at a time: quadratic y2 derivative <=4+1, other axes <=1.
assert 5+3<2*ds[0]
if '--red' in sys.argv:assert 5+3>=2*ds[0],'degree-five slope fails'
doc=dict(framework="s5_lacuna_drift fixed background. Cancellation of lambda and m1*lambda by bounded polynomial supported outside rough ninth. Limiting constants.",mesh=G,balanced_quadruple_mass=list(map(rat,vols)),drift=list(map(rat,ds)),moment_polynomials=[list(map(rat,row)) for row in matrix],degree_five_max_slope_bound=8)
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(doc,indent=1)+'\n')
assert doc==json.loads(p.read_text())
