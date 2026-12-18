"""Uses r24_middle.py in the same directory. Exact upper bound on the first frequency."""
from r24_middle import *
import json,sys
def coefficients(V,k):
    A=list(map(sum,zip(*V)));K=[0]*k;g=0
    for h in range(k+1):
        for J in combinations(range(k),h):
            lo=15*sum(A[i] for i in J)<7*sum(A)
            for v in V:
                n=15*sum(v[i] for i in J)
                assert n<=7*sum(v) if lo else n>=8*sum(v)
            if lo:
                g+=(-1)**h
                for i in J:K[i]+=(-1)**h
    assert g==0
    return K
def upper(S,K):
    # x*(1-x) increasing. positive and negative coefficients enclosed separately
    lo=hi=0
    for i,j in enumerate(K):
        if j:
            x=[Q(v[i],sum(v)) for v in S]
            a,b=min(x),max(x)
            l,h=Q(11,5)*a*(1-a),Q(5,2)*b*(1-b)
            lo+=min(j*l,j*h);hi+=max(j*l,j*h)
    return max(0,-3*lo,hi)*price(S,15,-1,1)
cost={}
for k in range(4,15,2):
    cost[k]=Q(0)
    for V,F,_ in shapes(k,15):
        K=coefficients(V,k)
        for T in tri(V,F,k):
            cost[k]+=sum(upper(S,K) for S in bisect(T,8 if k==4 else 3 if k==6 else 0))
    print(k,float(cost[k]),file=sys.stderr)
odd=Q(44,75)-(Q(5,4)-Q(44,75))*Q(76,1000)
tiny=Q(5,2)*(Q(1,15))
rest4=3*Q(11,7)**4/144
rest6=3*Q(11,7)**6/(factorial(6)*factorial(5))*Q(100,99)
gap=odd-tiny-rest4-rest6-sum(cost.values())
print('gap',float(gap),file=sys.stderr)
assert Q(314,100)**2/4*(1-Q(22,7)**2/96)>Q(11,5)
assert Q(11,7)**2<Q(5,2)
assert Q(5,2)/(8*7*7*6)<Q(1,100)
assert sum(cost.values())<Q(19185,100000)
assert gap>Q(1,20)
if '--red' in sys.argv:assert gap>Q(3,50),'outward estimate misses 0.06'
data={str(k):rat(x) for k,x in cost.items()}
data.update({n:rat(x) for n,x in [('odd',odd),('tiny',tiny),('rest4',rest4),('rest6',rest6),('gap',gap)]})
print(json.dumps(dict(tier='Exact rational gate',framework='Bounded length continuum, Type I through 7/15, middle fifteenth pointwise, relative cap four, zero prime density. Uses 029 odd upper 1.076.',rationals=data,red='--red requires gap > 3/50'),indent=1))
