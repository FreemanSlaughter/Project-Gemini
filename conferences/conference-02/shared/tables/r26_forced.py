"""R26. Force all short parts into the Charlier remainder. Replay in shared/tables."""
from fractions import Fraction as Q
from math import isqrt,comb,factorial
import sys,json
from pathlib import Path
assert __debug__
root=Path(__file__).resolve().parent
if not (root/'cb24_halfwidth.json').exists():root=root.parents[1]/'shared/tables'
book=json.loads((root/'cb24_halfwidth.json').read_text())
lo,hi=book['interval']
assert Q(561458,10**6)<=Q(lo,book['scale'])<=Q(hi,book['scale'])<=Q(561461,10**6)
def rat(x):return dict(num=x.numerator,den=x.denominator)
def up(x,y):return -(-x//y)
H=600; S=10**60; P=10**40
rho=[S]*(H+1)
su=H*S
for i in range(H+1,34*H+1):
 rho.append(up(su,i))
 su+=rho[i]-rho[i-H]
def D(i):return up(H*rho[i-H],i)
start=19*H//6
assert Q(D(32*H),S)<Q(1,10**12)
assert Q(9*59**2*63**2*D(start+16*H),S)<Q(1,10**12)
assert Q(561461,10**6)/5+Q(5,10**6)<Q(114,1000)
assert Q(561461,10**6)*2/125+Q(10,10**6)<Q(91,10000)
# q=0 main term. Average square in r after averaging density times D in z.
# z=1-t. On each t cell use its left endpoint for D, right for density.
den=10**6*315*H
# .56146*(1/5-(1-t)/63)+.000005 = (561460*(58+5*t)+1575)/(10^6*315)
def avg0():
 A=[0];B=[0]
 for i in range(18*H):
  val=D(start+i)
  A.append(A[-1]+val);B.append(B[-1]+i*val)
 sums=[0]*(16*H)
 for offset in range(H//30):
  for b in range(16*H):
   i=b+offset
   a=A[i+H]-A[i]
   t=B[i+H]-B[i]+(1-i)*a
   m=up(561460*(58*H*a+5*t)+1575*H*a,H*den)
   sums[b]+=m*m
 return [up(x,H//30) for x in sums]
m2=avg0()
prefix=[0]
for i in range(start,start+17*H):
 prefix.append(prefix[-1]+D(i))
av2=[up(prefix[i+H]-prefix[i],H)**2 for i in range(16*H)]
def run(M):
 c=125*H//M
 assert 0<c<H
 # exp(sum_{j=c}^{H-1} t^j/j), rounded up using its derivative
 F=[P]; W=[0,P]
 for j in range(1,16*H+1):
  F.append(up(W[max(0,j-c+1)]-W[max(0,j-H+1)],j))
  W.append(W[-1]+F[-1])
 ans=Q(1,10**12)
 rows=[]
 for e in [0]+list(range(2,16)):
  for d in [0,1]:
   cost=0
   for i in range((e+d)*H,16*H):
    v=i+1-(e+d)*H
    if e==0:
     a=W[v]
     if d==0:
      # high shell y_F >= b-1. If F has f parts, y_F < j/H + f/H <= j/H*(1+1/c).
      a-=W[max(0,up((i-H)*c,c+1))]
     term=Q(a,P)
    else:
     vol=Q(v**e,H**e*factorial(e)**2)
     rate=Q(5*2**e,10**6)
     term=vol*rate**2*Q(W[v],P)
    cost+=up(P*term.numerator*(m2[i] if e==0 else av2[i]),term.denominator*H*S*S)
   sq=Q(561461*comb(63,e)*cost,10**6*P)
   bd=Q(1+isqrt(10**24*sq.numerator//sq.denominator),10**12) if sq else Q(0)
   assert bd*bd>=sq
   rows.append(dict(eligible=e,low=d,squared=rat(sq),upper=rat(bd)))
   ans+=bd
 # Single optional mark. Diagonal and ordered off-diagonal tails for b = f+slack.
 diag=[0]*(16*H+1); lin=diag.copy(); off=diag.copy()
 for i in reversed(range(15*H)):
  avg=up(prefix[i+2*H]-prefix[i+H],H)
  lin[i]=lin[i+1]+avg
  off[i]=off[i+1]+avg**2
  diag[i]=diag[i+1]+(H+1)*avg**2+off[i+1]
 for d in [0,1]:
  cost=0
  for i in range(d*H,15*H):
   mass=W[i+1]-(W[max(0,up((i-H)*c,c+1))] if not d else 0)
   cost+=mass*(63*diag[i] if '--red' in sys.argv else diag[i]+lin[i]**2)
  sq=Q(561461*91**2*cost,10**14*H**3*S*S*P)
  bd=Q(1+isqrt(10**24*sq.numerator//sq.denominator),10**12)
  assert bd**2>=sq
  rows.append(dict(eligible=1,low=d,squared=rat(sq),upper=rat(bd)))
  ans+=bd
 def take(e):
  return sum(Q(t['upper']['num'],t['upper']['den']) for t in rows if e(t['eligible']))
 terms=[take(lambda j:j==0),take(lambda j:j==1),take(lambda j:j>=2),Q(1,10**12)]
 assert sum(terms)==ans
 print('M',M,'trillionths',[x*10**12//1 for x in terms],ans*10**12//1)
 return dict(minimum=rat(Q(1,M)),mesh=H,rows=rows,terms=list(map(rat,terms)),bound=rat(ans))
if __name__=='__main__':
 doc=run(1300 if '--red-1300' in sys.argv else 1200)
 doc.update(framework='Nonnegative 1+lambda P on odd permutation grids. Marked total below n/2, individual marked sizes >= n/1200. r26_forced.md',target=rat(Q(16738492,10**10)))
 assert Q(doc['bound']['num'],doc['bound']['den'])<Q(16738492,10**10),'strip price exceeds target'
 path=Path(__file__).with_suffix('.json')
 if '--generate' in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
 assert doc==json.loads(path.read_text())
