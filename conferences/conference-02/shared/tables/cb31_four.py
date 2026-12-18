"""Four-share redistribution. Exact comparisons, conditional on r31_halftriangle."""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import argparse,json
def check(red):
    a=Q(1,3)
    b=Q(39,100)
    c=Q(45,100)
    z=Q(46,100)
    h=Q(1,2)
    f=264 if not red else 240
    def exp_lo(x):
        return sum(x**i/factorial(i) for i in range(11))
    mid=(a+b)/2
    cap=Q(47,25)
    ratios=[(Q(133,100),Q(1,4)/(h-b)+Q(3,2)),(cap,Q(13,2)),(Q(205,100),Q(31,4)),(Q(1,2),Q(3,2))]
    for r,v in ratios:
        if exp_lo(r)<=v: raise SystemExit('FAIL exp')
    vals=dict(cap=1+cap,flow=Q(f),quad=2*f*b*h*((1-a-c)/2)**2,
        bx=2*f*(h-c)/27,xy=2*f*(b-a)/36,
        small=Q(1,2)+2*f*(b-a)*(h-c)/4,
        low=Q(133,100)+f*(h-c)*((c+h)/2-a)/4,
        loss=f*(b-a)*(h-a)/4,
        mid=Q(205,100)-f*(b-a)*(c-mid)*c*(1-c),
        high=Q(56,25)-f*(b-a)*(z-mid)*c*(1-c))
    if any(vals[k]>=1 for k in ('bx','xy','loss')): raise SystemExit('FAIL positivity')
    for k in ('quad','small','low','mid','high'):
        if vals[k]>=cap: raise SystemExit(f'FAIL {k} surcharge {vals[k]} >= {cap}')
    for i,(r,v) in enumerate(ratios):
        vals['exp_lo_'+str(i)]=exp_lo(r)
        vals['ratio_'+str(i)]=v
    return dict(tier='Elementary integration + rational comparisons',framework='r31_halftriangle full half-level marks, [1/4,1/3] subset pinning',rationals={k:dict(num=v.numerator,den=v.denominator) for k,v in vals.items()})
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--red',action='store_true')
    p.add_argument('--write',action='store_true')
    args=p.parse_args()
    data=check(args.red)
    path=Path(__file__).with_suffix('.json')
    if args.write: path.write_text(json.dumps(data,indent=2)+'\n')
    if json.loads(path.read_text())!=data: raise SystemExit('FAIL replay mismatch')
    print('PASS',data['rationals']['cap'])
