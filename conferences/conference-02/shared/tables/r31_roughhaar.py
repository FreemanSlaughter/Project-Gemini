"""Isolated-jump response, exact small examples and retention gates."""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path


def sample(n,tau,mask):
    # Two or three original shares in a small artificial cell. No probability
    # or scale claim about this example. It checks the toggle and reflection.
    knots=[Q(i,4) for i in (1,2,3)]
    small=[Q(2**j,1000) for j in range(n)]
    a=tau-Q(6,80000)-sum(x for i,x in enumerate(small) if mask>>i&1)
    y=Q(20,80000)
    xs=small+[a,1-a-y-sum(small),y]
    p=(-1)**len(xs)
    sh=(-1)**(1+mask.bit_count())
    sums=[(sum((x for j,x in enumerate(xs) if i>>j&1),Q(0)),(-1)**i.bit_count())
          for i in range(2**len(xs))]
    if sum(xs)!=1 or min(xs)<=0 or any(v in knots for v,s in sums):
        raise SystemExit('FAIL geometry')
    for k in knots:
        got=sum(s for v,s in sums if v>k)
        target=-sh*((tau==k)-p*(1-tau==k))
        if got!=target:
            raise SystemExit('FAIL parity')
    return len(knots)


def certificate(red):
    sep=2**(10 if red else 11)
    margins=dict(retention=Q(1,2)-Q(4*3*64,sep),
                 large=1-Q(1,16)-Q(4,64)-Q(1,2),
                 loglength=Q(1,2)-Q(1,8)-Q(1,3),
                 volume=Q(4,2*2*2*3*4)-Q(1,32),
                 stirling=Q(1,32*3)-Q(1,128))
    for name,v in margins.items():
        if v<=0:
            raise SystemExit(f'FAIL {name} margin {v}')
    if sep*1024*4!=2**23:
        raise SystemExit('FAIL scale')
    count=sum(sample(n,Q(i,4),mask) for n in (2,3) for i in (1,2,3) for mask in range(2**n))
    return dict(tier='Elementary analysis and finite algebra',framework='Full reference simplex restricted to min share > 1/t',
                subset_tests=count,rationals={k:dict(num=v.numerator,den=v.denominator) for k,v in margins.items()})


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    parser.add_argument('--red',action='store_true')
    args=parser.parse_args()
    path=Path(__file__).with_suffix('.json')
    data=certificate(args.red)
    if args.write:
        path.write_text(json.dumps(data,indent=2)+'\n')
    if json.loads(path.read_text())!=data:
        raise SystemExit('FAIL replay mismatch')
    print('PASS',data['subset_tests'],'subset tests and five margins')
