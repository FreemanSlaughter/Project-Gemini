"""Separate count budget from full padding. --red requests 18 signs."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import json,sys
if not __debug__:raise RuntimeError
def rat(x):return dict(num=x.numerator,den=x.denominator)
res=[int(i==0)-Q(91*comb(1,i)-26*comb(6,i)+5*comb(13,i),70) for i in range(5)]
assert res==[0,0,0,-13,Q(-91,2)]
def row(n):
    charges=[104*Q(comb(k,3),comb(n,3))-728*Q(comb(k,4),comb(n,4)) for k in range(n+1)]
    assert max(charges)==charges[4]
    return dict(n=n,charges=list(map(rat,charges)),bound=rat(1+Q(61,35)+max(charges)))
a,b=row(19),row(18)
assert a['bound']==rat(Q(33738,11305)) and b['bound']==rat(Q(16144,5355))
assert Q(33738,11305)<3<Q(16144,5355)
if '--red' in sys.argv: assert Q(16144,5355)<3,'18-sign estimate misses'
data=dict(scope='cb27_fifteen with 19 tiny signs and padding 1,6,13',residual=list(map(rat,res)),rows=[a,b])
p=Path(__file__).with_suffix('.json')
if p.exists():assert json.loads(p.read_text())==data
else:p.write_text(json.dumps(data,indent=2)+'\n')
print(a['bound'],b['bound'])
