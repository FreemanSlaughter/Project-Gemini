"""Cubic test and Laplace exponents. Red replaces the cubic by one sine."""
import argparse
from fractions import Fraction as Q
from pathlib import Path
import json

def certificate(red):
    a,b=(Q(1,2),Q(0)) if red else (Q(9,16),Q(1,16))
    exponents={1:a,-1:-a,3:b,-3:-b}
    lead=2*a-1
    if lead<=0:
        raise SystemExit(f'FAIL positive jump power: {lead}')
    if (2*a+6*b,-8*b)!=(Q(3,2),Q(-1,2)):
        raise SystemExit('FAIL cubic')
    # Increasing powers of s, verify 1 +/- cubic by multiplication.
    for e in (-1,1):
        p=[Q(0)]*4
        for j,t in enumerate([1,2*e,1]):
            p[j]+=t
            p[j+1]-=Q(e*t,2)
        if p!=[1,e*Q(3,2),0,-e*Q(1,2)]:
            raise SystemExit('FAIL bounded test')
    other=max(exponents[j]+exponents[k]-1 for j in exponents for k in exponents if (j,k)!=(1,1))
    if other!=Q(-3,8) or any(exponents[j]+exponents[-j] for j in exponents):
        raise SystemExit('FAIL branch pairs')
    pi0=4*(Q(1,2)-Q(1,24)+Q(1,3)-Q(1,81))
    scale=1/(Q(5,2)-lead)
    if pi0<=Q(28,9) or scale*lead!=Q(1,19):
        raise SystemExit('FAIL rough cutoff')
    vals=dict(main_branch=a,third_branch=b,jump_power=lead,other=other,
              pi_lower=pi0,frequency_power=scale,rough_power=scale*lead)
    return dict(tier='Elementary analysis and exact scalar checks',
                framework='Reference simplex, finite step functions with inside endpoint values',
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
    print('PASS cubic bound, 16 branch pairs, rough exponents')
