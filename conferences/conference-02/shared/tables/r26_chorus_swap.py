"""Two common completions of the same four labelled parts. Exact finite example."""
from itertools import combinations
from fractions import Fraction as Q
import json,sys
from pathlib import Path
assert __debug__
def rat(x):return dict(num=x.numerator,den=x.denominator)
common=(23,25,44,46)
def row(a):
    x=common+(a,117-a)
    assert sum(x)==255 and min(x)>17 and max(x)<119
    totals=[[sum(s) for s in combinations(x,k)] for k in range(7)]
    assert all(v<119 or v>136 for t in totals for v in t)
    sums=[sum((-1)**k*(2*v-255) for v in t if v<119) for k,t in enumerate(totals)]
    return dict(shares255=list(x),max_low=max(v for t in totals for v in t if v<119),
        min_high=min(v for t in totals for v in t if v>136),four_low=sorted(v for v in totals[4] if v<119),
        signed_by_length255=sums,K=rat(Q(sum(sums),255)))
A,B=row(47),row(24)
assert max(sum(x) for x in combinations(common,3))==115 and sum(common)==138
assert A['four_low']==[] and B['four_low']
assert A['K']==rat(Q(-142,255)) and B['K']==rat(Q(12,255))
doc=dict(scope='C126, N=15 linear mark. Two off-band shapes, no conclusion on simultaneous densities.',rows=[A,B])
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(doc,indent=1)+'\n')
assert doc==json.loads(p.read_text())
if '--red' in sys.argv:assert A['K']['num']*B['K']['num']>=0,'common four coordinates do not force a common sign'
