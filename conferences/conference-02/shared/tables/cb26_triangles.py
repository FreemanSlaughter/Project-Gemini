"""Residual pair exclusions on CB26 034 inputs. --red forgets the triangles."""
import json,sys
from pathlib import Path
from fractions import Fraction as Q
from math import isqrt
assert __debug__
root=Path(__file__).parent
if not (root/'cb26_visible.json').exists():root=Path('../../shared/tables')
v=json.loads((root/'cb26_visible.json').read_text())
def read(k):return Q(v[k]['num'],v[k]['den'])
def up(x):return Q(1+isqrt(x.numerator*10**24//x.denominator),10**12)
D,E,a,b=map(read,['D','E','a','b'])
h=Q(9,50);l=Q(2,9)
x=up(D*a*(a*a-h)/6)+up(E*b*(a*a-h-l)/2)
red=up(D*a**3/6)+up(E*b*a*a/2)
assert red==read('cost')
assert (red if '--red' in sys.argv else x)<Q(312,10000)<red,'forgetting both triangles misses .0312'
print(json.dumps({k:dict(num=q.numerator,den=q.denominator) for k,q in dict(high=h,low=l,cost=x,red=red).items()},indent=2))
