"""Integer checks for the matched-interval experiment. Run --red to move 41 one step earlier."""
from math import isqrt,prod
import sys,json
from pathlib import Path
assert __debug__
ps=[p for p in range(2,128) if all(p%q for q in range(2,isqrt(p)+1))]
def cut(X,t):
    return [p for p in ps if p**t<=X**100]
ts=[931,933,934]
rows=[]
for e in range(1,51):
    X=2**e
    qs=[cut(X,t) for t in ts]
    four=ps[len(qs[2]):len(qs[2])+4]
    rows.append([e,[len(q) for q in qs],four,prod(four)**2<=X])
assert next(e for e,c,_,_ in rows if len(set(c))>1)==(49 if '--red' in sys.argv else 50)
assert [q[-1] for q in (cut(2**50,t) for t in ts)]==[41,41,37]
assert [r[0] for r in rows if r[-1]][:3]==[31,32,34]
walk=[[X,[[p for p in cut(X,t) if p>3] for t in ts]] for X in (3200000,3300000,3350000,3400000)]
assert walk==[[X,[[5]]*j+[[]]*(3-j)] for j,(X,_) in enumerate(walk)]
doc=dict(t=[dict(num=t,den=100) for t in ts],rows=rows,walk=walk)
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(p.read_text())==doc
print(walk)
