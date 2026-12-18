"""Verify rational constants for the damped length estimate."""
from fractions import Fraction as Q
import argparse
from pathlib import Path
import json

def certificate(red):
    p=44 if red else 45
    l,u=Q(14425,10000),Q(1443,1000)
    k,K=Q(86,1000),Q(7,80)
    s=Q(53,100)
    margins=dict(discount=p-47*K-38*2*s,
        rho_low=1-Q(6932,10000)*l,rho_high=Q(6931,10000)*u-1,
        r_low=l*l-2,r_high=2**53-u**100,
        k_low=(Q(26,17)-k)**17-2**9,
        poisson_floor=(l-1)*Q(6931,20000)-Q(1,8),
        geometric=32-1/(1-2/l**2)-1/(1-u/2),
        first=256**2-4*Q(11,4)**3*8**3,
        second=2**17-2*8*(256*8+1)*2,
        power=1+k-2*s,
        main=2**25-3*27*2**18,tail=2**22-3*4*64*2**12,
        absorb=Q(1,4096)-Q(2**25,2**38)-Q(2**22,2**80),
        plain=488*k+(Q(1,2)-K)*8-45,
        log=512*k+(Q(1,2)-K)*3-45,
        count_slope=Q(3,4)-8*K,
        count_intercept=(512-160)*k-1)
    for name,value in margins.items():
        if value<=0:
            raise SystemExit("FAIL: "+name)
    if not (1+s-l==K and 2**9*2**17*32**2==2**36 and
            Q(1,2)+Q(1+4+16,2)+16==27 and 2*8*256*8==2**15):
        raise SystemExit("FAIL: scalar identity")
    margins.update(cap_factor=Q(1,2**p),prefactor=2**488,log_prefactor=2**512)
    return dict(tier='Exact rational arithmetic',framework='Full simplex, fixed signs, corrected ordinary or marked projection and D <= 2',
                rationals={key:dict(num=v.numerator,den=v.denominator) for key,v in margins.items()})

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    parser.add_argument('--red',action='store_true')
    args=parser.parse_args()
    data=certificate(args.red)
    path=Path(__file__).with_suffix('.json')
    if args.write:
        path.write_text(json.dumps(data,indent=2)+'\n')
    if data!=json.loads(path.read_text()):
        raise SystemExit('certificate mismatch')
    print('PASS',len(data['rationals']),'entries',data['rationals']['discount'])
