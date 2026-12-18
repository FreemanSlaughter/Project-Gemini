"""Rational log brackets for standard simplex thresholds using powers of two."""
from fractions import Fraction as Q
import json,sys
def bounds(z):
    s=(z-1)/(z+1)
    b=sum(2*s**(2*i+1)/(2*i+1) for i in range(12))
    return b,b+2*s**25/(25*(1-s*s))
def bracket(d):
    k=d.bit_length()-1
    return tuple(Q(d,d-1)*(a*k+b) for a,b in zip(bounds(Q(2)),bounds(Q(d,2**k))))
def main():
    rows={}
    for d in (4,5,50,51):
        a,b=bracket(d)
        rows['lo'+str(d)]=a
        rows['hi'+str(d)]=b
    assert rows['hi50']<Q(3992,1000)<4<rows['lo51']
    assert rows['hi4']<Q(185,100)<2<rows['lo5']
    if '--red' in sys.argv: assert rows['lo51']<=4,'Cor 37 bound no longer <=4 at d=51'
    return dict(tier='Elementary rational calculation',framework='Polymath8b Corollary 37 upper bound only, no attainment',
        note='12 terms of 2 atanh at each reduced argument with geometric tail. --red tests extending BV rejection to 51.',
        rationals={k:dict(num=str(x.numerator),den=str(x.denominator)) for k,x in rows.items()})
if __name__=='__main__': print(json.dumps(main(),indent=2))
