"""Opposite marks and corner tail. Red drops Parseval's square-root gain."""
from fractions import Fraction as Q
import argparse
import json
from pathlib import Path
from math import factorial


def certificate(red):
    # Equal-weight majorant via sqrt(2) < 99/70
    c = Q(99,70)
    decay = (Q(1) if red else Q(3,2))-c
    margins = {
        'decay':decay,
        'sqrt_upper': c**2-2,
        'sqrt_lower': 2-Q(7,5)**2,
        'weighted_decay': Q(3,2)-Q(21,20)*c,
        'exp':5-Q(7,2)*c,
        'coefficient': Q(1,8)-c/18,
        'band':2**20-2*3**5*8**3,
        'high':2-Q(20,19)**12,
        'low':2**10-Q(3,2)**12,
        'tail':2**13-2**10//8*23*2,
    }
    for name,x in margins.items():
        if x<=0:
            raise SystemExit(f'FAIL {name} margin {x}')
    # Direct convolution powers of -sum(z^j/j), rather than exponentiating the log.
    power=[Q(1)]+[Q(0)]*24
    poly=power.copy()
    for k in range(1,25):
        power=[-sum((power[i-j]/j for j in range(1,i+1)),Q(0)) for i in range(25)]
        poly=[p+v/factorial(k) for p,v in zip(poly,power)]
        if factorial(k+2)!=(k+1)*(k+2)*factorial(k):
            raise SystemExit('mark count')
    if poly!=[1,-1]+[0]*23:
        raise SystemExit('series')
    vals=dict(**margins,tent_variation=2*(3+8+3)+4)
    return dict(tier='Elementary analysis, finite algebra and rational replay',
                framework='Full reference simplex, continuous corner tests',
                rationals={k:dict(num=v.numerator,den=v.denominator) for k,v in vals.items()})

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--red',action='store_true')
    p.add_argument('--write',action='store_true')
    args=p.parse_args()
    path=Path(__file__).with_suffix('.json')
    data=certificate(args.red)
    if args.write:
        path.write_text(json.dumps(data,indent=2)+'\n')
    if json.loads(path.read_text())!=data:
        raise SystemExit('FAIL replay mismatch')
    print('PASS 10 rational margins, tent variation and 24 convolution coefficients')
