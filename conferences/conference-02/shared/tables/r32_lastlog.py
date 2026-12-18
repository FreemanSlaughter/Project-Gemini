"""Exact arithmetic gates for the paired rectangles and moment correction."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import argparse,json

def check(red):
    def verify(ok, msg):
        if not ok: raise SystemExit('FAIL '+msg)
    def rat(x): return dict(num=x.numerator,den=x.denominator)
    a=Q(1,256)
    scale=Q(1,512)
    jac=Q(3,32)
    for j,i,h,l in product((1,2),(-1,1),(-1,1),(2,3)):
        # D=B/2+p*v and F=B/2+q*v. s=B/2+l*v.
        p=Q(j,2)+Q(i,8)
        q=-Q(j,2)+Q(h,8)
        verify((p-q)/8>=jac and Q(3,8)<=(p-q)/2<=Q(9,8),'density and gap')
        verify(4+q>0 and p<l and Q(1,8)+(l+p)*a<Q(1,3),'large')
        verify(Q(1,16)+l*a<Q(1,4) and 1<(l-q)/2<3 and 0<l+q<8,'small')
    quad=scale*8*3/(4*jac)
    triple=scale*8*(Q(9)+Q(24))
    verify(quad<1 and triple<1 and 8*Q(9,8)/(4*jac)==24,'pushforward')
    ratio=(Q(9,4)*a)**2/4
    verify(ratio<Q(1,1000),'moment ratio')
    e=Q(11,4)
    row=e**2/(1-6*e**2/1000)
    verify(row<9,'row')
    n=64
    verify(Q(9,2*n)**n*10000<1 and (2*n+1)**2-16>n**2,'cofactor')
    # Severing the equal sum B lets a fourth order term through.
    b=Q(1,16)
    v=a/2
    second=b+v if red else b
    c4=((b*b-v*v)-(second**2-4*v*v))*v*v/256
    verify(c4==3*v**4/256,'outer scale leaked into the quartic '+str(c4))
    return dict(tier='Elementary analysis and rational comparisons',
                framework='Bounded changes through four, half-level marks, pinned example',
                density_four=rat(quad),density_three=rat(triple),jacobian=rat(jac),
                coefficient_ratio=rat(ratio),row_budget=rat(row),quartic=rat(c4),
                minimum_n=n)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--red',action='store_true')
    p.add_argument('--write',action='store_true')
    args=p.parse_args()
    data=check(args.red)
    path=Path(__file__).with_suffix('.json')
    if args.write:path.write_text(json.dumps(data,indent=2)+'\n')
    if json.loads(path.read_text())!=data: raise SystemExit('FAIL mismatch')
    print('PASS',data)
