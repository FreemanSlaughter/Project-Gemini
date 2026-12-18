"""Rational gates for the cubic inverse estimates. No transcendental calls."""
import argparse
import json
from fractions import Fraction as Q
from math import factorial
from pathlib import Path

def check(red):
    def test(cond, msg):
        if not cond: raise SystemExit('FAIL '+msg)
    def rat(x): return dict(num=x.numerator,den=x.denominator)
    n=16
    b=Q(7,64)
    mass=Q(1,32)*Q(1,16)*Q(1,4)
    density=Q(1,32)*Q(1,4)*4/2
    test(density==Q(1,64) and mass==Q(1,2048),'pushforward')
    e=Q(68,25)
    test(sum(Q(1,factorial(k)) for k in range(7))+Q(8,7*factorial(7))<e,'exp')
    ratio=(Q(1,16)+(b/n)**2)/(4-(b/n)**2)
    test(ratio<Q(1,63),'disk')
    test(factorial(16)<7**16 and (1+Q(1,16))**16>Q(16,7),'factorial')
    t=Q(7,4)
    test(t+1<1+t*t and 4*(1+t*t)<Q(17,4)**2,'polynomial')
    head=Q(17,4)*e**2/63
    test(head<Q(1,2) and n**4==2**n and (n+1)**4<2*n**4,'analytic part')
    test(Q(16*n**4,(n*n-4)*(n*n-16))<18,'L1')
    c=4*b**3*(mass+18*b*density)
    reciprocal=6200 if red else 6000
    test(c*reciprocal<1,f'cubic constant {c} >= 1/{reciprocal}')
    price=Q(17,4)*e**2*(Q(1,16)+(b/n)**2)/b**2
    test(price<200 and n*Q(1,4)<=n**2,'noise')
    return dict(tier='Rational comparisons and analysis on paper',
                framework='Bounded signed weights on the rectangle family of r32_quiet',
                minimum_nodes=n,support=rat(b),density=rat(density),mass=rat(mass),
                disk_ratio=rat(ratio),head=rat(head),constant=rat(c),
                noise_base=rat(price),inverse_constant=reciprocal)
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--write',action='store_true')
    parser.add_argument('--red',action='store_true')
    args=parser.parse_args()
    data=check(args.red)
    path=Path(__file__).with_suffix('.json')
    if args.write: path.write_text(json.dumps(data,indent=2)+'\n')
    if json.loads(path.read_text())!=data: raise SystemExit('FAIL replay mismatch')
    print('PASS',data)
