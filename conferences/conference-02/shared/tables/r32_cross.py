"""Rational price checks for a fully saturated four-box exchange."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from pathlib import Path
import json

def check(red):
    w=Q(1,1000)
    R=range(2)
    b=Q(340,1000)
    s=Q(161,1000)
    x=Q(50,1000)
    u=Q(30,1000)
    h=Q(20,1000) if not red else Q(65,1000)
    gain=24*u*h*(s-2*(x+w)-h)
    if gain<=0: raise SystemExit(f'FAIL signed exchange gain {gain} <= 0')
    boxes=[]
    for i in R:
        for j in R:
            a=b+i*u
            t=x+j*h
            c=1-s-a
            y=s-t
            if not (Q(1,3)<a and a+w<Q(39,100) and Q(45,100)<c-2*w and c<Q(1,2)
                    and Q(1,2)-(c-2*w)<t and t+w<y-w and y+w<Q(1,2)-(a+w)):
                raise SystemExit('FAIL support')
            boxes.append((a,t,y))
    def disjoint(intervals):
        spans=sorted(intervals)
        return all(r<l for (_,r),(l,_) in zip(spans,spans[1:]))
    if not disjoint([(b+i*u,b+i*u+w) for i in R]) or not disjoint(
        [(x+j*h,x+j*h+w) for j in R]+[(s-x-j*h-w,s-x-j*h+w) for j in R]):
        raise SystemExit('FAIL overlaps')
    low=Q(34,100)*Q(45,100)*Q(5,100)*Q(8,100)
    high=Q(38,100)*Q(1,2)*Q(8,100)*Q(12,100)
    if not all(Q(34,100)<=a<a+w<Q(38,100) and Q(5,100)<=t<t+w<Q(8,100)
               and Q(8,100)<y-w<y+w<Q(12,100) for a,t,y in boxes):
        raise SystemExit('FAIL coarse bounds')
    f=5000
    pair=4*f*w*w/4
    bx=1-Q(528,20)*Q(38,100)*Q(12,100)*Q(61,100)
    xy=1-528*(Q(39,100)-Q(1,3))*Q(8,100)*Q(12,100)
    if not (3/low<f and high*1000<4 and high*528<3
            and pair<min(Q(1)-Q(187,300),4-Q(72,25))
            and f*w/27<bx and f*w/27<1 and 2*f*w/27<xy and 2*f*w/27<1):
        raise SystemExit('FAIL capacities')
    decrease=1000*w**3*gain
    if not decrease>Q(5,10**10): raise SystemExit('FAIL improvement')
    def rat(v): return dict(num=v.numerator,den=v.denominator)
    vals=dict(b=b,s=s,x=x,w=w,u=u,h=h,min_product=low,max_product=high,
              pair_error=pair,big_small_baseline=bx,small_small_baseline=xy,
              big_small_error=f*w/27,small_small_error=2*f*w/27,
              point_gain=gain,decrease=decrease)
    return dict(tier='Rational support and price checks',framework='cb31_four baseline, full half-level marks and [1/4,1/3] pinning at cap four',values={k:rat(v) for k,v in vals.items()})
if __name__=='__main__':
    p=ArgumentParser()
    p.add_argument('--write',action='store_true')
    p.add_argument('--red',action='store_true')
    args=p.parse_args()
    data=check(args.red)
    path=Path(__file__).with_suffix('.json')
    if args.write: path.write_text(json.dumps(data,indent=2)+'\n')
    if json.loads(path.read_text())!=data: raise SystemExit('FAIL replay mismatch')
    print('PASS',data['values']['decrease'])
