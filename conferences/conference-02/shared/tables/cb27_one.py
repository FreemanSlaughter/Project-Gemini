"""One fixed triple hits every three negatives. --red substitutes a pair."""
import json,sys
from fractions import Fraction as Q
from math import comb
from pathlib import Path
if not __debug__:raise RuntimeError('assertions required')
def rat(x):
    q=Q(x)
    return dict(num=q.numerator,den=q.denominator)
def first(j):
    return 1+2*j+4*comb(j,2)-8*comb(j,3)
def table(h):
    B=(1<<h)-1
    return [first(s.bit_count())-2*int(bool(s&B)) for s in range(32)]
for ell in range(4):
    for b in (0,1):assert (4*ell-2)*b<=4*ell-2*int(ell>0)
assert max(table(3))==9
# Pair-only control: first five have a uniform negative triple.
# In each two-position extension, b=1 iff the sampled triple meets this pair.
masks=[s for s in range(32) if s.bit_count()==3]
for B in range(32):
    if B.bit_count()!=2:continue
    assert sum(bool(s&B) for s in masks)==9
    for i in range(5):
        if B>>i&1:assert sum(bool(s&B) and (s>>i&1) for s in masks)==6
pair=first(3)-2*Q(9,10)
assert pair==Q(46,5)>9
print(max(table(3)),pair)
if '--red' in sys.argv:assert pair<=9, 'even all pairs fail'
data=dict(scope='conditional cell 10 with first-five law and one triple extension',scores=table(3),ceiling=rat(9),pair_control=rat(pair))
p=Path(__file__).with_suffix('.json')
if p.exists():assert data==json.loads(p.read_text())
else:p.write_text(json.dumps(data,indent=2)+'\n')
