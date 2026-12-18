"""Exact scalar gates for the rough-divisor embedding and a finite isometry test."""
from fractions import Fraction as Q
from itertools import product
import json,sys
def encode(x): return {'num':str(x.numerator),'den':str(x.denominator)}
def run(red):
    eta=Q(1,10**12)
    eps=Q(1,10**6)
    def bound(d,gap):
        return (Q(1,4)+2*d*gap)/(1-2*eta/gap)
    L=bound(50,eps)
    U=Q(3992,1000)*L
    bad=Q(3992,1000)*bound(50,10*eps)
    assert U<Q(999,1000)<1<bad
    assert Q(1,2)+102*eta<1
    # Toy rough divisor list, interval lengths scaled by 1/10.
    # Product cutoff 91, deliberately allow signs and zeros from collisions.
    D=[1,7,11,13,77,91]
    phi=[1,6,10,12,60,72]
    h=[Q(1,10*p) for p in phi]
    # function constant on each box, with zero if a prime is repeated
    from math import prod,gcd
    def cell(t):
        a,b,c=(D[j] for j in t)
        if a*b*c>91 or gcd(a*b,c)>1 or gcd(a,b)>1: return 0
        return a-2*b+3*c
    def proof(j):
        # Compare discrete quadratic form with 1/sqrt(phi) contraction to
        # physical integral using rational coefficients after cancellation.
        pts=list(product(range(len(D)),repeat=3))
        def fixed(t): return t[:j]+t[j+1:]
        def vol(t): return prod(h[i] for i in fixed(t))
        direct=sum(cell(t)*cell(s)*vol(t)*h[t[j]]*h[s[j]] for t in pts for s in pts if fixed(t)==fixed(s))
        integ=sum(prod(h[q] for q in z)*sum(cell(z[:j]+(i,)+z[j:])*h[i] for i in range(len(h)))**2 for z in product(range(len(D)),repeat=2))
        assert direct==integ and direct>0
        return direct
    vals=dict(eta=eta,eps=eps,radius=L,upper=U,red_upper=bad)
    vals.update({'J'+str(j):proof(j) for j in range(3)})
    if red: assert bad<1,'tenfold interval padding loses the margin'
    return dict(tier='Elementary scalar gates',framework='Conditional CRT Hilbert space, Prop 14 and Cor 37 of Polymath8b',
                note='Toy 3-variable integration check distinct from asymptotic proof. --red increases padding tenfold.',
                rationals={k:encode(x) for k,x in vals.items()})
if __name__=='__main__': print(json.dumps(run('--red' in sys.argv),indent=2))
