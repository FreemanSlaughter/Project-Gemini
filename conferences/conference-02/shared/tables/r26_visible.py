"""All interactions on cycles >= n/126. --red loses cancellation of assigned d-parts."""
import json,sys
from math import comb,isqrt,factorial
from fractions import Fraction as Q
from pathlib import Path
if not __debug__:raise RuntimeError
def rat(x):return dict(num=x.numerator,den=x.denominator)
def up(n,d):return (n+d-1)//d
H=120
S=10**55
P=10**28
# reproduce the Buchstab interval input from the shared table
book=json.loads((Path(__file__).with_name('cb24_halfwidth.json') if Path(__file__).with_name('cb24_halfwidth.json').exists() else Path('../../shared/tables/cb24_halfwidth.json')).read_text())
lo,hi=book['interval']
assert Q(561458,10**6)<=Q(lo,book['scale'])<=Q(hi,book['scale'])<=Q(561461,10**6)
# upper D = rho(w-1)/w
rho=[S]*(H+1)
su=S*H
for i in range(H+1,34*H+1):
    rho.append(up(su,i))
    su+=rho[i]-rho[i-H]
def D(i):return up(H*rho[i-H],i)
start=19*H//6
prefix=[0]
for i in range(start,start+17*H):
    prefix.append(prefix[-1]+D(i))
assert Q(D(32*H),S)<Q(1,10**12)
assert Q(3*3*59**2*63**2*D(start+16*H),S)<Q(1,10**12)
assert Q(561461,10**6)/5+Q(5,10**6)<Q(114,1000)
assert Q(561461,10**6)*2/125+Q(10,10**6)*Q(100,99)<Q(1,100)
assert Q(125,126)>Q(99,100) and Q(1,125)<Q(1,100)
red='--red' in sys.argv
rows=[]
for q in range(17):
  for d in [0,1]:
    total=0
    for i in range(16*H):
        # b in [i/H,(i+1)/H]. d=1 uses total at most h-1.
        excess=100*(i+1-d*H)-99*H*q
        if excess<=0:continue
        V=Q(excess**q,(99*H)**q*factorial(q)**2)
        if q==0:A=Q(114,1000)**2
        else:
            rate=Q(2**(q-1)*(i+1),100*H) if not red else 2**q*Q(114,1000)
            A=V*rate**2+min(V,Q(1,100**q*factorial(q)))*Q(114,1000)**2
        avg=up(prefix[i+H]-prefix[i],H)
        total+=up(P*A.numerator*avg**2,A.denominator*H*S*S)
    norm2=Q(total*57*comb(63,q),100*P)
    bound=Q(1+isqrt(10**24*norm2.numerator//norm2.denominator),10**12) if total else Q(0)
    assert norm2<=bound**2
    rows.append(dict(q=q,low_extra=d,norm2=rat(norm2),upper=rat(bound)))
sums=[sum(Q(x['upper']['num'],x['upper']['den']) for x in rows if x['q']==j) for j in range(17)]
ans=sum(sums)+Q(1,10**12)
assert ans<Q(16,10000)<Q(16738492,10**10),'strip gate'
print(json.dumps(dict(scope='All interactions on cycles >= n/126, below half total, fixed cap',H=H,
      by_order=list(map(rat,sums)),upper=rat(ans),rows=rows),indent=2))
