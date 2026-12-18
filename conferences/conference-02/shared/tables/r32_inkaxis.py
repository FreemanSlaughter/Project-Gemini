"""Scalar gates, expanding squared Chebyshev interval and quiet family."""
import sys,json
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
K=5 if '--red' in sys.argv else 6
R=Q(103,10)
E=Q(68,25)
g={
'e': E-sum(Q(1,factorial(j)) for j in range(7))-Q(8,7*factorial(7)),
'radius':R-(Q(22,7)+Q(1,16))**2,
'noise_node':9-4*(R+9)/9,
'noise':2**24-E**3*9**K,
'decay':Q(9,10)-3*E**12*((R+Q(9,2))/135)**K,
'head':11-144*24/(144-R)*Q(9,10)**16,
'quiet':Q(1,8)-Q(7,4*16),
'volume':1-8*Q(1,32)*Q(1,16)*Q(1,4)}
for key,v in g.items():
    if v<=0:raise SystemExit('FAIL '+key)
obj={key:dict(num=v.numerator,den=v.denominator) for key,v in dict(g,rate_multiplier=K,noise_bits=24).items()}
p=Path(__file__).with_suffix('.json')
if '--write' in sys.argv:p.write_text(json.dumps(obj,indent=2)+'\n')
if json.loads(p.read_text())!=obj:raise SystemExit('mismatch')
print('PASS',len(g))
