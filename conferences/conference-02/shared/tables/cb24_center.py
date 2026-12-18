"""Center 027 at the ordinary rough count. Adapted from Echo's cb24_markstrip.py."""
from fractions import Fraction as Q
from math import ceil, factorial
import sys,json
def rat(v):return dict(num=v.numerator,den=v.denominator)
H=10000
S=10**15
u=[S]*(H+1)
su=S*H
for i in range(H+1,10*H+1):
    u.append((su+i-1)//i)
    su+=u[i]-u[i-H]
# wlo,whi enclose H*S*x*omega(x); omega is positive and <=1
D=300000
a=[0]*D;b=[0]*D
wlo=whi=D*S
lo=[S]*10000;hi=[0]*10000
for i in range(D,10*D):
    k=i%D
    nl=wlo+(a[k] if i>=2*D else 0)
    nh=whi+(b[k] if i>=2*D else 0)
    a[k]=wlo//(i+1)
    b[k]=(nh+i-1)//i
    j=i//(D//1000)
    lo[j]=min(lo[j],a[k]);hi[j]=max(hi[j],b[k])
    wlo,whi=nl,nh
L=min(lo[9000:]);U=max(hi[9000:])
assert U<Q(562,1000)*S
lo.extend([L]*1000);hi.extend([U]*1000)
def row(t):
    start=Q(t,30)
    top=Q(7*t,15)
    assert top-6-Q(t,15)>10 and t-top>10
    def cost(s,center=True):
        j=(s-1)*H
        r=Q(u[j.numerator//j.denominator],S)/s
        if not center:return 2*t*r
        i=int(s*1000)
        err=Q(max(U-min(lo[i:i+2]),max(hi[i:i+2])-L),S)
        return t*min(2*r,r+err)
    charges=[]
    for j in range(6000):
        s=start+Q(j,1000)
        low=top-Q(j+1,1000)
        weight=Q(562,1000)*(1-2*low/t+2*(Q(t,15)-1)/t)
        charges.append(cost(s)*weight/1000)
    tail=(top-6)*cost(start+6,False)
    net=sum(charges)+tail
    def up(x): return rat(Q(ceil(x*10**12),10**12))
    return dict(t=t,first6000=up(sum(charges)),tail=up(tail),total=up(net)),net
rows=[]
for t in (125,126,127,128,129,130):
    d,v=row(t)
    print(t,float(v),file=sys.stderr)
    rows.append(d)
    if t==127: assert v<Q(37516,10**6)
    if t==126:
        assert v>Q(40494,10**6)
        if "--red" in sys.argv:assert v<Q(40236372,10**9),"126 misses the allowance"
print(json.dumps(dict(red='--red asks this upper price to pass at 126',tier='finite rational checks',framework='CB24 027 with ordinary rough count centered at omega(t-v)',mesh=H,scale=S,buchstab_mesh=D,interval=[L,U],rows=rows),indent=1))
