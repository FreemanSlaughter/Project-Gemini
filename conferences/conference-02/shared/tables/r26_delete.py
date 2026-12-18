"""R26 I2 length-deletion test, bounded integer quadrature.
--red attempts to lower the quota to 78."""
from fractions import Fraction as Q
from array import array
from pathlib import Path
import json,sys
assert __debug__
H,S=6000,10**15
J,Z=100,1000
assert H%(60*J)==H%(2*Z)==0
D=68*H
def up(a,b):return -(-a//b)
def rat(x):return dict(num=x.numerator,den=x.denominator)
def extend(prev=None):
    total=prev is None
    a=array('q',[0])*H+array('q',[S if total else 0])*(D+1-H)
    b=a[:]
    lo,hi=(a,b) if total else prev
    for i in range(H+1,D-H+1):
        # Enclose H_k(i/H)=x omega_k(x) at integer scale S.
        u=i-1
        err=up(S,3*H*u*u)
        den=2*u*i
        a[i+H]=a[i+H-1]+max(0,(i*lo[u]+u*lo[i])//den-err)
        b[i+H]=b[i+H-1]+up(i*hi[u]+u*hi[i],den)+err
    return a,b
one=array('q',[0])*H+array('q',[S])*(D+1-H)
rows=[extend(),(one,one)]
for k in range(2,13):rows.append(extend(rows[-1]))
def gain(t,s):
    low=H*rows[0][0][t]//t
    high=up(H*rows[0][1][t],t)
    l=[2*H*(rows[2][k][s]+rows[4][k][s]) for k in [0,1]]
    u=[2*H*(rows[1][k][s]+rows[3][k][s]) for k in [0,1]]
    return (low-up(l[1],s),u[0]//s-high),(high-l[0]//s,up(u[1],s)-low)
def run():
    low=[0]*13;high=[0]*13;tail=0
    for i in range(J):
        r=125*H+(2*i+1)*(H//(2*J))
        for j in range(Z):
            z=(2*j+1)*(H//(2*Z))
            v=7*r//15-H+z
            d=v-r//15+H
            s=r//30-z
            t=8*r//15-z
            gl,gu=gain(t,s)
            assert min(gl)>0 and max(gu)<S
            a=(r+30*(H-z))*H
            b=15*r*v
            for k,(l,h) in enumerate(rows):
                wm=up(a*h[v],b)+up(2*H*(h[v]-l[d]),r)
                if k==0:
                    rem=wm
                    continue
                w=a*l[v]//b+max(0,2*H*(l[v]-h[d])//r)
                rem-=w
                low[k]+=w*gl[k%2]
                high[k]+=wm*gu[k%2]
            assert rem>=0
            tail+=rem
    return low[1:],high[1:],tail
# W, Wz, Wzz, Wr, Wrr bounds, via A omega+B(H(v)-H(d))
A,B,C=Q(1,10),Q(2,125),Q(2,125**2)
F=Q(4,125**3)
assert A+8*B<=Q(23,100)
assert B+A/57+B<Q(34,1000)
assert 2*B/57+A*4/57**2+2*B/49<Q(2,1000)
assert 9*C+A/114+B/2<Q(11,1000)
assert 9*F+C/57+A/57**2+C+B/98<Q(1,1000)
assert Q(2,3)+Q(1,65)<Q(69,100) and 1+Q(4,65**2)<Q(101,100)
assert Q(2,90)+Q(8,15*65)<Q(4,100) and Q(1,900)+Q(4*64,225*65**2)<Q(2,1000)
assert 2*100+2*34*69+230*101<30000
assert 1*1000+2*11*40+230*2<3000
err=(Q(3,10*Z*Z)+Q(3,1000*J*J))/24
terr=(Q(2,1000*Z*Z)+Q(1,1000*J*J))/24
low,high,tail=run()
U=10**11
N=J*Z*S*S
import math
l=[math.floor((Q(a,N)-err)*U) for a in low]
h=[math.ceil((Q(a,N)+err)*U) for a in high]
th=math.ceil((Q(tail,J*Z*S)+terr)*U)
assert min(l)>0 and all(a<=b for a,b in zip(l,h))
target=167384920
pairlo=sum(l)-l[3]-l[4]
pairhi=sum(h)-h[3]-h[4]+th
red=pairhi-h[2]
print('units',U,l,h,th,pairlo,pairhi,red,flush=True)
assert min(l[3:5])>max(h[:3]+h[5:]+[th])
assert red<target<pairlo
# Since u(s)<=2/3, l(s)>=2 log(2)/3 > .46, and .56<omega(T)<.568,
# both pointwise gains are at most .11. Use 2 atanh(1/3) for log(2).
assert 4*(Q(1,3)+Q(1,81))/3>Q(46,100)
assert Q(2,3)-Q(56,100)<Q(11,100) and Q(568,1000)-Q(46,100)<Q(11,100)
tailgain=up(th*11,100)
weights=[2,11,24,36,33,22,13,4,2,1]
def bits(m):return [(m>>i)&1 for i in range(10)]
def dot(m,v):return sum(x*y for x,y in zip(bits(m),v))
winning=[];losing=[]
for m in range(1024):
    if dot(m,weights)>=79:winning.append((dot(m,l),m))
    else:losing.append((dot(m,h)+sum(h[10:])+tailgain,m))
assert len(winning)==444 and len(losing)==580
floor,wm=min(winning)
ceiling,lm=max(losing)
assert ceiling<target<floor
# Term by term cancellation forces the quota. All active equalities
# are independent, so at equality the weights are unique too.
win=[(52,2),(114,4),(205,10),(399,26),(981,36)]
lose=[(469,42),(487,1),(655,17),(845,7),(910,7),(939,5)]
def group(group,q):
    assert all(dot(m,weights)==q and n>0 for m,n in group)
    return [sum(n*bits(m)[i] for m,n in group) for i in range(10)]+[sum(n for m,n in group)]
urow=group(win,79)
vrow=group(lose,78)
assert urow[:-1]==vrow[:-1] and urow[-1]==78 and vrow[-1]==79
rows=[[Q(x) for x in bits(m)+[-1]] for m,n in win+lose]
det=Q(1)
for i in range(11):
    j=next(j for j in range(i,11) if rows[j][i])
    if i!=j:
        rows[j],rows[i]=rows[i],rows[j]
        det=-det
    det*=rows[i][i]
    for j in range(i+1,11):
        f=rows[j][i]/rows[i][i]
        rows[j]=[a-f*b for a,b in zip(rows[j],rows[i])]
assert det!=0
print('winning floor, losing ceiling',floor,wm,ceiling,lm,'dual',urow,vrow,'det',det)
doc=dict(model='Cap-four independent second-prime strip relaxation, ordinary on designated divisor lengths at all total lengths.',
 rule=dict(bit_order='bit k-1 set iff k is free',weights=weights,quota=79,winning_count=len(winning),losing_count=len(losing),
 floor=rat(Q(floor,U)),floor_mask=wm,ceiling=rat(Q(ceiling,U)),ceiling_mask=lm,
 tail13_gain_upper=tailgain,win=list(map(list,win)),lose=list(map(list,lose)),win_counts=urow,lose_counts=vrow,determinant=rat(det)),
 H=H,S=S,J=J,Z=Z,outer_error=rat(err),tail_error=rat(terr),scale=U,lo=l,hi=h,tail13_upper=th,
 target=rat(Q(target,U)),delete45_lo=rat(Q(pairlo,U)),delete45_hi=rat(Q(pairhi,U)),delete345_hi=rat(Q(red,U)))
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
assert doc==json.loads(path.read_text())
if '--red' in sys.argv:
    assert dot(lm,weights)==78
    assert ceiling>target,'quota 78 accepts a mask whose upper bound misses'

