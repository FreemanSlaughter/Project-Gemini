"""Four projected equalities and three one-sided inequalities. Red tests m=511."""
from fractions import Fraction as Q
from pathlib import Path
import argparse
import json

root = Path(__file__).resolve().parent


def readq(x):
    return Q(x['num'], x['den'])


def encode(v):
    return dict(num=v.numerator, den=v.denominator)


def certificate(red):
    cells = json.loads((root / 'r30_converse.json').read_text())
    tree = json.loads((root / 'r30_treecap.json').read_text())
    m = 511 if red else 512
    shift = Q(1, 2**18)
    z = Q(13,10)
    margins = dict(
        tilt=z**8-8,
        exponential=64**2-z**2*Q(11,4)**7,
        fourier=64-Q(2*(144+432),27),
        sum=2**21-64**2*16*21,
        tail=-26-(57+21+Q(7,80)*m+Q(3,2)*9-Q(3,8)*(m-70-9)),
        slope=Q(3,8)-Q(7,80)-(Q(3,2)+Q(3,8))/256,
        entries=4-max(abs(readq(x)) for row in cells['rows'] for col in row[:3] for x in col),
        det=readq(cells['det'][0])-Q(1,2),
        drift=shift-Q(3*32*2,2**26),
        lower=min(readq(pair[0]) for pair in cells['weights'])-2,
        upper=Q(326155,100000)-max(readq(pair[1]) for pair in cells['weights']),
        repaired=Q(3262,1000)-Q(326155,100000)-shift,
        background=Q(86,1000)*512+(Q(1,2)-Q(7,80))*9-47,
        ordinary=13-3*(2+Q(1,160))*2,
        marked=300-3*Q(2048,21)-1,
        deficit=Q(1,20)-Q(11+30+27+13,4096)-Q(1,1024)-Q(300,2**22),
        response=readq(tree['margins']['response'])+Q(1,64)-Q(1,40),
        gain=Q(2**57,2**51*40)-Q(21,20)-Q(1,2),
        cap=2**58-2**57-4)
    for name,value in margins.items():
        if value<=0:
            raise SystemExit('FAIL: '+name)
    return dict(scope='one dyadic width with four projected modes of zero coefficient sum',
                min_m=m, cap_factor=encode(2**58), height_drift=encode(shift),
                margins={name:encode(value) for name,value in margins.items()})


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--red',action='store_true')
    p.add_argument('--write',action='store_true')
    args=p.parse_args()
    data=certificate(args.red)
    path=Path(__file__).with_suffix('.json')
    if args.write:
        path.write_text(json.dumps(data,indent=2)+'\n')
    if json.loads(path.read_text())!=data:
        raise SystemExit('replay mismatch')
    print('PASS', len(data['margins']), 'margins, tail',data['margins']['tail'])
