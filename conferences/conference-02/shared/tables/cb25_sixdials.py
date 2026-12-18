"""CB25 019 extension. Exact scalar gates for r=6. --red raises the bracket scale."""
from fractions import Fraction as F
import sys,json
from pathlib import Path
assert __debug__
def rat(x):return dict(num=x.numerator,den=x.denominator)
p=Path(__file__).with_suffix('.json')
data=json.loads(p.with_name('cb25_dials.json').read_text())
lo,hi=[F(z['num'],z['den']) for z in data['drift']]
H=sum(F(1,j) for j in range(1,7))
d=F(435 if '--red' in sys.argv else 4344,100 if '--red' in sys.argv else 1000)
b=F(1,2)
A=(d*(1+H)-9*b)/3
peak=b+(A-b)**2/(4*(A+1))
lower=2*F(29,6)+5
assert lo*(1+H)>lower and hi<d and 1<A and A+1>d and 4*d/27<1
assert peak<1,('quadratic peak',peak)
# No mixed term is available on each of these four faces at degree 17
assert all(i+j>17 and 2*j>17 for i,j in [(7,11),(7,12),(8,13),(8,14)])
assert (1+F(2,5)**2)/(F(2,5)*F(3,5))==F(29,6)
out=dict(framework='Fixed s5_lacuna_drift perturbation. Scale and slope tests for weighted degrees 17 vs 18.',d=rat(d),A=rat(A),b=rat(b),peak=rat(peak),required_lower=rat(lo*(1+H)),degree17_max_bound=rat(lower))
if '--generate' in sys.argv:p.write_text(json.dumps(out,indent=2)+'\n')
assert json.loads(p.read_text())==out
print(out)
