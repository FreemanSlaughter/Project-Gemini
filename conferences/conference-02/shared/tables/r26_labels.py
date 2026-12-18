"""Permutation linear sieve transfer. --red uses the independent-label prediction for a repeated cycle size."""
from fractions import Fraction as Q
from math import comb,factorial
from pathlib import Path
import json,sys
if not __debug__:raise RuntimeError
root=Path(__file__).parent
if not (root/'r26_chorus_width.json').exists():root=Path('../../shared/tables')
D=json.loads((root/'r26_chorus_width.json').read_text())
def read(x):return Q(x['num'],x['den'])
def rat(x):return dict(num=x.numerator,den=x.denominator)
# exact toy census. K=8 abstract labels for 2-cycles of a uniform permutation on 10 points
def avoid(n):
    return sum(Q((-1)**j,2**j*factorial(j)) for j in range(n//2+1))
law=[avoid(10-2*j)/2**j/factorial(j) for j in range(6)]
assert sum(law)==1
event=sum(x*Q(comb(j,2),comb(8,2)) for j,x in enumerate(law))
guess=Q(1,16**2)
assert event==guess*(1 if '--red' in sys.argv else Q(8,7))==Q(1,224),'falling factorial required'
data=D['rationals']
W=read(data['rounded126'])
assert read(D['rows']['126000']['upper'])<=W
P=read(data['positive']);N=read(data['negative'])
rows=[]
for a in (Q(2),Q(4),Q(5919,1000),Q(5920,1000)):
    bound=-1+W+P+(a-1)*N
    margin=-Q(86,100)-bound
    assert (margin>0)==(a<Q(592,100))
    rows.append(dict(cap=rat(a),score=rat(bound),margin=rat(margin)))
print(json.dumps(dict(scope="half-prefix census of permutations. cap on negative free charge, 126",
    linear_sieve_source="Lichtman ANT 19 (2025) Theorem 2.10",W=rat(W),P=rat(P),N=rat(N),
    multiplicity_law=list(map(rat,law)),actual=rat(event),independent=rat(guess),rows=rows),indent=2))
