"""Scalar margins for the four separate equations. Red removes two matched pairs."""
import argparse
import json
from fractions import Fraction as Q
from math import comb, factorial
from pathlib import Path


def replay(red):
    h=6 if red else 8
    gains=comb(2*h,h)
    K=2**40
    margins=dict(
        balanced_lo=Q(5,16)-Q(h,256)-Q(1,4),
        balanced_hi=Q(1,2)-Q(7,16)-Q(h,256),
        unbalanced=16-Q(2*h,256)-Q(7,16)-15,
        competitor=Q(1,2)-Q(4**h*64,2**16*256),
        plant=(Q(gains,12)-256-3)/2-256,
        volume=2**45-factorial(16),
        density=2**289-2**288-3,
        center_leak=Q(1,1000)-Q(43,2**20),
        endpoint_leak=Q(1,1000)-Q(3,2**20),
        row_margin=Q(49,100)-Q(1,100)-Q(1,3),
        low=Q(1,2)-Q(1,100)-Q(1,100),
        aux=Q(1,4)-3*(Q(3,2)*Q(2,256)+Q(1,100)),
        tree_tilt=Q(3,8)*Q(7,8)-Q(7,80)-Q(18,1024),
        bulk_tilt=Q(3,8)*Q(1,4)-Q(18,1024))
    for name,v in margins.items():
        if v<=0:
            raise SystemExit('FAIL: '+name)
    assert 8+54+192+45-4==295 and 295-8+1==288 and K==2**20*2**20
    return dict(scope='scalar checks only, asymptotic onset',pairs=h,
                balanced=gains, cap_multiplier=dict(num=2**289,den=1),
                margins={n:dict(num=v.numerator,den=v.denominator) for n,v in margins.items()})


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--red',action='store_true')
    p.add_argument('--write',action='store_true')
    args=p.parse_args()
    data=replay(args.red)
    path=Path(__file__).with_suffix('.json')
    if args.write:
        path.write_text(json.dumps(data,indent=2)+'\n')
    if json.loads(path.read_text())!=data:
        raise SystemExit('replay mismatch')
    print('PASS',len(data['margins']),'margins',data['balanced'],'balanced patterns')
