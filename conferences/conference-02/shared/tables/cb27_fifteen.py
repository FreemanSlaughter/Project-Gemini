"""Three positive tests for the quartic with low signs. --red replaces 15 by 14 in the moment bound."""
import json,sys
from fractions import Fraction as Q
from math import comb
from pathlib import Path
if not __debug__:raise RuntimeError("assertions required")
def rat(q):return dict(num=q.numerator,den=q.denominator)
def load():
    p=Path(__file__).with_name('cb27_four.json')
    return json.loads(p.read_text())['witness']
w=load()
a=w['polynomials'][0]
def F(t):return Q(sum(v*t**i for i,v in enumerate(a)),w['den'])
prob=[sum(comb(k,t)*F(t) for t in range(k+1))/2**k for k in range(5)]
assert min(prob[:-1])>0 and prob[4]==-Q(36293,500000)
diff=[int(i==0)-Q(60*comb(1,i)-15*comb(8,i)+4*comb(15,i),49) for i in range(5)]
assert diff==[0,0,0,-20,-90]
def charge(k,n):
    return Q(160*comb(k,3),comb(n,3))-Q(1440*comb(k,4),comb(n,4))
cost=[charge(k,15) for k in range(16)]
assert all(91*c==8*(13-3*k)*comb(k,3) for k,c in enumerate(cost))
assert max(cost)==Q(32,91)
cap=1+Q(79,49)+max(cost)
assert cap==Q(1888,637)<3
other=1+Q(79,49)+charge(3,14)
print(prob,cost,cap,other)
assert other>3
if '--red' in sys.argv:assert other<3,'14-sign moment gate is too weak'
data=dict(scope='pure quartic, 15 tiny signs plus local singleton mixed fourth differences',
    all_positive=list(map(rat,prob)),residual=list(map(rat,diff)),charge=list(map(rat,cost)),
    cap=rat(cap),red=rat(other))
p=Path(__file__).with_suffix('.json')
if p.exists():assert json.loads(p.read_text())==data
else:p.write_text(json.dumps(data,indent=2)+'\n')
