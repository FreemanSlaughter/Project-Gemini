"""CB24 021 with the missing marks retained. Dickman recurrence from Lacuna cb24_strip.py."""
from fractions import Fraction as Q
from math import ceil, factorial
import sys,json
def rat(v):return dict(num=v.numerator,den=v.denominator)
H=10000
S=10**15
u=[S]*(H+1)
l=u[:]
su=sl=S*H
for i in range(H+1,10*H+1):
    # i*rho_i = H * integral on preceding unit interval.
    u.append((su+i-1)//i)
    l.append((sl-l[i-H])//(i-1))
    su+=u[i]-u[i-H]
    sl+=l[i]-l[i-H]
    assert 0<=l[i]<=u[i]<=u[i-1]
def row(t):
    start=Q(t,30)
    top=Q(7*t,15)
    assert top-6-Q(t,15)>2
    def cost(s):
        j=(s-1)*H
        return 2*t*Q(u[j.numerator//j.denominator],S)/s
    charges=[]
    for j in range(6000):
        s=start+Q(j,1000)
        low=top-Q(j+1,1000)
        weight=Q(568,1000)*(1-2*low/t+2*(Q(t,15)-1)/t)
        charges.append(cost(s)*weight/1000)
    tail=(top-6)*cost(start+6)
    net=sum(charges)+tail
    def up(x): return rat(Q(ceil(x*10**12),10**12))
    return dict(t=t,first6000=up(sum(charges)),tail=up(tail),total=up(net)),net
B=Q(568,1000)
expcheck=B*sum(B**i/factorial(i) for i in range(7))
assert expcheck>1
rows=[]
for t in (134,135,136):
    rowdata,v=row(t)
    rows.append(rowdata)
    if t==134:
        assert v>Q(43,1000)
        if '--red' in sys.argv:assert v<Q(40236372,10**9),'134 exceeds the allowance'
    if t==135:assert v<Q(40121,10**6)
    if t==136:assert v<Q(37030,10**6)
print(json.dumps(dict(tier='finite rational checks',framework='CB24 021 with Buchstab bound on the marked reciprocal density. Rows rounded upward to trillionths.',mesh=H,scale=S,expcheck=rat(expcheck),B=rat(B),rows=rows,red='--red asks for same threshold at 134'),indent=1))
