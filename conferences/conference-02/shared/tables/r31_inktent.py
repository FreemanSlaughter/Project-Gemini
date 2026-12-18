"""Exact scalar margins for the one-sided tent limit."""
from fractions import Fraction as Q
from pathlib import Path
import sys,json
decay=Q(1,11 if '--red' in sys.argv else 12)
e=Q(11,4)
margins={
 'f_density': 4*3-4,
 'derivative_density_nonnegative': 4*3-(1+4+5+2),
 'rho_lower': 2-Q(7,5)**2,
 'rho_upper': Q(3,2)**2-2,
 'decay': (Q(3,2)-decay)**2-2,
 'A_squared': 128**2-e**3*8**3,
 'zero_ratio':64-34,
 'zero_power_squared':32**2-8**3,
 'positive_n_squared':8**2-e**3,
 'shell':8-e**2,
 'integrated':8-1-2/Q(2,5),
 'band_squared': 8192**2-128*8*16*32*8*8,
 'dyadic':2*17**12-18**12,
 'total':2**19-3*19*8192}
for k,v in margins.items():
    if v<0 or (v==0 and not k.endswith('_nonnegative')):raise SystemExit('FAIL '+k)
data={k:dict(num=v.numerator,den=v.denominator) for k,v in dict(margins,decay_power=decay,constant=2**19).items()}
path=Path(__file__).with_suffix('.json')
if '--write' in sys.argv:path.write_text(json.dumps(data,indent=2)+'\n')
if data!=json.loads(path.read_text()):raise SystemExit('mismatch')
print('PASS',len(margins))
