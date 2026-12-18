"""Optional fixed strip after r29_three_lengths.py. See the proof of Corollary four-rough through length four."""
from pathlib import Path
from fractions import Fraction as F
import sys,json
assert __debug__
base=Path(__file__).resolve()
x=json.loads(base.with_name('r29_three_lengths.json').read_text())
def q(key):return F(x[key]['num'],x[key]['den'])
def rat(a):return dict(num=a.numerator,den=a.denominator)
d=F(1,9000 if '--red' in sys.argv else 10000)
assert d<F(1,180)
plus=d*(F(24,10)+F(17,10))
minus=d*(14+21)
ref=q('hi')+minus
margin=q('margin')-4*plus
assert ref<q('T'),'1/9000 loses the reference comparison'
assert ref<F(1214754,10**6) and margin==F(108006,10**8)
doc={k:rat(globals()[k]) for k in ('d','plus','minus','ref','margin')}
path=base.with_suffix('.json')
if '--write' in sys.argv:path.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(path.read_text())==doc
print('PASS',margin)
