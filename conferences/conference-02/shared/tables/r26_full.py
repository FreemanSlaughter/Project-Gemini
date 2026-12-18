"""C126 projection with cutoff beta in units n/126, all orders. --red reduces beta."""
import json,sys
from math import comb,isqrt,factorial
from fractions import Fraction as Q
from pathlib import Path
if not __debug__:raise RuntimeError
def rat(x):return dict(num=x.numerator,den=x.denominator)
def up(n,d):return (n+d-1)//d
H=300
S=10**55
P=10**50
rho=[S]*(H+1)
su=S*H
for i in range(H+1,45*H+1):
    rho.append(up(su,i))
    su+=rho[i]-rho[i-H]
def D(i):return up(H*rho[i-H],i)
start=21*H//5
prefix=[0]
for i in range(start,start+36*H):
    prefix.append(prefix[-1]+D(i))
# for b>=16 or v<=58.8-16 use uncentered bound
tail=Q(126*59**3*63**2*D(start+16*H),S)
assert tail<Q(1,10**12)
beta=Q(1,64) if '--red' not in sys.argv else Q(1,72)
def upper(b):
    # unrestricted reciprocal volume of tiny unmarked sublist, plus cardinality zero atom
    t=b/beta
    if t<=1:return Q(1)
    return min(1/beta,t,Q(17,10)+Q(57,100)*max(0,t-2) if t>=2 else t)
linear=[0]
for i in range(32*H):
    linear.append(linear[-1]+(i+1)*D(start+i))
rows=[]
# sum over big Q of size >=1, all additional tiny parts cost 1/beta
for q in range(17):
    total=0
    for i in range(q*H,16*H):
        b=Q(i+1,H)
        V=(b-q)**q/factorial(q)**2
        summ=prefix[i+16*H]-prefix[i]
        if q==0:
            # .104 + .009 z
            num=104*H*summ+9*(linear[i+16*H]-linear[i]-i*summ)
            avg=up(num,1000*H**2)
        else:
            avg=up(summ*9*(i+1)*2**(q-1),1000*H**2)
        A=V*upper(b-q)
        total+=up(P*A.numerator*avg**2,A.denominator*H*S*S)
    norm2=Q(total*57*comb(63,q)*126**2,100*P)
    bound=Q(1+isqrt(10**24*norm2.numerator//norm2.denominator),10**12)
    assert norm2<=bound**2
    rows.append(bound)
root=Path(__file__).parent
if not (root/'cb24_halfwidth.json').exists():root=Path('../../shared/tables')
book=json.loads((root/'cb24_halfwidth.json').read_text())
lo,hi=book['interval']
assert Q(561458,10**6)<=Q(lo,book['scale'])<=Q(hi,book['scale'])<=Q(561461,10**6)
assert Q(561461,10**6)*(Q(1,5)-Q(1,63))<Q(104,1000)
assert Q(561461,10**6)/63+Q(4,10**6)<Q(9,1000)
assert sum(Q(7,10)**j/factorial(j) for j in range(5))>2
cells=json.loads((root/'cb25_centroid.json').read_text())['rows']
free=Q(sum(row[3]+row[4] for row in cells),10**12)
assert free<=Q(99248309708,10**12)
R=sum(rows)+Q(1,10**12)
assert R<Q(40,1000)<Q(40072562711,10**12),'full rough projection fails'
assert R+free<Q(14,100)
print(json.dumps(dict(scope='odd grids, parity kernels marked above n/8064 and total below half',
 mesh=H,beta=rat(beta),by_order=list(map(rat,rows)),R=rat(R),free=rat(free),
 score_upper=rat(R+free-1),margin=rat(Q(14,100)-R-free)),indent=2))
