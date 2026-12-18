"""CB24 027 x 030. Upper Buchstab intervals and signed marks. Dickman recurrence from Lacuna cb24_strip.py."""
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
# Over a whole mesh interval use its right endpoint for the numerator,
# left endpoint for the denominator in the Buchstab integral equation.
a=[0]*H
acc=S*H
for j in range(H,5*H):
    if j>=2*H:acc+=a[j-H]
    a.append((acc+j-1)//j)
B=Q(56155,100000)
maximum=Q(max(a[4*H:]),S)
assert maximum<B
assert Q(2,factorial(29))<Q(1,10**12)
def row(t):
    start=Q(t,30)
    top=Q(7*t,15)
    assert top-6-Q(t,15)>30
    def cost(s):
        j=(s-1)*H
        return 2*t*Q(u[j.numerator//j.denominator],S)/s
    charges=[]
    for j in range(6000):
        s=start+Q(j,1000)
        low=top-Q(j+1,1000)
        weight=B*(1-2*low/t+2*(Q(t,15)-1)/t)
        charges.append(cost(s)*(weight+Q(1,10**12))/2000)
    tail=(top-6)*cost(start+6)
    net=sum(charges)+tail
    def up(x): return rat(Q(ceil(x*10**12),10**12))
    return dict(t=t,first6000=up(sum(charges)),tail=up(tail),total=up(net)),net

rows=[]
allowance=Q(900236372,10**9)-Q(86,100)
for t in (125,126,127,129):
    rowdata,v=row(t)
    rows.append(rowdata)
    if t==125:
        assert v>allowance
        if '--red' in sys.argv:assert v<allowance,'125 exceeds allowance'
    else:assert v<allowance
    if t==126:assert v<Q(40094,10**6)
print(json.dumps(dict(tier='finite rational checks',framework='CB24 signed roughness with 6000 slices. Fees rounded up to trillionths.',mesh=H,scale=S,B=rat(B),maximum=rat(maximum),allowance=rat(allowance),rows=rows,red='--red asks same allowance at 125'),indent=1))
