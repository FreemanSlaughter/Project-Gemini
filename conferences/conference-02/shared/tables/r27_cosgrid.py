"""Rational interpolation weights for the limiting parity-rounded Chebyshev grid."""
from fractions import Fraction as Q
from math import prod, factorial
from pathlib import Path
import sys,json
assert __debug__
def frac(q):return dict(num=q.numerator,den=q.denominator)
def up(q):return Q(-((-q*10**12)//1),10**12)
def nodes(L,J):
    return [1+i%2+2*((L*i*i+1-i%2)//2) for i in range(J+1)]
def run(L,a):
    K,J=256,640
    T=nodes(L,J)
    assert all(t%2==(i+1)%2 and 0<=t-L*i*i<=2 for i,t in enumerate(T))
    assert all(x<y for x,y in zip(T,T[1:]))
    # Include the odd-indexed absolute weights only.
    num=prod(T)
    U=[]
    for i in range(1,K+1,2):
        x=T[i]
        w=Q(num//x,prod(abs(x-t) for t in T if t!=x))
        norm=Q(factorial(J-i)*factorial(J+i),factorial(J)**2)
        U.append(up(w*norm))
    r=Q(J,J**2-K**2)
    head=sum(U)/(1-r)
    # sum_{i>K, odd} 1/i² <= 1/(2*(K-1)).
    tail=Q(16,3*2*(K-1))
    cost=2+2*(head+tail)
    print('L',L,'upper in millionths',up(cost)*10**6//1+1)
    if L==2:
        lower=2+2*(sum(U)-len(U)*Q(1,10**12))*(1-r)
        print('L=2 lower in millionths',lower*10**6//1)
        assert lower>Q(591,100)
        if '--red' in sys.argv:assert lower<Q(591,100),'even a partial lower bound crosses the budget'
        return frac(lower)
    assert cost<Q(591,100), 'weight budget exceeded'
    assert (L-2)*(K*2)>=2 and (L-2)*(J**2-K**2)>=2
    assert 4*L*a<Q(314,100)**2
    return dict(L=frac(L),a=frac(a),K=K,J=J,odd_weights_up=[frac(w) for w in U],
                head=frac(head),tail=frac(tail),cost=frac(cost))
def check(k):
    T=nodes(Q(51,25),k)
    if '--red-parity' in sys.argv:T[-1]+=1
    W=[Q(prod(T)//t,prod(u-t for u in T if u!=t)) for t in T]
    assert all(w*(-1)**(t+1)>0 for w,t in zip(W,T)), 'wrong sign'
    for d in range(k+1):assert sum(w*t**d for w,t in zip(W,T))==int(d==0)
for k in range(1,20):check(k)
redlower=run(Q(2),Q(6,5))
tests=[run(Q(103,50),Q(119,100)),run(Q(51,25),Q(6,5))]
assert Q(118,100)**4*960<6**4*Q(6,5)**2
doc=dict(scope='Endpoint estimates for parity interpolation. See r27_cosgrid.md for proof and analytic hypotheses.',tests=tests,redlower=redlower,
         multiplicity=frac(Q(1,25)),support=frac(Q(118,100)))
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(path.read_text())==doc
print('PASS')
