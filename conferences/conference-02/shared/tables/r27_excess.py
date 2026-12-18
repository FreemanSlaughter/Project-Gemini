"""R27 I2. Direct positive split excess for signed cubics. Use --red for a tail control."""
from fractions import Fraction as Q
from pathlib import Path
from math import prod,factorial,comb
import sys,json
assert __debug__
here=Path(__file__).resolve().parent
ref=here/'r27_cubic.json'
if not ref.exists():ref=here.parents[1]/'shared/tables/r27_cubic.json'
src=json.loads(ref.read_text())
def read(a):return Q(a['num'],a['den'])
def rat(x):return dict(num=x.numerator,den=x.denominator)
K1,K2,K3,U,c,b=[read(src[k]) for k in ['K1','K2','K3','U','c','b']]
R,logs=[list(map(read,src[k])) for k in ['R','logs']]
nodes=[(60,15,45,29),(40,10,30,43),(30,8,23,55),(24,6,18,67),(20,5,15,79),(15,4,11,100),(12,3,9,119),(9,2,7,147),(8,2,6,157),(7,2,5,172)]
stencils=[]
for k,a,e,up in nodes:
    ns=(0,a,e,k)
    co=[prod(Q(1-j,i-j) for j in ns if i!=j)-int(i==0) for i in ns]
    assert all(sum(x*i**m for x,i in zip(co,ns))==int(m!=0) for m in range(4))
    assert sum(map(abs,co))<=Q(up,100)
    stencils.append(dict(nodes=list(ns),co=list(map(rat,co)),upper=rat(Q(up,100))))
def gain(n,d):
    return next((200-up for k,a,e,up in nodes if k*d<n),0)
H=600
scale=10**13
tot=cnt=0
for i in range((2*H+112)//113,H//3):
    for j in range(i+1,(H-i-1)//2):
        assert 113*i>=2*H and i+1<=j and i+1+2*(j+1)<=H
        bonus=gain(H-j-1,i+1)+gain(i+1+j,i+1)
        tot+=scale*H*bonus//(63*100*(i+1)*(j+1)*(H-i-j))
        cnt+=1
assert Q(tot,scale)>Q(1,10)
log=Q(409,100)
assert sum(log**i/factorial(i) for i in range(18))>Q(119,2)
assert 15*2+Q(63,2)<Q(125,2) and 30*2<Q(125,2)
near=(6*(log**2-Q(147,100))+4*log)/121
far=6*K3+2*K2
assert far>near
base=(near-Q(1,10))*R[0]+(far-near)*R[2]+12000*R[6]+Q(1,10**70)
alpha=[(Q(555,100)*K2+Q(255,100)*K1)*R[1]]+[(8*K2+4*K1)*R[j] for j in range(2,6)]
beta=[6*K1*R[j] for j in range(2,6)]+[Q(0)]
def calc(ks):
    center=base
    tails=[]
    for t,k in enumerate(ks,2):
        assert k*t<=45
        l=logs[t-1]
        moment=c*(l**k+b*k*(t-1)*l**(k-1))/factorial(k)
        a,d=alpha[t-2],beta[t-2]
        center+=a*k+d*comb(k,2)
        for j in range(60):
            assert a*(j+1)+d*comb(j+1,2)<=a*k+d*comb(k,2)+(a+d*k)*comb(j,k)
        tails.append((a+d*k)*moment)
    return center,tails
ks=[5,8,9,9,7]
center,tails=calc(ks)
redcenter,redtails=calc([4]+ks[1:])
budget=Q(38170,10**11)
price=U*sum(tails)
red=U*sum(redtails)
print('boxes',cnt,'saving floor',tot,'center ceil e-6',-(-center*10**6//1),'price and red ceil e-11',-(-price*10**11//1),-(-red*10**11//1))
assert center<Q(1,2) and redcenter<Q(1,2)
assert (red if '--red' in sys.argv else price)<budget, 'excess budget'
out=dict(scope='All nested signed cubics. Averaged positive part on the R26 direct split pairing, not arbitrary transfers.',
    mesh=H,scale=scale,cells=cnt,stencils=stencils,ks=ks,
    **{k:rat(x) for k,x in dict(saving=Q(tot,scale),base=base,center=center,price=price,U=U,budget=budget,red=red).items()},
    **{k:list(map(rat,v)) for k,v in dict(alpha=alpha,beta=beta,tails=tails,redtails=redtails).items()})
dest=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:dest.write_text(json.dumps(out,indent=2)+'\n')
assert out==json.loads(dest.read_text())
