"""R26. Upper price for CB24 030, affine mark. Uses r26_chorus_reference.json."""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import json,sys
assert __debug__
H=30000
S=10**20
def up(n,d):return (n+d-1)//d
def buchstab():
    # Twice H*S times the integral-equation numerator. Grid chord error <= 3/(8H^2).
    e=up(3*S,8*H**2)
    L=U=2*H*S
    lo=[];hi=[]
    for i in range(H,12*H+1):
        if i>2*H:
            j=i-2*H
            L+=lo[j-1]+lo[j]-2*e
            U+=hi[j-1]+hi[j]+2*e
        lo.append(L//(2*i));hi.append(up(U,2*i))
    return Q(min(lo[-H-1:])-e,S),Q(max(hi[-H-1:])+e,S)
L,U=buchstab()
# rho endpoints from x*rho(x)=integral(x-1,x) of rho. Convex on each mesh cell.
# r''<=2 on open cells. Trapezoidal overprice <= 1/(4H^2) per unit.
def dickman():
    e=up(S,2*H)
    hi=[S]*(H+1);lo=hi[:]
    a=b=H*S
    for i in range(H+1,16*H+1):
        j=i-H
        lo.append(max(0,(2*a-lo[j]-e)//(2*i-1)))
        hi.append(up(2*b-hi[j],2*i-1))
        a+=lo[i]-lo[j];b+=hi[i]-hi[j]
        assert lo[i]<=hi[i]
    return lo,hi
lo,hi=dickman()
def rat(x):return dict(num=x.numerator,den=x.denominator)
def ref(k):
    t=json.loads(Path(__file__).with_name('r26_chorus_reference.json').read_text())['rationals'][k]
    return Q(t['num'],t['den'])
P,N=ref('positive'),ref('negative')
lim=Q(14,100)-P-3*N
def charge(i):
    t=Q(i,1000);c=t/15-1
    a=t/30
    assert i==H*a and t/2-16-t/15>30
    def integral(f):return Q(2*sum(f[i:])-f[i]-f[-1],2*H*S)
    den=Q(1,10**12)
    # integrate by parts on [a,16], keep full width on remainder
    lower=2*L*((a+c)*Q(lo[i],S)-(16+c)*Q(hi[-1],S)+integral(lo)-Q(16-a,4*H**2))
    upper=2*U*((a+c)*Q(hi[i],S)+integral(hi))+t*den*Q(hi[i],S)
    tail=(t/2-16)*2*t*Q(hi[15*H],S)/16
    return lower-t*den*Q(hi[i],S),upper+tail,tail
assert Q(561459482,10**9)<L<=U<Q(561459485,10**9)
assert Q(2,factorial(29))<Q(1,10**12)
# The lower comparison uses the decreasing integral before imbalance and a uniform
# bound 126*1e-12 for imbalance on [125,125.882].
assert lim==Q(40381911535,10**12)
entries={}
for i in [125000,125882,125883,126000]:
    x,y,z=charge(i)
    entries[str(i)]={k:rat(q) for k,q in [('lower',x),('upper',y),('tail_upper',z),('slack',lim-y)]}
    print(i,float(x),float(y),float(z),float(lim-y))
threshold=Q(40072562711,10**12)
coarse=Q(40020915,10**9)
assert charge(125882)[0]-Q(126,10**12)>Q(40382878,10**9)>lim
assert charge(125883)[1]<Q(40379805,10**9)<lim
assert charge(126000)[1]<coarse<threshold
def gate(m):return Q(14,100)-coarse-P-(m-1)*N
assert gate(Q(5919,1000))>0>gate(Q(592,100))
if '--red' in sys.argv:assert charge(125882)[1]<lim,'125.882 exceeds the allowance'
if '--red-cap' in sys.argv:assert gate(Q(592,100))>0,'5.920 exceeds this certificate'
data=dict(scope='CB24 030 signed linear-sieve comparison. Prices, not attainable discrepancies. External hypotheses as in r26_chorus_width.md.',H=H,S=S,rows=entries,
 rationals={k:rat(x) for k,x in dict(buchstab_lo=L,buchstab_hi=U,rho42_hi=Q(hi[126000],S),rho42_lo=Q(lo[126000],S),positive=P,negative=N,cap4_allowance=lim,rounded126=coarse,deficit014=threshold-coarse,slack5919=gate(Q(5919,1000)),slack5920=gate(Q(592,100))).items()})
dest=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:dest.write_text(json.dumps(data,indent=1)+'\n')
assert data==json.loads(dest.read_text())
