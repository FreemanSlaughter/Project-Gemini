"""Conditional on CB31 024/029. Keep the shrinkage of the triangle in the edge loss."""
import hashlib, json, sys
from fractions import Fraction as F
from math import comb
from pathlib import Path
if not __debug__: raise RuntimeError("assertions required")
p = Path(__file__).resolve()
base = p.parent if (p.parent/'cb31_echo_rates.json').exists() else p.parents[3]/'shared/tables'
raw = (base/'cb31_echo_rates.json').read_bytes()
sha = hashlib.sha256(raw).hexdigest()
assert sha == 'a79838e727bcbc49b2e1e20d80fed64e43f76c962e843b1ff9c2d0d0f3773de0'
q = json.loads(raw)['rows'][0]['floor']
a = F(q['num'],q['den'])
h,k = F(21,20000),F(23,100)
assert h+k/6 < F(2,3)/16
t = F(1,15)
c = 6-3*t-9*t*t
assert c == F(144,25)
def moment(n):
    return sum(F(comb(n,i)*3**i,2*i+1) for i in range(n+1))/24**n
def edge(n):
    return F(9,2)*sum((-F(3,2)*c*k)**j*(h*h*moment(j)+2*h*k*moment(j+1)+k*k*moment(j+2)) for j in range(n+1))
loss = edge(6)
gain = h+k/24-loss
floor = a+gain
print('floor scaled by 10^10, truncated',floor*10**10//1)
target = F(10889345,10**8)
assert floor > target
vals = dict(h=h,k=k,c=c,loss=loss,gain=gain,floor=floor,target=target)
data = dict(source_sha256=sha,rationals={name:dict(num=z.numerator,den=z.denominator) for name,z in vals.items()})
out = p.with_suffix('.json')
if '--write' in sys.argv: out.write_text(json.dumps(data,indent=2)+'\n')
assert json.loads(out.read_text()) == data
if '--red' in sys.argv:
    assert a+h+k/24-edge(0)>target, 'Dropping shrinkage misses .10889345'
