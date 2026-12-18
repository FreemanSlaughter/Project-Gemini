"""Replay the rational gates for adding index two to {1,N}."""
from fractions import Fraction as Q
from pathlib import Path
import json, argparse

def cert(red):
    z0,z1=Q(7631428,10**7),Q(7631429,10**7)
    need=lambda z:(1-z+z*z)/(3*z)
    w=Q(35783 if red else 35784,10**5)
    if w<need(z1):
        raise SystemExit(f'FAIL weight {w} < balanced triple lower bound {need(z1)}')
    L=sum(Q(2,(2*k+1)*5**(2*k+1)) for k in range(6))
    U=L+Q(2,13*5**13)*Q(25,24)
    c=lambda x: Q(13,5)*x/(Q(13,5)*x-1)
    G=L*(Q(13,5)-w*Q(5,13))
    D=1170*Q(2,3)**106*10**12
    ratio=2*Q(2,3)**2*Q(108,106)**2
    vals=dict(zlo=z0,zhi=z1,w=w,weight_lo=need(z1),weight_hi=need(z0),
              main_lo=G,initial_debit=D,floor=G-D,ratio=ratio,
              loglo=L,loghi=U,cap_lo=c(U),cap_hi=c(L),
              corner=-2*(25-5*9+10))
    if not (z0**3<Q(4,9)<z1**3 and need(z0)<w and G>Q(9984,10000)
            and D<Q(26,100000) and G-D>Q(99814,10**5) and ratio<1
            and Q(1944702,10**5)<c(U)<c(L)<Q(1944703,10**5)
            and vals['corner']==20):
        raise SystemExit('FAIL numerical gates')
    return dict(tier='Rational gates and analytic simplex argument',
                framework='Lower-half C_B, even projection, odd prime-free differences',
                rationals={k:dict(num=v.numerator,den=v.denominator) for k,v in vals.items()})
if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--write',action='store_true')
    cli.add_argument('--red',action='store_true')
    args=cli.parse_args()
    path=Path(__file__).with_suffix('.json')
    data=cert(args.red)
    if args.write: path.write_text(json.dumps(data,indent=2)+'\n')
    if json.loads(path.read_text())!=data: raise SystemExit('FAIL replay mismatch')
    print('PASS',len(data['rationals']),'entries, corner',data['rationals']['corner'])
