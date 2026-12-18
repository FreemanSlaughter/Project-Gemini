"""Exact scalar margins for the fractional-power expansion."""
import json,sys
from fractions import Fraction as Q
from pathlib import Path
a=Q(1,12)
C=2**19
D=2**(22 if '--red' in sys.argv else 23)
R=2**27
checks={
 'p1_second_derivative':36-(1+4+6+16+4),
 'p1_first_function':36-(1+2+4),
 'p1_integrals':36-(1+2*(1+4+3)),
 'p2_weighted_atom':2-2**2*Q(1,2),
 'linear':D-C*(3+1/a),
 'quadratic':R-C*(1+1/a+1/a**2),
 'disk':(Q(3,2)-a)**2-2,
 'cap':Q(1,2)-Q(D,2**24)}
for k,v in checks.items():
    if v<0:raise SystemExit('FAIL '+k)
data={k:dict(num=v.numerator,den=v.denominator) for k,v in dict(checks,linear_constant=D,remainder_constant=R).items()}
p=Path(__file__).with_suffix('.json')
if '--write' in sys.argv:p.write_text(json.dumps(data,indent=2)+'\n')
if data!=json.loads(p.read_text()):raise SystemExit('mismatch')
print('PASS',len(checks))
