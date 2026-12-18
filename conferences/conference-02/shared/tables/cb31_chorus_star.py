"""Four-share star applied to the cap-four quadratic shell price."""
from fractions import Fraction as F
import sys, json, hashlib
from pathlib import Path
assert __debug__
src = Path(__file__).resolve()
base = src.parent
if not (base/'r31_quarter.json').exists():
    base = src.parents[3]/'shared'/'tables'
raw = (base/'r31_quarter.json').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='eef7d866408756db24569e1d9a4e39746ccdbefd6f0108465ef75f7c223ad0a9'
q = json.loads(raw)
def get(k): return F(q[k]['num'],q[k]['den'])
s,h,d = F(17,100), F(1,50), F(11,500)
x = F(1,2)+d
slope = 2/(3*x)
assert s < F(1,4)-d
assert (1-s)/3-h > s
u = 1-s-(1-s)/3-h
assert u==F(8,15)>x
z = d/(1+d)
ll = 2*sum(z**j/j for j in range(1,14,2))
lh = ll + 2*z**15/(15*(1-z*z))
bl,bh = [8*(l-d/x) for l in (ll,lh)]
c = 16*h*(slope-2/(3*u))
assert c > bh > bl > 0
t0 = 1+9*d-6*d*d
target = F(115405,100000)
def floor(log,constant):
    return constant-10*log+8*d+slope*(t0-target)+8*s*(log-d/x)
lo = floor(lh,get('new'))
hi = floor(ll,F(2,3)-4*(get('tail')+get('C3_lo')))
assert get('new')==F(2,3)-4*(get('tail')+get('C3_hi'))
assert F(57,10**7)<lo<hi<F(59,10**7)
data = dict(s=s,h=h,d=d,x=x,slope=slope,minimum_giant=u,log_lo=ll,log_hi=lh,
            near_lo=bl,near_hi=bh,far=c,mass=t0,target=target,prime_lo=lo,prime_hi=hi)
out = {'tier':'Elementary integration and rational bounds', 'framework':'Cap four, quadratic identity and tail, four-share star relation, U <= 2', 
       'rationals':{k:{'num':v.numerator,'den':v.denominator} for k,v in data.items()}}
path=src.with_suffix('.json')
if '--write' in sys.argv: path.write_text(json.dumps(out,indent=2)+'\n')
assert json.loads(path.read_text())==out
print({k:v*10**10//1 for k,v in data.items()})
if '--red' in sys.argv: assert hi >= F(6,10**6), 'even upper endpoint misses 0.000006'
if '--red-far' in sys.argv:
    h2=h/5
    assert 16*h2*(slope-2/(3*(u+h-h2))) >= bl, 'one-fifth width loses the comparison even with its new minimum giant'
print('PASS')
