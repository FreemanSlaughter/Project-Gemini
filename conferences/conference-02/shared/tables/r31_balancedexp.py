"""Rational certificate for the balanced triple at common base 3/2."""
from fractions import Fraction as Q
from pathlib import Path
from math import factorial
import argparse, json

def check(red):
    w=Q(2450 if red else 2451,10**5)
    p=Q(2,3)**106
    z=Q(76314,10**5)
    h=Q(77,100)
    def f(x): return (1-x)**2/(1+x+x*x)
    r=f(z)/f(Q(1,10**8))
    rlo=f(Q(76315,10**5))
    if w/(1+w) < rlo:
        raise SystemExit(f"FAIL balanced triple: {w/(1+w)} < {rlo}")
    L=sum(Q(2,(2*k+1)*5**(2*k+1)) for k in range(4))
    U=L+Q(2,9*5**9)*Q(25,24)
    H=Q(405,1000)*((1+w)*Q(13,5)-w*Q(10600001,100000))
    si=sum((-1)**k*Q(3**(2*k+1),(2*k+1)*factorial(2*k+1)) for k in range(5))+Q(1,294)
    E=sum(Q(1,factorial(i)) for i in range(8))+Q(9,8*factorial(8))
    cost=Q(201,100)*42*40/3+44
    gates=dict(zlow=Q(4,9)-z**3,zhigh=Q(76315,10**5)**3-Q(4,9),
               ztail=Q(1,10**8)-h**106,ratio=w/(1+w)-r,
               loglower=L-Q(405,1000),logupper=43-106*U,
               coth=Q(10600001,100000)-106*(1+p*p)/(1-p*p),
               main=H-Q(26,1000),sinint=Q(186,100)-si,
               exp4=42*(1+Q(7,25)+Q(7,25)**2/2)-E**4,
               block=Q(3,4)-1/(1+Q(27,43)**2),
               series=40-Q(20,3)-7-Q(1849,72),
               psmall=Q(201,100)-2/(1-p)**2,
               signed=44-43/(1-p*p),debit=1170-cost,
               surplus=Q(26,1000)-10**14*1170*p)
    for k,v in gates.items():
        if v<=0: raise SystemExit(f"FAIL {k} margin {v}")
    vals=dict(weight=w,base=Q(3,2),large_index=Q(106),ratio_hi=r,main_lo=H,
              even_coeff=2*p/(1-p)**2,small_odd=(1+w)*Q(12,5),
              large_odd=-(1+w)*2*p/(1-p*p),positive_hi=1170*p,**gates)
    return dict(tier="Exact rational gates, integration and optimization on paper",
                framework="Full simplex, Type I and a prime-free projection",
                rationals={k:dict(num=v.numerator,den=v.denominator) for k,v in vals.items()})
if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--write',action='store_true')
    cli.add_argument('--red',action='store_true')
    args=cli.parse_args()
    path=Path(__file__).with_suffix('.json')
    data=check(args.red)
    if args.write: path.write_text(json.dumps(data,indent=2)+'\n')
    if json.loads(path.read_text())!=data: raise SystemExit('FAIL replay mismatch')
    print('PASS',len(data['rationals']),'entries, main lower',data['rationals']['main_lo'])
