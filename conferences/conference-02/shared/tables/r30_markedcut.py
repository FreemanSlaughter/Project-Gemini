"""Exact scalar replay for the five-uniform cutoff. The red run tries 152."""
import argparse
import json
from fractions import Fraction as Q
from pathlib import Path

def certificate(red):
    height = 152 if red else 160
    gate = Q(8,3)**(height//8)
    if gate <= 8192*height**2:
        raise SystemExit("FAIL: rounded exponential cannot cover 8192*x^2")
    span = Q(5,41) + Q(1,328)
    if span != Q(1,8):
        raise SystemExit("wrong support")
    transition = Q(3,20)*(8-Q(1,2))
    slope = 3*Q(2,3)/Q(3,20) - 1
    high = Q(82,height)**5
    if not (transition==Q(9,8) and Q(27,10)*transition>3 and slope>12 and high<Q(1,24)):
        raise SystemExit("majorant or tail bound failed")
    integral = Q(2*(2**4-1),4)+Q(8,24*2)
    price = 8**3*4*integral/3
    total = price*Q(8,7)*Q(4,3)
    ordinary = (2+Q(1,height))*2*2
    if not (price<5400 and total<8192 and ordinary==Q(321,40)<9):
        raise SystemExit("budget exceeded")
    rows=dict(span=span,transition=transition,slope=slope,high=high,integral=integral,
              unit_price=price,dyadic_price=total,ordinary_budget=ordinary,
              N_min=Q(height**2),exponential_lower=gate,threshold_debit=Q(8192*height**2))
    return dict(tier="Exact rational arithmetic",
                framework="Smooth cutoff of marked and ordinary subset products, M <= N",
                rationals={k:dict(num=x.numerator,den=x.denominator) for k,x in rows.items()})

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
    print('PASS',len(data['rationals']),'cutoff constants')
