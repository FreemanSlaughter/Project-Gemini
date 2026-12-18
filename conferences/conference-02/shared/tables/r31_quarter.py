"""Sharp balanced triple clipping on the quadratic profile. See r31_quarter.md."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
assert __debug__
file=Path(__file__).resolve()
base=file.parent
if not (base/'r31_schur_mellin_zero_float_cert.json').exists():base=file.parents[3]/'shared'/'tables'
ref=json.loads((base/'r31_schur_mellin_zero_float_cert.json').read_text())['exact_summands']
def read(k):
    z=ref[k]
    return F(z['num'],z['den'])
def rat(v):return dict(num=v.numerator,den=v.denominator)
def atan(m):
    s=sum(F((-1)**i,(2*i+1)*m**(2*i+1)) for i in range(16))
    return s,s+F(1,33*m**33)
a,b=atan(5)
c,d=atan(239)
l,h=16*a-4*d,16*b-4*c
low,high=(5-h*h/2)/3,(5-l*l/2)/3
B=sum(read(k) for k in ('C_7_13_lo_ub','C_15_47_lo_ub','rem_lo_49plus_ub','hi_tail_gt2400_ub'))
assert B==read('C_7plus_ub')==F(947,40000)
tail=4*B
assert tail==read('W3_F2_C7plus_ub')
charge=tail+high
old=F(1,2)-4*tail
new=F(2,3)-4*charge
ratio=F(2,3)/charge
assert 0<low<=high<F(1,24)
assert old==read('a1_M4_ref_lb') and new-old==F(1,6)-4*high
scalars=dict(pi_lo=l,pi_hi=h,C3_lo=low,C3_hi=high,tail=tail,charge=charge,old=old,new=new,gain=new-old,ratio=ratio)
print('floors in 1e-9', {k:v*10**9//1 for k,v in scalars.items()})
assert high<F(217326,10**7)
assert new>F(200936,10**6) and ratio>F(572577,10**5)
doc={k:rat(v) for k,v in scalars.items()}
f=file.with_suffix('.json')
if '--write' in sys.argv:f.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(f.read_text())==doc
if '--red' in sys.argv:assert F(2,3)-4*(tail+low)>F(201,1000),'even the upper endpoint misses 0.201'
print('PASS')
