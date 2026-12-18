"""Scalar proof for R26 I2's fixed-set erasure lemma. No LP.
--red asks the same endpoint gates to erase three quarters instead.
"""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import sys,json
assert __debug__
def rat(x):
    x=Q(x)
    return {'num':x.numerator,'den':x.denominator}
def exp_lo(x):
    return sum(x**i/factorial(i) for i in range(16))
def log_lo(x):
    z=(x-1)/(x+1)
    assert 0<z<1
    return 2*(z+z**3/3+z**5/5)
lo,hi=Q(56,100),Q(568,1000)
tmin,tmax=Q(19,6),Q(21,5)
assert Q(125,30)-1==tmin and Q(126,30)==tmax
P=Q(24,100)
N=Q(26,100)
edges=[]
for s in [tmin,tmax]:
    u=(1-lo)*s-1-log_lo(s-2)
    l=hi*s-2*log_lo(s-1)
    assert u<P and l<N
    edges.append(dict(s=rat(s),positive=rat(u),negative=rat(l)))
bmin,bmax=tmin/2,tmax/2
# Bounds 57<A<58. At v and y <= A+1, T-y>=r/15-1.
assert 57<7*Q(125,15)-1 and 7*Q(126,15)-1<58
assert Q(125,15)-1>2*bmax and Q(125,2)+tmin>=9*bmax
assert bmax/57<Q(38,1000)
assert (hi+Q(38,1000))/2==Q(303,1000)
ratio=hi/lo
small=ratio*3*Q(303,1000)/bmin
# For a short challenger wholly in the residual: 1/y and log(y/b-1)/y.
assert 59/bmin-1<37<exp_lo(Q(37,10))
direct=Q(47,10)/57
assert 1+1/bmin==Q(31,19)<exp_lo(Q(49,100))
assert 3*11<Q(23,4)**2 and 3*59<14**2
near=ratio*(direct+Q(49,100)+Q(23,4)/46)
far=ratio*(direct+Q(1,10)+Q(14,28))
erase=Q(5,7)
assert max(small,near,far)<erase
reserve=2*lo*(1-erase)
assert reserve==Q(8,25) and P/reserve==Q(3,4) and N/reserve==Q(13,16)
assert (1+P/reserve)*hi==Q(994,1000)<1
assert 1-N/reserve>0
red=(1+P/(2*lo*(1-Q(3,4))))*hi
assert red>1
doc=dict(framework='Second-prime relaxation. Common unit density on every mixed-sign strip configuration containing a one- or two-factor strip divisor. No global witness.',endpoints=edges,positive=rat(P),negative=rat(N),collision_bounds=dict(short=rat(small),near=rat(near),far=rat(far)),erased_share=rat(erase),reserve=rat(reserve),tail_upper=rat((1+P/reserve)*hi),red_tail_upper=rat(red))
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(doc,indent=1)+'\n')
assert doc==json.loads(p.read_text())
print(doc)
if '--red' in sys.argv:assert red<1,'three quarters exceeds this tail gate'
