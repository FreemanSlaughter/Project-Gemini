"""Sharp nonnegative pair and balanced triple example for [1/4,3/10]."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from pathlib import Path
import json,sys
assert __debug__
def rat(x):return dict(num=x.numerator,den=x.denominator)
# t=20x-5, j=floor(2t); v_j is the pair deviation
v=dict(zip(range(-10,10),[F(i,13) for i in [-13]*8+[-4,-1,-1,2,6,9,13,16,20,23,26,26]]))
e=F(2,13)
assert min(v.values())>=-1
assert max(abs(v[j]) for j in (0,1))==e
rows=[]
for ijk in combinations_with_replacement(v,3):
    if sum(ijk) not in (8,9):continue
    a=3-sum(v[j] for j in ijk)
    hit=any(j in (0,1) for j in ijk)
    assert a>=0
    if hit:assert abs(a-1)<=e
    rows.append(dict(indices=list(ijk),hit=hit,density=rat(a)))
assert 5*e+8*e==2
threshold=F(1,7) if '--red' in sys.argv else e
assert 5*threshold+8*threshold>=2,'positivity and the telescoped bound exclude 1/7'
doc=dict(error=rat(e),deviations={str(i):rat(t) for i,t in v.items()},rows=rows)
f=Path(__file__).with_suffix('.json')
if '--write' in sys.argv:f.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(f.read_text())==doc
print('PASS',len(rows),'balanced cells,',sum(r['hit'] for r in rows),'hit the band')
