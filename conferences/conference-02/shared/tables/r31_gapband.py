"""Exact scalar replay for the mark repair at (1/4,1/3)."""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import argparse,json

def cert(red):
    r=Q(99,100)
    x0=Q(477,2000)
    def lo(t):
        return sum(2*t**(2*i+1)/(2*i+1) for i in range(4))
    def ex(x): return sum(x**i/factorial(i) for i in range(9))
    c0=Q(1,6)/(Q(1,3)-x0)/(Q(3,4)-x0)
    t=Q(1,3)
    top=2*(lo(t)+2*t**9/(9*(1-t*t)))
    low=lo(Q(1,9))
    if top>=Q(13864,10000) or low<=Q(223,1000) or lo(t)<=Q(6931,10000):
        raise SystemExit("FAIL logarithms")
    if not (ex(Q(1235,1000))>c0 and lo(Q(569,4569))>Q(1,4)
            and ex(Q(13,10))>Q(11,3)):
        raise SystemExit("FAIL chord")
    D=sum((2**i+Q(1,3)**i+2*(-1)**(i+1))/i*
          ((Q(1,3)**i-Q(1,11)**i)/i-Q(1,11)**i*Q(13,10))/2 for i in range(1,13))
    G=Q(176,1000)
    slope=r*(1+(0 if red else Q(223,1000)))+G
    if slope<Q(13864,10000):
        raise SystemExit(f"FAIL recovery: endpoint allowance plus chord {slope} < 1733/1250")
    loss=G*(Q(1,4)-x0)/(2*Q(18,100))
    budget=Q(31965,10**5)+r*Q(6931,10000)-loss
    if not (D>Q(31965,10**5) and budget>1 and x0*(1-x0)>Q(18,100) and
            Q(1235,1000)<r*Q(5,4)): raise SystemExit("FAIL mass")
    vs=dict(cap=1+r,cut=x0,c_at_cut=c0,log4_upper=top,log2_lower=lo(t),
            h_lower=low,unscaled_lower=D,loss_upper=loss,budget_lower=budget)
    return dict(tier="Elementary integration and rational gates",
                framework="Type I marks below 1/4, subset pinning [1/4,1/3]",
                rationals={k:dict(num=v.numerator,den=v.denominator) for k,v in vs.items()})
if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--write',action='store_true')
    cli.add_argument('--red',action='store_true')
    args=cli.parse_args()
    path=Path(__file__).with_suffix('.json')
    data=cert(args.red)
    if args.write: path.write_text(json.dumps(data,indent=2)+'\n')
    if json.loads(path.read_text())!=data: raise SystemExit('FAIL replay mismatch')
    print('PASS',len(data['rationals']),'entries, budget',data['rationals']['budget_lower'])
