"""Exact enclosure of the three-factor integral, density dx dy/(6xyz).
Run with Python 3.10+, --red deletes the product of the two marks.
"""
import json, sys
from pathlib import Path
from math import comb, factorial, lcm, ceil, floor
from fractions import Fraction as Q
assert __debug__
G={1:Q(-1,2),9:Q(24,19*18),49:Q(-2,7*98),161:Q(3,133*322)}
G[0]=-sum(G.values())
C=Q(60,64)
L=40
inflate=1+Q(1,2**L)
M,N=240,384
U,R=32,64
def evaluate(t):
    return sum(g*t**n for n,g in G.items())

# On the balanced triangle each coordinate contributes f(2x).
f={1:-G[0]}
for n,g in G.items():
    if n: f[n]=f.get(n,0)-g
    f[n+6]=-C*g
assert min(sum(g*comb(k,n)/comb(167,n) for n,g in f.items()) for k in range(168))==0
H=[Q(0)]
for i in range(1,max(f)+L+1): H.append(H[-1]+Q(1,i))
balanced=sum(g*H[n+i]/((n+i)*2**i) for n,g in f.items() for i in range(L+1))

# On z>1/2 put r=2(x+y), u=x/(x+y). P=Q_3/(r*u*(1-u)).
# Represent each term as (r-degree, coefficient, interval of u^j+(1-u)^j).
# None denotes u^5*(1-u)^5.
terms=[]
for n,g in G.items():
    if n>1: terms.append((n-1,g,(0,n-1)))
    if n: terms.append((n+5,C*g,(5,n+5)))
    if '--red' not in sys.argv: terms.append((n+11,C*C*g,None))
for r,u in ((Q(1,2),Q(1,2)),(Q(7,8),Q(1,5)),(Q(1),Q(2,3))):
    v=1-u
    p=sum(g*r**n*(sum(u**j+v**j for j in range(*iv)) if iv else (u*v)**5)
          for n,g,iv in terms)
    a,b=1+C*(r*u)**6,1+C*(r*v)**6
    assert p*r*u*v==G[0]-a*evaluate(r*u)-b*evaluate(r*v)+a*b*evaluate(r), 'lost mixed mark'
ds=lcm(*(g.denominator for n,g,iv in terms))
powers=[n for n,g,iv in terms]
J=max(iv[1] for n,g,iv in terms if iv)
def column(sums,cross):
    return [int(ds*g)*(sums[iv[1]]-sums[iv[0]] if iv else cross) for n,g,iv in terms]

# Lower bound by integrating the geometric truncation times the signed
# polynomial on each cell, then discarding negative cells.
def integ(i,j,s,d):
    m=(j+1)*s**(j+1)
    assert d%m==0
    return ((i+1)**(j+1)-i**(j+1))*(d//m)
du=U**J*lcm(*range(1,J+1))
K=max(powers)+L+1
dr=R**K*2**L*lcm(*range(1,K+1))
cells=[]
for i in range(U):
    sums=[0]
    for j in range(J):
        sums.append(sums[-1]+integ(i,j,U,du)+integ(U-i-1,j,U,du))
    cells.append(column(sums,sum((-1)**h*comb(5,h)*integ(i,5+h,U,du) for h in range(6))))
mass=0
for k in range(R):
    radial=[integ(k,j,R,dr) for j in range(K)]
    weights=[sum(radial[n+i]//2**i for i in range(L+1)) for n in powers]
    mass+=sum(max(0,sum(a*b for a,b in zip(col,weights))) for col in cells)
lower=Q(mass,2*ds*du*dr)

# Upper bound by positivity of the tensor Bernstein basis.
assert M>=J and N>=max(powers) and M%2==0
du=factorial(M)
dr=lcm(*(comb(N,n) for n in powers))
cols=[]
for j in range(M//2+1):
    sums=[0]
    for i in range(J):
        sums.append(sums[-1]+(comb(j,i)+comb(M-j,i))*(du//comb(M,i)))
    cross=comb(j,5)*comb(M-j,5)*factorial(5)**2*factorial(M-10)
    cols.append(column(sums,cross))
mass=0
scale=10**18
for k in range(N+1):
    weights=[comb(k,n)*(dr//comb(N,n)) for n in powers]
    positive=[max(0,sum(a*b for a,b in zip(col,weights))) for col in cols]
    # Integral in r of B_{k,N} times the geometric truncation.
    term=w=Q(1,N+1)
    for i in range(1,L+1):
        term*=Q(k+i,2*(N+1+i))
        w+=term
    mass+=(2*sum(positive)-positive[-1])*ceil(scale*w)
upper=inflate*Q(mass,2*ds*du*dr*(M+1)*scale)

def rat(q):
    return dict(num=q.numerator,den=q.denominator)
def enclose(lo,hi):
    assert 0<=lo<=hi
    S=10**10
    return [rat(Q(floor(S*lo),S)),rat(Q(ceil(S*hi),S))]
# Alternating expansion of the limiting reference expectation, through m=3.
def reference(m):
    integral=sum(Q(a,b*(6*m+j)) for j,a,b in [(0,1,1),(8,-24,19),(48,2,7),(160,-3,133)])
    return integral*Q((-7200)**m,factorial(m)*2**(6*m)*factorial(6*m-1))
ref_hi=1+reference(1)+reference(2)
ref_lo=ref_hi+reference(3)
target=Q(1447578,10**7)
assert ref_lo-4*(balanced*inflate+upper+target)>Q(9,10**8)
out=dict(reference=enclose(ref_lo,ref_hi),sufficient_tail=rat(target),
         framework='Q3 positive part with marks 1+60x^6 and density dx dy/(6xyz)',
         red='deleting the mixed mark fails the direct identity',
         bernstein_degrees=[M,N],cells=[U,R],geometric_degree=L,
         balanced=enclose(balanced,balanced*inflate),unbalanced=enclose(lower,upper),
         total=enclose(balanced+lower,balanced*inflate+upper))
print(out)
assert (inflate-1)*balanced+upper-lower < Q(1,1000)
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv: path.write_text(json.dumps(out,indent=2)+'\n')
assert json.loads(path.read_text())==out
