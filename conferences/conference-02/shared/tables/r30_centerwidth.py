"""Scalar replay for the full-simplex fixed-sign bound, with a red exponent."""
import argparse
from fractions import Fraction as Q
from pathlib import Path
import json

def certificate(red):
    s=Q(116182 if red else 116183,10000)
    k=Q(8607118,10**8)
    a=1-Q(1,2**21)
    if (Q(26,17)-1/s)**17<=2**9:
        raise SystemExit("FAIL: exponent too small even before width overhead")
    costs={}
    def check(key,margin):
        if margin<=0:
            raise SystemExit("FAIL: "+key)
        costs[key]=Q(margin)
    check("density",2**7-(8+3*12+52))
    check("weight",2**8-Q(4,3)**17)
    check("rho_lower",2**9-Q(7,5)**17)
    check("rho_upper",Q(3,2)**17-2**9)
    check("low_exp",2**6-2*Q(11,4)**3)
    check("high_exp",8-Q(11,4)**2)
    check("power_integral",8-1-2/(Q(7,5)-1))
    check("combination",2**43-9*2**39)
    check("root",(Q(26,17)-k)**17-2**9)
    check("summable",17*k/18-Q(1,18))
    check("exponent",s*k*a-1)
    check("logarithmic_cost",k*(768*a-69)-60)
    check("center",Q(1,4096)-2**43*(Q(1,2**56)+Q(1,2**60)))
    check("spectral",Q(17,24)**2-Q(1,2))
    floor=1-Q(17,24)-Q(1,512)-Q(1,1024)-(1+Q(321,80))/4096-Q(197,2**22)
    check("prime_margin",floor-Q(2,7))
    check("target",Q(233,20)-s)
    check("target_surd",32-(Q(233,20)-6)**2)
    if (32+4+12)*Q(3,4)!=36 or 2*(2**7)**2*2**54*8!=2**72:
        raise SystemExit("kernel or second moment cost mismatch")
    costs.update(mode_constant=Q(2**768),exponent_s=s,kappa_lower=k,prime_floor=floor)
    return dict(tier="Exact rational arithmetic",framework="Uniform cap, D <= 2, one corrected ordinary or marked inequality",rationals={key:dict(num=v.numerator,den=v.denominator) for key,v in costs.items()})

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
        raise SystemExit("certificate mismatch")
    print("PASS",len(data['rationals']),"rational entries, prime floor",data['rationals']['prime_floor'])
