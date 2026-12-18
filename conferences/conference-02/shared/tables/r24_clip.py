"""Exact scalar checks for nonnegative line weights. No prime theorem or operator asserted by this replay."""
from fractions import Fraction as Q
import sys,json
def log_bounds(x):
    t=(Q(x)-1)/(x+1)
    assert 0<=t<1
    v=sum(2*t**i/i for i in range(1,161,2))
    return v,v+2*t**161/(161*(1-t*t))
def test(red):
    A=Q(3197,1000)
    beta=Q(995,1000)
    t1,t2=Q(146,100),Q(2,100)
    w1,w2=1+t1-t2,1+t2-t1
    assert t1+t2<Q(3,2) and t2<Q(1,2)<t1 and w1>2 and w2<0
    assert w1*log_bounds(Q(5,2))[0]>2*log_bounds(3)[1]
    if red: assert w1<=2, 'dropping inactive coordinates exceeds the claimed pointwise budget'
    assert Q(21,20)*log_bounds(21)[1]<A
    assert 2*A**2/(2*A-1)<Q(38,10)
    logcap=Q(793,1000)
    assert log_bounds((A-1)/beta)[1]<logcap
    U=A-1+logcap
    assert U==1+2*beta==Q(299,100)
    assert 2+2*beta==Q(399,100)
    eta=Q(1,10**12)
    eps=Q(1,10**6)
    L=(Q(1,4)+42*eps)/(1-2*eta/eps)
    assert Q(399,100)*L<Q(999,1000)
    assert Q(1,2)+44*eta<1
    D=dict(A=A,beta=beta,t1=t1,t2=t2,w1=w1,w2=w2,logcap=logcap,U=U,L=L)
    return dict(tier='Elementary',framework='Enlarged simplex cut-line Cauchy bound, dimensions 2 through 21',
        note='Red control drops inactive negative term at k=2, epsilon=1/2. Tests proof step only.',
        rationals={k:dict(num=str(v.numerator),den=str(v.denominator)) for k,v in D.items()})
if __name__=='__main__': print(json.dumps(test('--red' in sys.argv),indent=2))
