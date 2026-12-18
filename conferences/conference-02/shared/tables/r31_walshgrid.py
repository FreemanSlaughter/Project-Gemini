"""Scalar estimates for separated jump grids. Red quadruples toggle width."""
import argparse
from fractions import Fraction as Q
from math import factorial
import json
from pathlib import Path


def check(red=False):
    width = Q(2,256 if red else 1024)
    g = Q(19,20)
    l = 2*(Q(1,3)+Q(1,81))
    u = l + 2*Q(1,243*5)*Q(9,8)
    survival = Q(1,2)-Q(2500,32768)-Q(1,32)-Q(2,62)
    margin = dict(
        retention=Q(1,2)-width*(64+Q(2048,2**17)+Q(48,2**27))-Q(8*8*64,2**17),
        log_lower=l-Q(69,100), log_upper=Q(25,36)-u,
        half=2-(Q(25,18)*Q(62,61))**2,
        two_thirds=4-(Q(25,18)*Q(8,7))**3,
        root=Q(17,12)**2-2, geometric=2*g**12-1,
        walk=Q(1,32)-g/(1-g)/2**10,
        lower_count=(32768-20)*Q(69,100)-32768*(Q(2,3)+Q(1,50)),
        upper_count=1-Q(25,36)-Q(1,50),
        survival=survival-Q(1,4), unconditional=survival/2**20-Q(1,2**24),
        cap=2**102-2**101-1)
    for name,x in margin.items():
        if x<=0:
            raise SystemExit(f'FAIL {name} margin {x}')
    if Q(4,2*2*16*2*2*8*1024*2**58*2**24)!=Q(1,2**101):
        raise SystemExit('FAIL payout')
    # Direct comparison to the factorial ratio, rounding log(2) upwards.
    for n in range(2,258,2):
        for h in range(0,n//5+1,2):
            cost = (Q(25,18)*n)**h*factorial(n-h)/factorial(n)
            if cost**3 > 4**h or (h*32 <= n and cost**2 > 2**h):
                raise SystemExit(f'FAIL thinning at {n},{h}')
    return dict(tier='Elementary analysis plus exact scalar replay',
        framework='Separated step knots on full simplex, three one-sided tests',
        rationals={k:dict(num=v.numerator,den=v.denominator) for k,v in margin.items()})

if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--red',action='store_true')
    parser.add_argument('--write',action='store_true')
    args = parser.parse_args()
    data = check(args.red)
    path = Path(__file__).with_suffix('.json')
    if args.write:
        path.write_text(json.dumps(data,indent=2)+'\n')
    if json.loads(path.read_text())!=data:
        raise SystemExit('FAIL replay mismatch')
    print('PASS',len(data['rationals']),'margins and even n through 256')
