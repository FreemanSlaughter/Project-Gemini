"""Replay finite two-width response and balanced-sign checks, without floats."""
from fractions import Fraction as Q
from math import comb, factorial
import argparse
import json
from pathlib import Path

def series(u,n):
    return sum((-1)**j*u**(2*j+1)/((2*j+1)*factorial(j)) for j in range(n+1))

def certificate(red):
    lo,hi=Q(11,10),Q(29,25)
    if not lo**2*Q(22,7)<4<3*hi**2:
        raise SystemExit("pi bounds")
    a=1-lo*series(Q(1,4),1)
    b=1-hi*series(Q(1,2),4)
    c=1-lo*series(Q(1),5)
    if not (a<Q(74,100) and b>Q(46,100) and c<Q(18,100)):
        raise SystemExit("series enclosure")
    # Repeated widths have exactly identical rows, even before enclosure.
    det=Q(0) if red else (Q(46,100)**2-Q(74,100)*Q(18,100))/2
    if det<=Q(1,32):
        raise SystemExit("FAIL: no two-width determinant margin")
    counts=[]
    for h in range(1,33):
        balanced=comb(2*h,h)
        signed=sum((-1)**j*comb(2*h,j) for j in range(2*h+1) if 2*h-2*j==0)
        if signed!=(-1)**h*balanced or balanced<2*h:
            raise SystemExit("balanced count")
        counts.append(dict(h=h,balanced=balanced,signed=signed))
    data=dict(a_upper=a,b_lower=b,c_upper=c,det_lower=det)
    return dict(tier="Exact rational arithmetic",framework="Two limiting Gaussian center responses, widths in ratio 1 to 2",
                rationals={k:dict(num=v.numerator,den=v.denominator) for k,v in data.items()},
                counts=counts)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--red',action='store_true')
    parser.add_argument('--write',action='store_true')
    args=parser.parse_args()
    result=certificate(args.red)
    path=Path(__file__).with_suffix('.json')
    if args.write:
        path.write_text(json.dumps(result,indent=2)+'\n')
    if result!=json.loads(path.read_text()):
        raise SystemExit("certificate mismatch")
    print("PASS",len(result["counts"]),"balanced counts",result["rationals"]["det_lower"])
