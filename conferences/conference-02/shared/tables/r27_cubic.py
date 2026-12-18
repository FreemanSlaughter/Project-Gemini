"""Signed nested cubic marks. R27 I2, scalar upper bound on mean score."""
import sys,json
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
assert __debug__
def rat(x):
    x=Q(x)
    return dict(num=x.numerator,den=x.denominator)
def expfloor(x):
    return sum(x**k/factorial(k) for k in range(21))
# Dickman interval arithmetic, as in R26 split, with longer tails.
H=6000
S=10**25
lo=[S]*(H+1);hi=[S]*(H+1)
ls=(H-1)*S;hs=H*S
for i in range(H+1,51*H//5+1):
    lo.append(ls//(i-1));hi.append(-(-hs//i))
    ls+=lo[i]-lo[i-H+1];hs+=hi[i]-hi[i-H]
R=[Q(a,10**9) for a in [464000000,44100000,3040000,162000,7000,260,8]]
for j,limit in enumerate(R):
    for i in range(19*H//6,21*H//5):
        assert hi[i+j*H]*(i+1)*limit.denominator < limit.numerator*H*lo[i+1-H]
# K1,K2,K3 decreasing majorants on [56.5,63].
L=Q(402,100)
loss=sum((Q(54,55)**j-Q(1,55)**j)/j**2 for j in range(1,11))
assert loss>Q(147,100) and expfloor(L)>Q(111,2)
K1=Q(2,113)
K2=L*K1
K3=(L*L-Q(147,100))/113
assert 6*(60*59//2)+4*60<12000
# Easier scalar gates for the moments of the least part and prefix.
logs=[Q(i,100) for i in [0,70,110,139,161,180]]
assert all(expfloor(x)>=i for i,x in enumerate(logs,1))
c=Q(102,100)
b=Q(87,1000)
assert Q(57,100)<=Q(561458,10**6)*c and Q(2,23)<=b
a1=[1+c*(l+b*j) for j,l in enumerate(logs)]
a2=[c*(l+b*j+l*l/2+b*j*l) for j,l in enumerate(logs)]
m1=[Q(a,10) for a in [19,24,27,31,33]]
m2=[Q(a,10) for a in [0,12,22,31,40]]
assert all(x<=y for x,y in zip(a1[1:],m1))
assert all(x<=y for x,y in zip(a2,m2))
base=(6*K3+2*K2)*R[0]+12000*R[6]+Q(1,10**70)
cells=[R[j]*((8*K2+4*K1)*m1[j-1]+6*K1*m2[j-1]) for j in range(1,6)]
total=base+sum(cells)
print('mean millionths rounded up',-(-total*10**6//1))
gate=Q(49,100)
red=Q(48,100)
assert total<(red if '--red' in sys.argv else gate),'mean gate'
U=Q(316530149,10**11)
assert U*gate<Q(1552,10**6)<Q(16738492,10**10)
out=dict(scope='Signed cubic through half. Mean strip score only. No positive-part path estimate.',
         mesh=H,scale=S,**{k:rat(q) for k,q in dict(K1=K1,K2=K2,K3=K3,loss=loss,b=b,c=c,
         base=base,total=total,gate=gate,red=red,U=U).items()},
         **{k:list(map(rat,x)) for k,x in dict(R=R,logs=logs,m1=m1,m2=m2,cells=cells).items()})
dest=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:dest.write_text(json.dumps(out,indent=2)+'\n')
assert out==json.loads(dest.read_text())
