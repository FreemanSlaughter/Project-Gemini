"""Exact scalar gates for cubic stability. No evaluation of the laws."""
from fractions import Fraction as Q
from pathlib import Path
import sys,json
N=16
D=4 if '--red' in sys.argv else 5
checks={
 'disk':81*N*N-1-8*(10*N*N+1),
 'decay':8**D-2*Q(11,4)**9,
 'pi':10-Q(22,7)**2,
 'root':3-Q(5,3)**2,
 'tail':Q(36,5)-Q(12*27,3*9*Q(5,3)),
 'head':1-Q(3,20*N*N)-12*Q(4,3)/3**4,
 'first':2**N-9*N**3,
 'induction':2*N**3-(N+1)**3,
 'total':9-1-Q(36,5)}
for key,v in checks.items():
    if v<0:raise SystemExit('FAIL '+key)
d={k:dict(num=v.numerator,den=v.denominator) for k,v in dict(checks,N_min=N,rate_multiplier=D,bound=9).items()}
p=Path(__file__).with_suffix('.json')
if '--write' in sys.argv:p.write_text(json.dumps(d,indent=2)+'\n')
if json.loads(p.read_text())!=d:raise SystemExit('mismatch')
print('PASS',len(checks))
