"""Rational margins for the two exponential majorant, using 2 < e < 3."""
import json,sys
from fractions import Fraction as Q
from pathlib import Path
def rat(x):return dict(num=x.numerator,den=x.denominator)
low=1-Q(1,16)+Q(2,3)*(1-Q(1,8))
high=Q(3,8)
assert low>1 and high<1
rows=[]
for m in (4,8,12,16,20,24,28):
    n=2**m
    s=sum(Q(1,4**j) for j in range(m+1))
    assert s<Q(4,3)
    rows.append(dict(N=n,terms=(m//2+1)*(m+1),u_sum=rat(s)))
out=dict(low=rat(low),high=rat(high),rows=rows,scope='Scalar gates only')
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(out,indent=2)+'\n')
assert json.loads(p.read_text())==out
print(low,high)
assert (Q(3,2) if '--red' in sys.argv else high)<1,'weakened high-band gate'
