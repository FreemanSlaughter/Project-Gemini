"""Wave 2B. Use alongside r24_middle.py. Charge slopes use convex interpolation of the two published strip prices at t=125."""
import json,sys
if not __debug__:raise RuntimeError("enable assertions")
from r24_middle import Q,prod,ceil,det,bisect,shapes,tri,combinations,factorial
from collections import defaultdict
neg=A0=A1=L=U=Q(0)
changes=defaultdict(lambda:Q(0))
slope=Q(0)
for k in range(3,15):
 for V,F,_ in shapes(k,15):
    A=list(map(sum,zip(*V)))
    K=[0]*k
    g=0
    for j in range(k+1):
        for J in combinations(range(k),j):
            if 15*sum(A[i] for i in J)<7*sum(A):
                g+=(-1)**j
                for i in J:K[i]+=(-1)**j
    for T in tri(V,F,k):
        for P in bisect(T,{4:11,5:8,6:3}.get(k,0)):
            H=[Q(sum(v)**k,prod(v)) for v in P]
            vol=Q(det(P),prod(sum(v) for v in P)*factorial(k-1))
            avg=[sum(Q(x,sum(v)) for x,v in zip(col,P)) for col in zip(*P)]
            for v,h in zip(P,H):
                x=Q(sum(a*b for a,b in zip(v,K)),sum(v))
                b=2*x-g
                a=Q(20,9)*x-g-Q(2,27)*sum(K)
                l=vol/k*(k+1)**k/prod(z+Q(y,sum(v)) for y,z in zip(v,avg))
                u=vol*(sum(H)+h)/(k*(k+1))
                assert 0<=l<=u
                assert k%2==0 or b==0
                neg+=u*max(0,-b)
                L+=min(b*l,b*u);U+=max(b*l,b*u)
                A0+=u*max(b,-3*b)
                A1+=u*max(a,-3*a)
                slope+=u*(a-b)*(1 if b>0 or (b==0 and a>0) else -3)
                if a*b<0: changes[b/(b-a)]+=u*4*abs(a-b)
# Endpoint strip prices in cb24_halfwidth and r25_affine, with the semiprime term kept in the target.
strip0=Q(43262970242,10**12)
strip1=Q(57624152,10**9)
assert A1==A0+slope+sum(w*(1-t) for t,w in changes.items())
last=slope+sum(changes.values())+strip1-strip0
assert last<Q(-42,10000)
def saving(x):
    return (A1-A0-slope)*x-sum(max(0,x-t)*v for t,v in changes.items())
z,j=max((saving(x),x) for x in changes)
assert j==Q(9,19) and Q(26586,10**8)<z<Q(26587,10**8)
assert Q(98820,10**6)<L<=U<Q(99062,10**6)
def rat(x):return dict(num=x.numerator,den=x.denominator)
def interval(x):return [rat(Q(a,10**12)) for a in (x*10**12//1,ceil(x*10**12))]
if '--red' in sys.argv:assert last>=0,"a convex charge with negative final slope cannot have an interior minimum"
print(json.dumps(dict(depths={'4':11,'5':8,'6':3,'other':0},scope='ordered free simplex; two endpoint price bounds interpolated; Selberg signed free integral uses vertex-weighted Jensen below and chord above',breaks=len(changes),max_saving_at=rat(j),bounds={k:interval(x) for k,x in dict(saving=z,left_derivative_at_one=last,signed_lower=L,signed_upper=U,negative_charge_upper=neg,price0=A0,price1=A1).items()}),indent=1))
