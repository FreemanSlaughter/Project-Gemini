"""Local objective in 048 with one joint distribution of six signs."""
from pathlib import Path
from r24_middle import shapes,Q
import json,sys
assert __debug__
p=Path(__file__).with_suffix('.json')
local=json.loads(p.with_name('r27_entropy.json').read_text())['result']['ceilings']
def rat(x):return dict(num=x.numerator,den=x.denominator)
out=[]
for i,(V,F,_) in enumerate(shapes(6,15)):
 if str(i) not in local:continue
 A=list(map(sum,zip(*V)))
 L=[s for s in range(64) if 15*sum(a for j,a in enumerate(A) if s>>j&1)<7*sum(A)]
 assert len(L)==32
 scores=[sum((-2)**s.bit_count() for s in L if s&j==s) for j in range(64)]
 c=local[str(i)]
 gap=Q(c['num'],c['den'])-max(scores)
 assert gap>=0
 out.append(dict(cell=i,local=c,joint=rat(max(scores)),negative_mask=scores.index(max(scores)),saving=rat(gap)))
assert len(out)==10
print([(r['cell'],r['joint']['num'],r['saving']['num'])for r in out])
if '--red' in sys.argv:assert all(r['saving']['num']>0 for r in out),'some local optima are already joint'
doc=dict(scope='one joint sign distribution per conditional six-cell, stronger than 048',rows=out)
if '--make' in sys.argv:p.write_text(json.dumps(doc,indent=1)+'\n')
assert doc==json.loads(p.read_text())
