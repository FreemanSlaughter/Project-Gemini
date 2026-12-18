"""Exact scalar replay. --red increases the toggled share by eight."""
from fractions import Fraction as Q
from pathlib import Path
import argparse
import json


def certificate(red=False):
    a = Q(1, 128 if red else 1024)
    R = 2**17
    jumps = a*(64+Q(2048,R))
    competitors = Q(8*8*64,R)
    marked = Q(24)/(1-Q(3,8))/(1-Q(1,16))
    margins = {
        'retention': Q(1,2)-jumps-competitors,
        'slope': Q(3,4)-Q(8,3)*(Q(1,4)+4*a),
        'center': Q(1,2)-Q(1,8)-Q(1,64)-Q(1,3),
        'marked': 41-marked,
        'net': Q(1,6)-Q(14,4096)-Q(41,2**22)-Q(1,64)-Q(1,8),
        'width': 47*Q(86,1000)-4,
        'cap': 2**77-1-8*2**63/a,
    }
    for key,value in margins.items():
        if value <= 0:
            raise SystemExit(f'FAIL {key} margin {value}')
    volume = Q(4,2*2*16*4*2)
    if volume != Q(1,128) or 4*R*1024 != 2**29 or 9+29*2-4 != 63:
        raise SystemExit('FAIL volume')
    values = dict(alpha_times_L=a,R=R,jumps=jumps,competitors=competitors,
                  volume=volume,marked_bound=marked,**margins)
    return dict(tier='Elementary analysis, exact scalar replay',
                framework='Full simplex, three one-sided tests and endpoint-compatible steps',
                rationals={k:dict(num=v.numerator,den=v.denominator) for k,v in values.items()})

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--write',action='store_true')
    p.add_argument('--red',action='store_true')
    args = p.parse_args()
    data = certificate(args.red)
    path = Path(__file__).with_suffix('.json')
    if args.write:
        path.write_text(json.dumps(data,indent=2)+'\n')
    if data != json.loads(path.read_text()):
        raise SystemExit('FAIL replay mismatch')
    print('PASS',len(data['rationals']),'rational checks and parameters')
