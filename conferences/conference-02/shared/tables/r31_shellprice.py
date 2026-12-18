"""Exact maximization of the isolated quadratic triple at cap four, T>=1."""
from fractions import Fraction as F
from pathlib import Path
import json,sys,hashlib
assert __debug__
file=Path(__file__).resolve()
base=file.parent
if not (base/'r31_quarter.json').exists():base=file.parents[3]/'shared'/'tables'
data=(base/'r31_quarter.json').read_bytes()
assert hashlib.sha256(data).hexdigest()=='eef7d866408756db24569e1d9a4e39746ccdbefd6f0108465ef75f7c223ad0a9'
def q(x):return F(x['num'],x['den'])
def rat(v):return dict(num=v.numerator,den=v.denominator)
r=json.loads(data)
B=q(r['tail'])
gap=[F(2,3)-4*(B+q(r[k])) for k in ('C3_hi','C3_lo')]
assert gap[0]==q(r['new'])
def price(x):
    assert F(1,2)<=x<=1
    z=(2*x-1)/(2*x+1)
    l=2*sum(z**j/j for j in range(1,18,2))
    h=l+2*z**19/(19*(1-z*z))
    return (gap[0]-16*(h-x+F(1,2)),gap[1]-16*(l-x+F(1,2)))
def mass(x):return 4*(1-3*(1-x)**2)
D=10**10
i,j=D//2,D
while i+1<j:
    mid=(i+j)//2
    if price(F(mid,D))[0]>0:i=mid
    else:j=mid
a,b=F(i,D),F(j,D)
assert price(a)[0]>0>price(b)[1]
x=F(41,80)
t=2/(3*x)
floor=price(x)[0]-t*(F(23,20)-mass(x))
out=dict(left=a,right=b,mass_lo=mass(a),mass_hi=mass(b),gap_lo=price(a)[0],gap_hi=price(b)[1],
         cut=x,slope=t,cut_mass=mass(x),at_cut=price(x)[0],floor=floor)
print('floor in 1e-10',{k:v*D//1 for k,v in out.items()})
assert F(1152627309,10**9)<mass(a)<mass(b)<F(1152627311,10**9)
assert floor>F(34154,10**7) and mass(x)==F(1837,1600) and t==F(160,123)
doc={k:rat(v) for k,v in out.items()}
f=file.with_suffix('.json')
if '--write' in sys.argv:f.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(f.read_text())==doc
if '--red' in sys.argv:assert mass(b)>F(115263,100000),'even upper endpoint misses 1.15263'
print('PASS')
