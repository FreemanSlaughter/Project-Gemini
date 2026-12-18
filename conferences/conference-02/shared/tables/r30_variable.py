"""Exact example attaining the weight in Conf2Round30/VariableRepair.lean."""
from fractions import Fraction as F
import json,sys
from pathlib import Path
assert __debug__
def exact(q):return dict(num=q.numerator,den=q.denominator)
s=F(1,4)
d=F(1,399996)
r=[s,8-s,F(0)]
a=[-d,8+d,F(0)]
t=d/(s+d)
assert t==F(1,100000)
if '--red' in sys.argv:t-=F(1,10**12)
x=[(1-t)*u+t*v for u,v in zip(a,r)]
assert sum(x)==sum(a)==sum(r)==8
assert all(0<=z<=8 for z in x),'both extreme coordinates escape the box'
assert x==[0,8,0]
doc={k:list(map(exact,v)) for k,v in [('input',a),('reference',r),('output',x)]}
doc.update(weight=exact(t),slack_on_first_two=exact(s),overshoot=exact(d))
p=Path(__file__).with_suffix('.json')
if '--write' in sys.argv:p.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(p.read_text())==doc
print('PASS',t,x)
