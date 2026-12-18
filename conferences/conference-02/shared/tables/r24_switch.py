"""Fixed shift switch. First seven terms of r24_quarter on a finer grid. Last term is diagnostic only."""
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
            if l<0:continue
            for ll in range(C(l,2)+1):
                if z and ll<C(l,2):continue
                r=2**(k-1)-1-m-l-C(m,2)-ll-C(m,3)
                if r<0:continue
                if k==3 and z and C(m,2)+m*l+ll!=1:continue
                sl=min(m*l,r)
                h3=min(r-sl,C(m,2)*l+m*ll,10-C(m,3) if k==6 else 100)
                v=44+8*(k%2)-40*2**(k-1)+30*m+36*l+48*C(m,2)+42*sl+36*ll+30*C(m,3)+42*h3
                if (k,m,l,z,ll)==(5,2,3,0,0):v-=6
                yield v,(m,l,z,ll)
 rows=list(cases())
 maxima.append(max(rows)[0])
H=180000
S=10**14
N=10*H
l=array('q',[S])*(N+1)
u=l[:]
bl=l[:]
bu=u[:]
mass=array('q',[52*S])*(N+1)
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
        mass[j]+=(44+8*(k%2))*a[j]
        full[j]+=2**(k-1)*b[j]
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
    single=sum(n*l[n-i-1]*(30 if i<h else 36)//((i+1)*(n-i)) for i in range(H,n//2))
    pair=0
    # 42 = (48+36)/2, so pair charge is the mean of the two endpoint charges.
    for i in range(2*H,n//2):
        # 48*log(v-1) up to v=a+1, then 6*log(a/(v-a))+42*log(v-1).
        f=48*L[i-H] if i<H+h else 6*(L[h]-U[i+1-h])+42*L[i-H]
        pair+=n*(u[n-i] if f<0 else l[n-i-1])*f//(S*(i if f<0 else i+1)*(n-i-1 if f<0 else n-i))
    sss=30*n*lo*L[h]**3//(6*H*S**3)
    ssl=sll=ssb=0
    for j in range(2*H,2*h):
        a=L[j-H] if j<H+h else L[h]-U[j+1-h]
        b=L[n//2-j-1]-U[h]
        ssl+=42*n*lo*max(a,0)*max(b,0)//(H*(j+1)*S**2)
        if j<n//4:
            ssb-=ceil(3*n*hi*max(U[j+1-H],0)*max(U[n//2-j]-L[n//4],0),H*j*S**2)
    for j in range(2*h,n//2-H):
        a=L[j-h]-U[h]
        b=L[n//2-j-1]
        sll+=42*n*lo*max(a,0)*b//(H*(j+1)*S**2)
    terms=[mass[n],-40*full[n],single,pair,sss,ssl,sll,ssb]
    floor=sum(terms[:7])//12
    print(n, floor, terms)
    return dict(n=n,terms=terms,floor=floor)

from fractions import Fraction as R
def cap(t):
    b=t/8-1
    return 2*b**4/9*(5+11/((1+b)**2*(1+b/2)))/16
def get(a):
    t=R(a,1000)
    d=row(H*a//1000)
    fee=R(8,3)*cap(t)
    fee_hi=ceil(fee.numerator*S,fee.denominator)
    d.update(t_milli=a,fee_hi=fee_hi,net=d['floor']-fee_hi)
    print('net',a,d['net'])
    return d
rows=[get(i) for i in [9290,9300,9310,9315,9320]]
primes=[3,5,7,11,13,17,19,23]
sing=R(2)
for p in primes: sing*=1-R(1,(p-1)**2)
assert sing<R(4,3)
assert maxima==[0,0,-6,0,0,0,-1410,-5070]
assert rows[0]['net']*100000>619*S and rows[1]['net']*100000>360*S
assert rows[2]['net']*100000>102*S
assert rows[3]['net']<0 and rows[3]['floor']>0
assert rows[4]['floor']<0
assert sum(rows[2]['terms'])<0
assert 3*rows[2]['net'] > S*3//1000
assert 3*rows[2]['net'] < S*31//10000
data=dict(scale=S,H=H,rows=rows,primes=primes,partial_product=[sing.numerator,sing.denominator],
          maxima=maxima,description='floor = first seven terms summed then divided by 12 rounded down. Eighth term for old Q test only. net = floor - fee_hi. All in units 1/scale.')
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:path.write_text(json.dumps(data,indent=2)+'\n')
assert data==json.loads(path.read_text())
