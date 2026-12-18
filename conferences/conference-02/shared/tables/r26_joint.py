"""Upper bounds on both Mobius signs together for parity times a quadratic in cycle counts.
Use --red for a loss of one unit of residual sieve level."""
import json,sys
from fractions import Fraction as Q
if not __debug__:raise RuntimeError
H=600
S=10**15
def up(n,d):return (n+d-1)//d
# rho(i/H) upper via monotone left sums
rho=[S]*(H+1)
su=S*H
for i in range(H+1,24*H+1):
    rho.append(up(su,i))
    su+=rho[i]-rho[i-H]
def D(i):
    return up(H*rho[i-H],i)
# s_min=19/6, h_min=125/2. b=h-u. Uniformly average over 1-z in [0,1].
start=19*H//6-(H if '--red' in sys.argv else 0)
prefix=[0]
for i in range(start,start+21*H):
    prefix.append(prefix[-1]+D(i))
# b>=20 gives residual >=22, integral du/u <5
I=[0]*6
total=5*D(start+20*H)
for i in reversed(range(20*H)):
    total+=up(prefix[i+H]-prefix[i],H*(125*H//2-i-1))
    if i%H==0 and i//H<len(I):I[i//H]=Q(total,S)
alpha=Q(114,1000)
# contribution with no cofactor counts / 1 count / 2 counts
atom=3*alpha*Q(D(start+20*H),S)
single=alpha*6*I[0]
pair=alpha*12*Q(21,5)*I[0]
# paired with p, with d-parts below 5, or at least 5
cross=12*(alpha*I[1]+Q(4,25)*sum(I[j]/j for j in range(1,5))+alpha*11*I[5])
bound=atom+single+pair+cross

from math import factorial
def exp_lo(x):
    return sum(x**k/factorial(k) for k in range(15))
def rat(x):
    return dict(num=x.numerator,den=x.denominator)
# .57 bounds omega for x>=2 via .57 exp(.57)>1
assert Q(57,100)*exp_lo(Q(57,100))>1
assert exp_lo(Q(21,5))>63 and exp_lo(Q(5))>63
def rnd(x):
    return Q(up(x.numerator*10**10,x.denominator),10**10)
prices=list(map(rnd,[atom,single,pair,cross]))
assert bound<=sum(prices)<Q(15,10000)<Q(16738492,10**10),'joint price failed'
print(json.dumps(dict(I=list(map(rat,I)),coefficients=[3,6,12],alpha=rat(alpha),
 components=dict(zip(['no_mark','one','two','cross'],map(rat,prices))),
 rounded_upper=rat(sum(prices)),threshold=rat(Q(16738492,10**10)),
 model='odd permutation grids, cap four, parity times a sum over marked sublists of cardinality <=2 and total <1/2, plus ordinary density'),indent=2))
