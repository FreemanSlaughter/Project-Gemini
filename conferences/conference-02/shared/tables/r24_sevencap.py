"""Fixed shift switch. Two exceptional lengths on the grid of r24_switch."""
from array import array
from pathlib import Path
import sys,json
from math import comb as C
def ceil(a,b): return -(-a//b)
maxima=[]
for k in range(2,10):
 def cases():
    for m in range(k+1):
        j=k-m
        for z in range(2):
            l=j-z
            if l<0: continue
            for ll in range(C(l,2)+1):
                if z and ll<C(l,2): continue
                if k==3 and not z and (m>=2 or ll>0): continue
                for sss in range(C(m,3),C(m,3)+1):
                    r=2**(k-1)-1-m-l-C(m,2)-ll-sss
                    if r<0: continue
                    sl=min(m*l,r)
                    h3=min(r-sl,C(m,2)*l+m*ll,10-sss if k==6 else 100)
                    v=92+74*(k%2)-46*2**(k-1)-45*m+108*C(m,2)+63*sl+18*ll+3*sss+63*h3
                    if (k,m,l,z,ll)==(5,2,3,0,0):v-=15
                    if k==7:v-=402
                    yield v,(m,l,z,ll,sss,sl,h3)
 rows=list(cases())
 maxima.append(max(rows)[0])
H=180000
S=10**14
N=10*H
l=array('q',[S])*(N+1)
u=l[:]
bl=l[:]
bu=u[:]
mass=array('q',[166*S])*(N+1)
full=l[:]
for k in range(2,11):
    a=array('q',[0])*(N+1)
    b=a[:]
    for j in range(k*H+1,N+1):
        i=j-H
        a[j]=a[j-1]+bl[i-1]//i
        b[j]=b[j-1]+(bu[i]+i-2)//(i-1)
        l[j]+=a[j]
        u[j]+=b[j]
        mass[j]+=(92+74*(k%2))*a[j]
        full[j]+=2**(k-1)*b[j]
    if k==7: seven=b
    bl,bu=a,b
L=array('q',[0])*(N+1)
U=L[:]
for j in range(H+1,N+1):
    L[j]=L[j-1]+S//j
    U[j]=U[j-1]+(S+j-2)//(j-1)
def row(n):
    assert n%12==0
    h=n//6
    lo=min(l[n-i-1]*H//(n-i) for i in range(H,n//2))
    hi=max((u[n-i]*H+n-i-2)//(n-i-1) for i in range(H,n//2))
    single=sum(-45*n*u[n-i]//(i*(n-i-1)) for i in range(H,h))
    pair=0
    # 63 = (108+18)/2, so pair charge is the mean of the two endpoint charges.
    for i in range(2*H,n//2):
        # 108*log(v-1) up to v=a+1, then 45*log(a/(v-a))+63*log(v-1).
        f=108*L[i-H] if i<H+h else 45*(L[h]-U[i+1-h])+63*L[i-H]
        pair+=n*(u[n-i] if f<0 else l[n-i-1])*f//(S*(i if f<0 else i+1)*(n-i-1 if f<0 else n-i))
    sss=3*n*lo*L[h]**3//(6*H*S**3)
    ssl=sll=0
    for j in range(2*H,2*h):
        a=L[j-H] if j<H+h else L[h]-U[j+1-h]
        b=L[n//2-j-1]-U[h]
        ssl+=63*n*lo*max(a,0)*max(b,0)//(H*(j+1)*S**2)
    for j in range(2*h,n//2-H):
        a=L[j-h]-U[h]
        b=L[n//2-j-1]
        sll+=63*n*lo*max(a,0)*b//(H*(j+1)*S**2)
    terms=[mass[n],-46*full[n],single,pair,sss,ssl,sll]
    floor=sum(terms)//120
    print(n, floor, terms)
    return dict(n=n,terms=terms,floor=floor)

from fractions import Fraction as R
def cap(t):
    b=t/8-1
    return 2*b**4/9*(5+11/((1+b)**2*(1+b/2)))/16
def get(a):
    t=R(a,1000)
    d=row(H*a//1000)
    d["seven_hi"]=seven[d["n"]]
    fee=R(16,3)*(15*cap(t)+402*R(d["seven_hi"],S))/120
    fee_hi=ceil(fee.numerator*S,fee.denominator)
    d.update(t_milli=a,fee_hi=fee_hi,net=d['floor']-fee_hi)
    print('net',a,d['net'])
    return d
rows=[get(i) for i in [9300,9310,9320,9330,9340]]
primes=[3,5,7,11,13,17,19,23]
sing=R(2)
for p in primes: sing*=1-R(1,(p-1)**2)
assert sing<R(4,3)
print(maxima)
from itertools import combinations
def score(p):
    n=sum(p)
    assert all(x*933>100*n and 6*x!=n for x in p)
    k=len(p)
    v=92+74*(k%2)-46*2**(k-1)
    for r in range(1,4):
        for q in combinations(p,r):
            assert sum(q)*2!=n
            if sum(q)*2<n:
                v+=[[],[0,-45],[18,63,108],[0,63,63,3]][r][sum(6*x<n for x in q)]
    return v
red=[[11,11,24,27,27],[33,33,33,33,56,56,56]]
assert list(map(score,red))==[15,402]
assert maxima==[0,0,-69,0,0,0,-1077,-4947]
assert rows[3]['net']*100000>159*S and rows[4]['net']<0
assert (rows[3]['net']*120*200-37*S)*20000>120*200*S
assert rows[3]['net']*120*10000<37*52*S
data=dict(scale=S,H=H,rows=rows,red=red,red_raw=[15,402],maxima=maxima,
          description='Seven signed reference terms divided by 120 rounded down. Subtract fee_hi for five and seven. All in 1/scale.')
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:path.write_text(json.dumps(data,indent=2)+'\n')
assert json.loads(path.read_text())==data
