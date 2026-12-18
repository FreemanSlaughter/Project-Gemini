"""Exact fixed-width filter recipe, reduced in the real cyclotomic basis for N=256."""
from fractions import Fraction as Q
from pathlib import Path
import sys,json
assert __debug__
def rat(x):
    return dict(num=x.numerator,den=x.denominator)
def cosine(v,j,x):
    j=j%128
    if j>64:j=128-j
    if j==32:return
    if j>32:j,x=64-j,-x
    v[j]+=x
N=256
w={f:(1-Q(f,N)**2)**16 for f in range(1,N,2)}
W=sum(w.values())
raw={}
for f in w:
    v=[Q(0)]*32
    for j,k in [(0,-1),(17,4),(18,-2)]:
        cosine(v,j*f,Q(k,f*f))
    raw[f]=v
a=[sum(w[f]*raw[f][j] for f in w)/W for j in range(32)]
# Verify center cancellation for all basis vectors
for j in range(32):
    assert sum(w[f]*(raw[f][j]-a[j]) for f in w)==0
lo,hi=Q(14142,10000),Q(14143,10000)
assert lo**2<2<hi**2
assert Q(3,2)-hi>Q(1,12)
assert Q(3,2)-hi*Q(21,20)>Q(7,480)
assert 8*Q(17,16)**2>9
out=dict(scope='Algebra and rate only, no numerical bound on the implicit constant.',
  N=N,formula='c_f=16/pi^2 * w_f * (sum_j (raw_f[j]-center[j])*cos(pi*j/64))',
  raw={str(f):{str(j):rat(z) for j,z in enumerate(v) if z} for f,v in raw.items()},
  weights={str(f):rat(u) for f,u in w.items()},center=list(map(rat,a)),
  sqrt2=[rat(lo),rat(hi)],power_upper=rat(6+4*hi))
dest=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:dest.write_text(json.dumps(out,indent=2)+'\n')
assert json.loads(dest.read_text())==out
print('center checked in all 32 components, frequencies',len(w),'power below',6+4*hi)
b=Q(17,16) if '--red' in sys.argv else Q(21,20)
assert 8*b*b<9,'per-part envelope outside positive exponent range'
