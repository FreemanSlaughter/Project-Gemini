"""Rational gates for two disjoint boxes in a formal half-simplex trial."""
import sys,json
from fractions import Fraction as Q
def run(red=False):
    k=2**17
    T=4095
    c=Q(1,40*k)
    h=Q(T,T+1)
    R=Q(1,16)
    d=Q(1,2**36)
    a=Q(1,32)
    l,u=Q(2,3),Q(7,10)
    # log 2 in (l,u) by the artanh(1/3) series
    assert 2*(Q(1,3)+Q(1,3**3*3)/(1-Q(1,9)))<u
    assert 12*l==8 and 12*u/h-1<8
    mu=k*c*8
    var=k*c*c*T/h
    gap=Q(1,25)
    assert mu+gap+c*T<Q(1,4) and var/gap**2<=Q(1,80)
    U=Q(3,4)*k*c*8**2*Q(79,80)
    assert U>1+2*R
    assert a+d<=R and c*T<=R
    s=max(Q(1,4)+2*d,2*(a+d)+k*d)
    assert s<Q(26,100) and 2/(Q(1,2)-s)**2<=35
    b=Q(1,4)*a*a
    cost=35*k*R*d
    assert b-cost>Q(1,4200)
    gate=Q(1,64 if red else 32)
    assert gate*b-cost>0,'1/64 input fails this coarse cross-pair bound'
    rows=locals()
    keys='k T c h R d a mu var gap U s b cost gate'.split()
    vals={key:rows[key] for key in keys}
    vals.update(exact_gain=b-cost,threshold=cost/b,green_gain=b/32-cost,red_gain=b/64-cost)
    return dict(tier='Elementary',framework='Formal half-simplex trial. No prime-pair lower bound supplied.',
        note='--red asks for positive isolated-pair margin from 1/64 of the formal lower estimate under coarse cross charges.',
        rationals={key:dict(num=str(x.numerator),den=str(x.denominator)) for key,x in vals.items()})
if __name__=='__main__': print(json.dumps(run('--red' in sys.argv),indent=2))
