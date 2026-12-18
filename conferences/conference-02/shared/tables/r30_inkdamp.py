"""Scalar margins for the damped second square. Replay next to JSON."""
from fractions import Fraction as Q
from pathlib import Path
import sys,json
m=510 if '--red' in sys.argv else 512
k=Q(8607118,10**8)
s=Q(116183,10000)
a=1-Q(1,2**21)
e=Q(11,4)
tests={
    'A squared comparison':256**2-4*e**3*8**3,
    'Y coefficient slack':256-2*4**2,
    'diagonal square':32**2-8**3,
    'off diagonal square':8**2-e**3,
    'exp2':8-e**2,
    'integrated power':8-1-2/Q(2,5),
    'square root':2**38-256*2*8*128**2*32*8*8,
    'rho':(Q(26,17)-k)**17-2**9,
    'slope':s*k*a-1,
    'width':k*(m*a-69)-38,
    'band':Q(38*17,18)-35,
    'center':Q(1,4096)-12*2**19*(Q(1,2**35)+Q(1,2**m))}
for key,v in tests.items():
    if v<=0: raise SystemExit('FAIL '+key)
tests.update(prefactor=2**m,exponent=s)
data={key:dict(num=v.numerator,den=v.denominator) for key,v in tests.items()}
out=Path(__file__).with_suffix('.json')
if '--write' in sys.argv:out.write_text(json.dumps(data,indent=2)+'\n')
if data!=json.loads(out.read_text()):raise SystemExit('replay mismatch')
print('PASS',len(data))
