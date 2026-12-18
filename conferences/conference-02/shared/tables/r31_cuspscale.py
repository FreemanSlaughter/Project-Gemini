"""Localized corner checks. Red shrinks the separation on the polynomial tree."""
from fractions import Fraction as Q
from pathlib import Path
import argparse
import json

def log_bounds(x,n=16):
    v=(x-1)/(x+1)
    if not 0<v<1:
        raise ValueError('argument')
    low=2*sum(v**k/k for k in range(1,2*n,2))
    return low,low+2*v**(2*n+1)/((2*n+1)*(1-v*v))

def certificate(red):
    l,u=log_bounds(Q(2))
    a,b=1/u,1/l
    lo=a-log_bounds(b)[1]/l
    hi=b-log_bounds(a)[0]/u
    unit=10**12
    lo=Q(int(lo*unit),unit)
    hi=Q(int(hi*unit)+1,unit)
    R=2**(12 if red else 15)
    margins=dict(competitor=Q(1,32)-Q(4*64,R), window=a-Q(14425,10000),
                 decay=Q(1443,1000)-b, summable=a*a-2,
                 cost=8-4-2*b, width=Q(1,10**10)-(hi-lo),
                 powerplant=Q(4,100)-Q(1,32), corner=100-Q(17,2)**2)
    for k,x in margins.items():
        if x<=0:
            raise SystemExit(f'FAIL {k} margin {x}')
    # On [1/4,1/2], u (1-u/p)^p >= 1/8, by Bernoulli for all p.
    for p in range(2,129):
        if Q(1,4)*(1-Q(1,2*p))**p<Q(1,8):
            raise SystemExit(f'FAIL sample p={p}')
    vals=dict(beta_low=lo,beta_high=hi,kappa_low=1-hi,kappa_high=1-lo,
              separation=R,**margins)
    return dict(tier='Elementary analysis with exact rational scalar gates',
                framework='Full reference simplex, one-sided powers and polynomial tents',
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
    print('PASS',data['rationals']['beta_low'],data['rationals']['beta_high'])
