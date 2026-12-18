"""Four open bins. Half ties averaged, threshold atoms excluded. Run --red to raise AAD from 147 to 148.
Directed rectangle recurrence for the reference adapted from r24_twobins.py.
"""
from itertools import combinations_with_replacement as cwr,product
from collections import Counter
from array import array
from math import factorial,prod,comb
from fractions import Fraction as Q
from pathlib import Path
import sys,json
assert __debug__
def rat(x):return dict(num=x.numerator,den=x.denominator)
score=dict(A=-1446,B=-1176,C=-636,D=-636,AA=1092,AB=822,AC=282,AD=282,BB=552,BC=12,BD=12,CC=-528,CD=-528,
           AAA=-1158,AAB=-618,AAC=282,AAD=147,ABB=-78,ABC=282,ACC=282,BBB=-78,BBC=282,BCC=191,
           AAAA=549,AAAB=12,AAAC=-636)
names='ABCD'
def ceiling(K,U):return -(-K//U)
def check(t,red=False):
    l=[1/t,Q(3,20),Q(1,6),Q(1,4)]
    u=l[1:]+[Q(1,2)]
    def total(w,c):return sum((c[names.index(i)] for i in w),Q())
    assert {''.join(w) for k in range(1,5) for w in cwr(names,k) if 2*total(w,l)<1}==set(score)
    def value(w): return score[w]+int(red and w=='AAD')
    out=[]
    for k in range(2,10):
        costs=[]
        for z in range(2):
            for v in cwr(names,k-z):
                if 2*total(v,l)>=2-z or (not z and total(v,u)<=1):continue
                s=1800 if k%2 else 636
                # hidden singleton => every nonempty subset of the rest visible
                count=[v.count(a) for a in names]
                for p in product(*(range(b+1) for b in count)):
                    if not sum(p):continue
                    w=''.join(a*i for a,i in zip(names,p))
                    if 2*total(w,l)>=1:continue
                    b=''.join(a*(j-i) for a,j,i in zip(names,count,p))
                    num=prod(comb(j,i) for j,i in zip(count,p))
                    if z or 2*total(w,u)<=1 or 2*total(b,l)>=1:
                        s+=num*value(w)
                    elif 2*total(b,u)>1 and w<=b:
                        if w==b:
                            assert num%2==0
                            num//=2
                        s+=num*max(value(w),value(b))
                # At AACDD one visible CD would replace an AAD by CD, losing 675.
                if not z and ''.join(v) in ['AACDD','AADDD']:
                    assert s<=360 and value('AAD')-value('CD')>=360
                    s-=360
                if k==7:s-=6837
                costs.append((s,''.join(v),z))
        worst=max(costs)
        assert worst[0]<=0, (k,worst)
        out.append([k,len(costs),worst[0]])
    return out
t=Q(467,50)
# (109,109,222,280,280)/1000, AACDD, no visible CD. Raising AAD by one costs two.
assert 1800-2*1446-3*636+1092+6*282+282+2*147==360
shapes=check(t,'--red' in sys.argv)
H=600000; S=10**16; N=int(H*t)
assert N==t*H and N%60==0
def arr(n=0):return array('q',[n])*(N+1)
L=arr(S);U=arr(S)
bl=L[:];bu=U[:]
base=1800*S
for k in range(2,10):
    a=arr();b=arr()
    for j in range(k*H+1,N+1):
        i=j-H
        a[j]=a[j-1]+bl[i-1]//i
        b[j]=b[j-1]+ceiling(bu[i],i-1)
        L[j]+=a[j]
        U[j]+=b[j]
    base+=(1800 if k%2 else 636)*a[N]
    if k==7:seven=b[N]
    bl,bu=a,b
lo=min(L[j]*H//(j+1) for j in range(N//2,N))
hi=max(ceiling(U[j+1]*H,j) for j in range(N//2,N))
cuts=[H,3*N//20,N//6,N//4,N//2]
l=dict(zip(names,cuts));u=dict(zip(names,cuts[1:]))
g=arr();G=arr()
for j in range(H+1,N//2+1):
    g[j]=g[j-1]+S//j
    G[j]=G[j-1]+ceiling(S,j-1)
def bins(w):
    """Yield bounds for integral over each unit bin of the scaled sum.
    One letter gives dx/x. Two letters use 1/(xy)=(1/x+1/y)/(x+y).
    Coordinates are in mesh units, factors labelled, integral scaled by S.
    """
    if len(w)==1:
        a=w
        for i in range(l[a],u[a]):yield i,S//(i+1),ceiling(S,i)
    else:
        a,b=w
        for i in range(l[a]+l[b],min(N//2,u[a]+u[b])):
            low=high=0
            for x,y in [(a,b),(b,a)]:
                low+=max(0,g[min(u[x],i-l[y])]-G[max(l[x],i+1-u[y])])
                high+=G[min(u[x],i+1-l[y])]-g[max(l[x],i-u[y])]
            yield i,low//(i+1),ceiling(high,i)
def bound(w):
    a=b=0
    if len(w)<=2:
        for i,j,k in bins(w):
            a+=j*L[N-i-1]*N//(S*(N-i))
            b+=ceiling(k*U[N-i]*N,S*(N-i-1))
    else:
        P=arr();R=arr()
        for i,j,k in bins(w[2:]):
            P[i+1]=j;R[i+1]=k
        for i in range(N//2):
            P[i+1]+=P[i];R[i+1]+=R[i]
        for i,j,k in bins(w[:2]):
            a+=j*P[N//2-i-1]
            b+=k*R[N//2-i]
        a=a*N*lo//(S**2*H)
        b=ceiling(b*N*hi,S**2*H)
    f=prod(factorial(m) for m in Counter(w).values())
    return a//f,ceiling(b,f)
bounds={w:bound(w) for w in score}
terms=[base]+[c*bounds[w][int(c<0)] for w,c in score.items()]

a=t/8-1
def g0(u):return 1/((1+u)*(1+2*u)**2)
T=Q(8,3)*a**4*(7+50*g0(a/2)+23*g0(a))/960
raw=Q(sum(terms),1800*S)
fee=Q(16,3)*(360*T+6837*Q(seven,S))/1800
net=raw-fee
print(shapes,lo,hi,raw,float(raw),float(fee),net,float(net))
assert net-Q(582,1800*3000)>Q(1,50000)
doc=dict(t=rat(t),mesh=H,scale=S,coefficients=score,shapes=shapes,seven=seven,
         omega_scaled=[lo,hi],bounds_scaled=bounds,terms_scaled=terms,
         triangle=rat(T),raw=rat(raw),fee=rat(fee),net=rat(net))
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(p.read_text())==json.loads(json.dumps(doc))
