"""A signed discrepancy forced by the eight-mode PB-half estimate."""
import sys,json
from fractions import Fraction as F
from pathlib import Path
assert __debug__
path=Path(__file__).resolve()
base=path.parent
if not (base/'r30_giant_pb_half_zero_float_cert.json').exists():
    base=path.parents[3]/'shared'/'tables'
def read(name):return json.loads((base/(name+'.json')).read_text())
def q(d):return F(d['num'],d['den'])
def rat(x):return dict(num=x.numerator,den=x.denominator)
w=read('r30_giant_pb_half_zero_float_cert')['rows']['8']
assert w['frequencies']==list(range(1,16,2))
c=w['coefficients']
assert c==[62,-56,-4,2,-2,-3,2,-1] and sum(c)==0
a=w['assembly']
E,G,L,B,H,FAR,C=[q(a[k]) for k in ('E_lo','G_hi','L_hi','B_band_hi','mid_hi','far_hi','C_odd_hi')]
assert C==L+(B+H+FAR)/2==F(12242227,320000)
assert E==F(8996837949,10**8) and G==F(8626702731,10**8)
assert B==sum(q(r['B_used_hi']) for r in w['per_k'].values())
M=F(47,20)
assert max(q(hi) for lo,hi in read('r30_two')['weights'])<M
mass=sum(map(abs,c[3:]))
assert mass==10
gap=E-M*C
assert gap==F(51619967,800000000)
assert gap/G>F(74796,10**8)
cut=F(6453 if '--red' in sys.argv else 6450,10**6)
assert gap>mass*cut,'deficit per added difference falls short'
doc=dict(vector=c,cap=rat(M),gap=rat(gap),added_L1=mass,deficit=rat(gap/mass),
         prime=rat(gap/G),uniform_error=rat(gap/sum(map(abs,c[1:]))),
         slack=rat(gap-mass*cut),cut=rat(cut))
f=path.with_suffix('.json')
if '--write' in sys.argv:f.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(f.read_text())==doc
print('PASS',doc)
