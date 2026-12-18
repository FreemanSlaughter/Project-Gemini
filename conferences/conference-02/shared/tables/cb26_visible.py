"""CB26 030 pair bound. --red doubles the maximum log width."""
import sys,json
from pathlib import Path
from math import isqrt
assert __debug__
root=Path(__file__).resolve().parent
if not (root/'r24_middle.py').exists():root=Path('../../shared/tables').resolve()
sys.path.insert(0,str(root))
from r24_middle import shapes,Q,factorial
p=Path(__file__).with_suffix('.json')
def rat(x):return dict(num=x.numerator,den=x.denominator)
def upper(x):return Q(isqrt(x.numerator*10**24//x.denominator)+1,10**12)
def exp(x):return sum(x**i/factorial(i) for i in range(15))
data=json.loads((root/'cb26_pairs.json').read_text())['bins']
def read(k):return Q(data[k]['num'],data[k]['den'])
D,E=read('original'),read('fused')
M={str(i):max(Q(15*v[-1],sum(v)) for v in V) for i,(V,_,_) in enumerate(shapes(6,15)) if i in (1,4,5,10,11)}
assert max(M.values())==5
a=Q(161,100);b=Q(1833,1000)
assert exp(a)>5 and exp(b)>Q(25,4) and a<b
def price(t):return upper(D*a**3/6)+upper(E*t*a**2/2)
x,y=price(b),price(2*a)
print(float(x),float(y))
doc=dict(maxima={i:rat(v) for i,v in M.items()},D=rat(D),E=rat(E),a=rat(a),b=rat(b),cost=rat(x),red=rat(y))
if '--generate' in sys.argv:p.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(p.read_text())==doc
assert x<Q(33,1000)<y
if '--red' in sys.argv:assert y<Q(33,1000),'independent slot widths lose the bound'
