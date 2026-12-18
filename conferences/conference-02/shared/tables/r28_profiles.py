"""Rational scalar gates for r28_profiles.md. Analytic argument in the note."""
from fractions import Fraction as Q
from pathlib import Path
import json,sys
if not __debug__:raise RuntimeError('assertions required')
def rat(x):return dict(num=x.numerator,den=x.denominator)
B=14000 if '--red' in sys.argv else 13000
alpha=Q(1,10**6)
high=Q(2) if '--red-sparse' in sys.argv else Q(9,4)
assert high**4>=Q(64,3), 'sparse high estimate fails'
charge=alpha*((3*(1+high)**2+6)*B+Q(7,3))
assert charge<Q(1,2), 'diagonal budget spent'
# Harmonic list. t=1/(2B), B+1 through 2B form a cluster.
# Tail from m+1 through 4m, m=2B^2. Two doubling blocks sum to >=1.
m=2*B**2
t=Q(1,2*B)
assert t<=Q(1,2*B) and Q(1,B+1)<2*t
assert Q(1,m+1)<t/B
tail=Q(m,2*m)+Q(2*m,4*m)
assert tail>=B*t
# At ratio B^2 and B heavy slots use B^3 light positions.
r=B**2
assert Q(1,r)<Q(1,B) and Q(B**3,r)>=B
# Scale-separated clusters of size j, weight 16^(-j^2).
# A dense bin at threshold 3 has j>=3. Later relative mass <=
# sum_{n>=1} (j+n)*16^(-2jn) <= (j+1)*z/(1-z)^2.
z=Q(1,16**6)
upper=4*z/(1-z)**2
assert 2*upper<3 and Q(5,4*16**2)<1
doc=dict(scope='profile threshold arithmetic, harmonic and separated examples',
   B=B,alpha=rat(alpha),sparse_high=rat(high),charge=rat(charge),
   harmonic_cut=rat(t),harmonic_length=4*m,tail_lower=rat(tail),
   later_mass=rat(upper),density_excess=rat(alpha/8))
path=Path(__file__).with_suffix('.json')
if '--make' in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(path.read_text())==doc
print('PASS',charge,upper)
