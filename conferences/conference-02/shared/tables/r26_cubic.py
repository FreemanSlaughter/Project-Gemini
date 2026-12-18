"""Upper bounds on both Mobius signs together for parity times a cubic in cycle counts.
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
# I prices for 0,1,2 marked cofactor cycles, and mixed cubic terms
atom=1*alpha*Q(D(start+20*H),S)
single=alpha*2*I[0]
pair=alpha*4*Q(21,5)*I[0]
mix=alpha*I[1]+Q(4,25)*sum(I[j]/j for j in range(1,5))+alpha*11*I[5]
cross=(4+8*Q(21,5))*mix
assert Q(57,100)*(Q(1,5)+Q(12,125))<Q(17,100)
assert Q(17,100)*(Q(11,10)+Q(11,10)**2/2)<Q(3,10)
twooutside=8*(Q(3,10)*I[2]+alpha*1770*I[4])
# top-order Cauchy with joint Charlier norm
def avgD(i):
    return up(prefix[i+H]-prefix[i],H)
L=5*D(start+20*H)**2
for i in range(20*H):
    L+=up(avgD(i)**2,125*H//2-i-1)
energy=alpha**2*Q(21,5)**2/2*Q(L,S*S)
triple=Q(64,100000)
assert energy<triple**2, 'Cauchy budget exceeded'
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
assert exp_lo(Q(11,10))>3
prices=list(map(rnd,[atom,single,pair,cross,twooutside,triple]))
assert sum(prices)<Q(14,10000)<Q(16738492,10**10),'joint price failed'
print(json.dumps(dict(I=list(map(rat,I)),coefficients=[2,4,8],alpha=rat(alpha),energy=rat(energy),
 components=dict(zip(['no_mark','one','two','one_outside','two_outside','three'],map(rat,prices))),
 rounded_upper=rat(sum(prices)),threshold=rat(Q(16738492,10**10)),
 model='odd permutation grids, fixed cap, parity times a sum over marked sublists of cardinality <=3 and total <1/2, plus ordinary density'),indent=2))
