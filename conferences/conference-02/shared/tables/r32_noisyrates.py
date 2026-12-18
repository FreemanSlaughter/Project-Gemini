"""Exact scalar gates for noisy even-rate recovery of the tent and cube."""
import argparse,json
from fractions import Fraction as Q
from pathlib import Path

def check(red):
    old=json.loads(Path(__file__).with_name('r32_inkband.json').read_text())
    def q(k): return Q(old[k]['num'],old[k]['den'])
    def verify(test,what):
        if not test: raise SystemExit('FAIL '+what)
    n=16
    pi0=Q(314,100)
    r=(Q(22,7)+Q(1,n))**2
    verify(r+Q(1,n*n)<Q(103,10) and 81*9/(81-r)<11 and q('decay_test')<1,'remainder')
    base=77 if red else 78
    need=Q(103,10)*Q(11,4)**2
    verify(need<base,'rate amplification '+str(need)+' >= '+str(base))
    verify(10*n<=10*n*n,'interpolation prefactor')
    verify(4*Q(103,10)==Q(206,5) and 8/(1-Q(5,9*n))<9,'Chebyshev ratio')
    verify(Q(32,1)/(2*pi0)**2<Q(82,100) and (16+Q(56,1)/(2*pi0*n))/(2*pi0)**2<Q(42,100),'tent coefficients')
    verify(Q(9,2)+4*Q(82,100)<8 and (8*Q(3,2)+Q(26,4))/2<10,'low')
    verify(110*16**3*4*16<3**16 and 17**4<3*16**4,'exponential')
    verify(Q(18,17)**12<2 and Q(817,1000)**2>Q(2,3),'sum')
    tent=Q(51,100)*Q(449,100)/Q(1414,1000)*Q(165,100)*Q(27,2)*Q(42,100)*Q(817,1000)*9
    verify(tent+Q(1,16)<112 and q('high')+Q(1,16)<2,'tails')
    def rat(x): return dict(num=x.numerator,den=x.denominator)
    return dict(tier='Rational comparisons, complex and Fourier analysis on paper',framework='Full simplex densities in [0,M], 5N distinct normalized even rates and the corresponding ordinary response',
                minimum_N=n,head=rat(Q(1,16)),tent_tail=rat(tent),cubic_tail=rat(q('high')),
                disk=rat(r),base_test=rat(need),equispaced_base=base,chebyshev_base=rat(Q(206,5)),ratio_bound=9,tent_constant=112,cubic_constant=2)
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
