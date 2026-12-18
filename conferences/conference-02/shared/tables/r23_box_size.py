"""Bound on the size of the selected addition, relative to the uncut product mass."""
from fractions import Fraction as F
from math import comb
import json,sys
from pathlib import Path
assert __debug__
k=2680
c=F(1159,8713)
T=F(7,20)
def cdf(x):return (x/T)*(c+(k-1)*T)/(c+(k-1)*x)
p=1-cdf(F(1,k))
assert p>F(11,100)
assert F(53,k)<F(1,50)<F(54,k)
# 2^-N Markov. Total prime quadratic form <= rho*k*T times squared norm.
u=comb(k,3)*2**53*(1-F(11,200))**(k-3)
assert u<F(1,10**39)
assert 2*F(260599,10**6)*k*T*F(4,10**20)<F(1,10**16)
assert F(4,10**20)**2>u>F(1,10**41)
print(float(u))
out=dict(tier="Exact rational",framework="R23 beam box ordinary mass divided by uncut product mass",rationals={s:dict(num=x.numerator,den=x.denominator) for s,x in [('p',p),('green',F(1,10**39)),('red',F(1,10**41))]})
path=Path(__file__).with_suffix('.json')
if '--write' in sys.argv:path.write_text(json.dumps(out,indent=2)+'\n')
assert out==json.loads(path.read_text())
