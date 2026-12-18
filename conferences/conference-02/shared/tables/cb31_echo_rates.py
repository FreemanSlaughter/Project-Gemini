"""Rational endpoint checks for a combined even and odd simplex projection."""
from fractions import Fraction as Q
from pathlib import Path
import json,hashlib,sys
assert __debug__
src=Path(__file__).resolve()
base=src.parent
if not (base/'r31_quarter.json').exists():base=src.parents[4]/'shared/tables'
raw=(base/'r31_quarter.json').read_bytes()
digest=hashlib.sha256(raw).hexdigest()
assert digest=='eef7d866408756db24569e1d9a4e39746ccdbefd6f0108465ef75f7c223ad0a9'
ref=json.loads(raw)
def read(k):
    a=ref[k]
    return Q(a['num'],a['den'])
def q(x):
    return dict(num=x.numerator,den=x.denominator)
def logbound(u):
    r=(u-1)/(u+1)
    assert 0<r<1
    lo=sum(2*r**k/k for k in range(1,24,2))
    return lo,lo+2*r**25/(25*(1-r*r))
def threshold(b):
    z=(b*b+b**-2)/2
    assert 1<z<Q(3,2)
    return 8*(4*z*z-1)/(81*(z-1))
charge=read('charge')
assert charge==read('tail')+read('C3_hi')<Q(1164326,10**7)
cases=[(Q(7,6)**3,Q(7,6),Q(7,6),Q(7),Q(100036,10**6)),
       (Q(4,3),Q(11006424,10**7),Q(11006425,10**7),Q(843,50),Q(162405,10**6)),
       (Q(21,20)**3,Q(21,20),Q(21,20),Q(63),Q(190525,10**6))]
rows=[]
for i,(u,l,h,w,target) in enumerate(cases):
    assert 1<l<=h and l**3<=u<=h**3
    low,high=threshold(h),threshold(l)
    assert low<=high<=w
    def price(v):return (u+1)/(u-1)+v*(u*u-1)/(u*u+1)
    a,A=logbound(u)
    floor=4-4*charge-A*price(w)
    assert floor>target
    if i==0 and '--red' in sys.argv:
        assert Q(699,100)>=low,('balanced triple requires at least',low)
    if i==0 and '--red-price' in sys.argv:
        upper=4-4*(read('tail')+read('C3_lo'))-a*price(Q(701,100))
        assert upper>Q(1,10),('row at 7.01 misses 0.1, upper millionths',upper*10**6//1)
    rows.append({k:q(v) for k,v in dict(exp_a=u,cube_lo=l,cube_hi=h,weight=w,
        required_lo=low,required_hi=high,log_lo=a,log_hi=A,reference_factor=price(w),
        floor=floor,claim=target).items()})
    print('exp(a)',u,'weight',w,'floor millionths',floor*10**6//1)
data=dict(source_sha256=digest,charge=q(charge),rows=rows)
path=src.with_suffix('.json')
if '--write' in sys.argv:path.write_text(json.dumps(data,indent=2)+'\n')
assert json.loads(path.read_text())==data
print('PASS')
