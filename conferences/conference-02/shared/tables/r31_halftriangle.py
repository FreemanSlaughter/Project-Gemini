"""Exact budget for the three-semiprime replacement in the half-level model."""
import argparse,json
from fractions import Fraction as Q
from math import factorial
from pathlib import Path

def check(red):
    d=Q(33,1000) if red else Q(159,5000)
    l=Q(5108,10000)
    t=Q(1,4)
    art=2*(t+t**3/3+t**5/5+t**7/7)
    a=d/(1-d)
    b=Q(1,5)
    c=Q(1,3)
    left=2*(b-a)+Q(2,9)*(b**3-a**3)
    right=Q(2,3)*(l-2*(c-b))+Q(2,81)*(l-6*(c-b)+6*(c**2-b**2)-Q(8,3)*(c**3-b**3))
    if not (art>l and left+right>Q(5003,10000)):
        raise SystemExit(f'FAIL mass lower {left+right} vs 5003/10000')
    ratio=Q(1,4)/d+Q(3,2)
    rate=Q(56,25)
    el=sum(rate**i/factorial(i) for i in range(8))
    if not (0<d<Q(1,12) and el>ratio>Q(3,2)):
        raise SystemExit('FAIL height')
    vs=dict(cut=d,log_lower=l,artanh=art,left=left,right=right,
            mass_lower=left+right,ratio=ratio,exp_lower=el,cap=1+rate)
    return dict(tier='Elementary integration and rational inequalities',
                framework='Half-level sublist marks and [1/4,1/3] pinning',
                rationals={k:dict(num=v.numerator,den=v.denominator) for k,v in vs.items()})

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--write',action='store_true')
    p.add_argument('--red',action='store_true')
    args=p.parse_args()
    data=check(args.red)
    path=Path(__file__).with_suffix('.json')
    if args.write: path.write_text(json.dumps(data,indent=2)+'\n')
    if json.loads(path.read_text())!=data: raise SystemExit('FAIL replay mismatch')
    print('PASS',data['rationals']['cap'],data['rationals']['mass_lower'])
