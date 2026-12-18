"""Edge-loss arithmetic, conditional on the layers comparison."""
import sys,json,hashlib
from pathlib import Path
from fractions import Fraction as F
assert __debug__
p=Path(__file__).resolve()
base=p.parent if p.with_name('cb31_echo_rates.json').exists() else p.parents[3]/'shared/tables'
raw=(base/'cb31_echo_rates.json').read_bytes()
sha=hashlib.sha256(raw).hexdigest()
assert sha=='a79838e727bcbc49b2e1e20d80fed64e43f76c962e843b1ff9c2d0d0f3773de0'
q=json.loads(raw)['rows'][0]['floor']
a=F(q['num'],q['den'])
h,k=F(105,100000),F(23,100)
m=(1+3*F(1,3))/24
n=(1+6*F(1,3)+9*F(1,5))/576
loss=F(9,2)*(h*h+2*h*k*m+k*k*n)
gain=h+k/24-loss
assert gain==F(20312393,2400000000)
floor=a+gain
assert floor>F(1085,10000)
out=dict(source_sha256=sha,rationals={key:dict(num=z.numerator,den=z.denominator) for key,z in dict(h=h,k=k,m=m,n=n,loss=loss,gain=gain,floor=floor).items()})
f=p.with_suffix('.json')
if '--write' in sys.argv:f.write_text(json.dumps(out,indent=2)+'\n')
assert json.loads(f.read_text())==out
if '--red' in sys.argv:assert floor>F(1085001,10**7),'endpoint misses 0.1085001'
print('PASS',floor*10**10//1)
