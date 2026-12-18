"""Exact interval prices for the cap-four saturated exchange."""
from fractions import Fraction as Q
from pathlib import Path
import argparse,json

def check(red):
    d=Q(1,20000)
    w=d/10
    u,h=d,2*d
    a=Q(2,5)
    s=Q(1,5)-11*d
    x=Q(1,10)-8*d
    y=s-x
    t0=10*d
    n=5 if red else 7
    tm=t0*2**n
    if not Q(3)*2/n<1: raise SystemExit(f'FAIL auxiliary removal envelope 6/{n} >= 1')
    def disjoint(L):
        L=sorted(L)
        return all(i[1]<j[0] for i,j in zip(L,L[1:]))
    B=[(a+i*u,a+i*u+w) for i in range(2)]
    Z=[(x+j*h,x+j*h+w) for j in range(2)]+[(y-j*h-w,y-j*h+w) for j in range(2)]
    if not disjoint(B+Z): raise SystemExit('FAIL target overlap')
    for b0,b1 in B:
        c0,c1=1-b1-s-w,1-b0-s
        if not a<=b0<b1<c0<c1<Q(41,100): raise SystemExit('FAIL large order')
        for z0,z1 in Z:
            if not (tm<Q(99,1000)<z0<z1<Q(1,10) and 0<Q(1,2)-b1-z1<Q(1,2)-b0-z0<t0):
                raise SystemExit('FAIL pair')
            if not (Q(41,100)<1-b1-z1-tm<1-b0-z0-t0<Q(1,2)):
                raise SystemExit('FAIL auxiliary order')
    if not (2*Q(1,10)<Q(1,4) and s+w<Q(1,4)): raise SystemExit('FAIL small sums')
    p0=a*a*Q(99,1000)**2
    p1=Q(41,100)**2*Q(1,10)**2
    f,g=Q(5000),Q(50000)
    if not (3/p0<f and p1*1000<4): raise SystemExit('FAIL main density')
    f3=3/(a*Q(99,1000)*Q(1,2))
    if not f3/(n*t0)<g: raise SystemExit('FAIL auxiliary weight')
    mainG=4*3*f*w/27
    auxG=8*2*g*(2*w)/27
    sem=4*4*f*w*w/4+8*4*g*2*w*tm/4
    if not (mainG<1 and auxG<1 and Q(81,25)+sem<4): raise SystemExit('FAIL bystanders')
    gain=24*u*h*(s-2*(x+w)-h)*1000*w**3
    if not gain>Q(2,10**24): raise SystemExit('FAIL strict gain')
    vals=dict(step=d,width=w,b=a,s=s,x=x,u=u,h=h,tmin=t0,tmax=tm,
              outer_product_lower=p0,outer_product_upper=p1,aux_density=Q(6,n),
              aux_integral=f3,main_triple=mainG,aux_triple=auxG,
              pair_error=sem,gain_lower=gain)
    return dict(tier='Exact rational support and budget checks',
                framework='Half-level marked sublists and [1/4,1/3] pinning at cap four, r31_halftriangle baseline',
                dyadic_bins=n,values={k:dict(num=v.numerator,den=v.denominator) for k,v in vals.items()})
if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--write',action='store_true')
    parser.add_argument('--red',action='store_true')
    args=parser.parse_args()
    path=Path(__file__).with_suffix('.json')
    data=check(args.red)
    if args.write: path.write_text(json.dumps(data,indent=2)+'\n')
    if json.loads(path.read_text())!=data: raise SystemExit('FAIL data mismatch')
    print('PASS',data['values']['gain_lower'])
