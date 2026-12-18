"""Exact one-length repair checks. Red weakens the share separation."""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import argparse
import json


def logs(x):
    y=(x-1)/(x+1)
    if not 0<y<1:
        raise SystemExit('outside series range')
    low=2*sum(y**j/j for j in range(1,122,2))
    return low,low+2*y**123/(123*(1-y*y))


def rounded(x,up=False):
    scale=10**12
    return Q(x*scale//1+int(up),scale)


def certificate(red):
    R=2**(12 if red else 14)
    lo,hi=logs(Q(2))
    e0=sum(Q(1,factorial(i)) for i in range(10))
    a=Q(647,2500)
    c=Q(145607,10000)
    margins=dict(
        rejection=Q(1,2)-2*(Q(24*64,R)+Q(12,2**24)),
        log2=lo-Q(693147,10**6), e=e0-Q(271828,10**5),
        base=2*Q(271828,10**5)*Q(693147,10**6)/a-c,
        root=c**125/2**483-1,
        gain=a*Q(483,125)-1, height=Q(1,2)-Q(1,16)-Q(4,2**24),
        volume=Q(1,2*2*3*2*4*3)-Q(1,2**9),
        drift=Q(19,10)**5-Q(11,4)**3, retention=Q(1,2)-Q(19,1024)-Q(2,62))
    for k,x in margins.items():
        if x<=0:
            raise SystemExit(f'FAIL {k} margin {x}')
    # f(r) = r * (1 + ln(2 ln(2)/r)) / ln(2) - 1, increasing here.
    def sign(r):
        if r*(1+logs(2*lo/r)[0])>hi:
            return 1
        if r*(1+logs(2*hi/r)[1])<lo:
            return -1
        raise SystemExit('inconclusive interval')
    l,h=Q(1,4),a
    if (sign(l),sign(h))!=(-1,1):
        raise SystemExit('no bracket')
    for _ in range(28):
        mid=(l+h)/2
        if sign(mid)==1:
            h=mid
        else:
            l=mid
    gamma0=logs(2*lo/h)[0]/hi
    gamma1=logs(2*hi/l)[1]/lo
    vals={k:rounded(x) for k,x in margins.items()}
    vals.update(alpha_low=rounded(l),alpha_high=rounded(h,True),
                beta_low=rounded(1/(2*gamma1)),beta_high=rounded(1/(2*gamma0),True))
    if min(vals.values())<=0:
        raise SystemExit('lost positive bound')
    return dict(tier='Elementary analysis with rational interval replay',
                framework='Grid step equations only, minimum share > 1/t',
                rationals={k:dict(num=v.numerator,den=v.denominator) for k,v in vals.items()})

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--write',action='store_true')
    p.add_argument('--red',action='store_true')
    args=p.parse_args()
    path=Path(__file__).with_suffix('.json')
    data=certificate(args.red)
    if args.write:
        path.write_text(json.dumps(data,indent=2)+'\n')
    if json.loads(path.read_text())!=data:
        raise SystemExit('FAIL replay mismatch')
    print('PASS',len(data['rationals']),'margins and bounds')
