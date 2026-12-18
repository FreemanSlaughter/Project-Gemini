"""Exact checks for a continuous mixture of balanced triangles."""
from fractions import Fraction as Q
import hashlib,json,sys
from pathlib import Path
assert __debug__
src=Path(__file__).resolve()
ref=src.with_name('cb31_echo_rates.json')
if not ref.exists():ref=src.parents[4]/'shared/tables/cb31_echo_rates.json'
data=ref.read_bytes()
sha=hashlib.sha256(data).hexdigest()
assert sha=='a79838e727bcbc49b2e1e20d80fed64e43f76c962e843b1ff9c2d0d0f3773de0'
row=json.loads(data)['rows'][0]
def read(k):
    d=row[k]
    return Q(d['num'],d['den'])
b=Q(7,6)
e=read('exp_a')
assert e==b**3 and read('weight')==7
def odd(x):return (x-1/x)**2/(3+(x-1/x)**2)
gap=Q(63,4)*(odd(b*b)-odd(b))-Q(4,3)
a=read('log_lo')
sc=(e*e-1/(e*e))/4
ink=14*a**5/(3*sc)
extra=2*a*a/(3*(3+a*a))
h,k=Q(105,100000),Q(23,100)
assert gap>h and ink+extra>k
if '--red-curvature' in sys.argv:assert ink>=k,('cosh alone, millionths',ink*10**6//1)
l=Q(4,5) if '--red' not in sys.argv else Q(41,50)
m=(1-l)/3
guard=Q(2,3)*m/(1+m)
assert guard>=h+k/6,('edge fails',guard,h+k/6)
savings=(h*(1-l**3)/3+k*(1-l**5)/120)/(1-l)
floor=read('floor')+savings
assert floor>Q(107333,10**6)
out={'source_sha256':sha,'values':{key:dict(num=z.numerator,den=z.denominator) for key,z in
         dict(gap=gap,ink=ink,extra=extra,guard=guard,savings=savings,floor=floor).items()}}
path=src.with_suffix('.json')
if '--write' in sys.argv:path.write_text(json.dumps(out,indent=1)+'\n')
assert json.loads(path.read_text())==out
print('PASS floor billionths',floor*10**9//1)
