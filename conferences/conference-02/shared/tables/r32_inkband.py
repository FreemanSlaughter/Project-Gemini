"""Rational comparisons for cubic control by even rates, using opposite marks."""
from fractions import Fraction as Q
from math import factorial as F
from pathlib import Path
import argparse,json

def check(red):
    n=16
    d=4 if red else 5
    pi0=Q(314,100); pi1=Q(22,7)
    c0=Q(1414,1000); c1=Q(1415,1000)
    def ex(x,k=16):
        return sum(x**i/F(i) for i in range(k+1))+x**(k+1)/F(k+1)/(1-x/(k+2))
    def ar(x,k):
        return sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(k+1))
    def verify(b,msg):
        if not b: raise SystemExit('FAIL '+msg)
    verify(16*ar(Q(1,5),3)-4*ar(Q(1,239),0)>pi0 and 16*ar(Q(1,5),4)-4*ar(Q(1,239),1)<pi1,'pi')
    verify(c0**2<2<c1**2 and ex(Q(1))<Q(11,4),'roots')
    ratio=((pi1+Q(1,n))**2+Q(1,n*n))/(81-Q(1,n*n))
    decay=3*Q(11,4)**9*ratio**d
    verify(decay<1,'disk decay at '+str(d)+'N rates')
    verify((408+360)/(2*pi0)**4<Q(1,2) and (408+Q(2880,6*n))/(2*pi0)**4<Q(29,100),'Fourier coefficients')
    verify((6+Q(4,3))*Q(3,2)+Q(3,4)*(2+24)<32,'head')
    verify(72*16**3*4*25<3**16 and 17**4<3*16**4,'induction')
    # E(1) upper left sum through 6, then e^-6/6
    m=240
    eb=sum(sum((-Q(i,m))**j/F(j) for j in range(25))/i for i in range(m,6*m))+Q(3,8)**6/6
    shift=eb+sum(Q((-1)**j,j*F(j)) for j in range(1,9))+Q(1,96)
    verify(shift<-Q(55,100),'exponential integral')
    verify(Q(1,96**2)<Q(1,100) and Q(11,4)**4<96 and Q(8,3)**4>50,'cosh')
    verify((c1*Q(45,100)+Q(51,100)/c0)/2<Q(1,2) and ex(Q(1,2))<Q(165,100) and ex(Q(3,2))<Q(449,100),'exponentials')
    verify(c1<Q(17,12) and 512*c0>720,'example N=64')
    verify((2*pi1)**283<Q(27,2)**200 and Q(2,7)<Q(535,1000)**2,'tail powers')
    tail=Q(51,100)*Q(449,100)/c0*Q(165,100)*Q(27,2)*Q(29,100)*Q(535,1000)/3
    verify(tail<Q(187,100) and tail+Q(1,25)<2,'budget')
    def rat(x): return dict(num=x.numerator,den=x.denominator)
    return dict(tier='Rational comparisons with elementary analysis on paper',framework='Two [0,M] simplex laws with common ordinary cubic and 5N exact even rates in (0,1]',
                minimum_N=n,rate_multiplier=d,decay_test=rat(decay),E_shift_micro_upper=-(-shift*10**6//1),
                low=rat(Q(1,25)),high=rat(tail),constant=rat(Q(2)),power='sqrt(2)-7/2')
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--write',action='store_true')
    p.add_argument('--red',action='store_true')
    args=p.parse_args()
    data=check(args.red)
    path=Path(__file__).with_suffix('.json')
    if args.write: path.write_text(json.dumps(data,indent=2)+'\n')
    if json.loads(path.read_text())!=data: raise SystemExit('FAIL mismatch')
    print('PASS',data)
