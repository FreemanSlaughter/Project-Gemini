"""Rational comparisons for the CRT transfer, not a verification of BV or Mertens."""
from fractions import Fraction as Q
import sys,json
H=sum(Q(1,j) for j in range(1,9))
log2=2*(Q(1,3)+Q(1,81))
slack=4*log2-H
assert slack>Q(1,25)
# exp(gamma) < 2 exp(-1/25) <= 25/13
gammaexp=Q(25,13)
rho=gammaexp/4
assert 2*rho<Q(97,100)<1
eta=Q(1,24)
assert 2*(Q(1,4)+3*eta)==Q(3,4)
if '--red' in sys.argv: assert 3*rho<1, 'this numerical upper bound does not exclude three'
rows={k:globals()[k] for k in ['H','log2','slack','gammaexp','rho','eta']}
print(json.dumps(dict(tier='Elementary rational gates',framework='BV and Mertens CRT transfer',
    note='log2 is a lower bracket, gammaexp and rho are upper brackets. Red attempts to exclude three by this estimate.',
    rationals={k:dict(num=str(x.numerator),den=str(x.denominator)) for k,x in rows.items()}),indent=2))
