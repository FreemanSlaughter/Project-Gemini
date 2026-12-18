"""Visible subset budget bound. All arithmetic integer, normalized by scale S."""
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
H=60000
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
    floor=sum(terms)//12
    print(n/H, floor/S, terms)
    return dict(n=n,terms=terms,floor=floor)
rows=[row(H*i//100) for i in [900,928,929,930,931]]
print(maxima)
from itertools import combinations
def score(p,tax):
    n=sum(p)
    k=len(p)
    v=44+8*(k%2)-40*2**(k-1)
    count=0
    for size in [1,2,3]:
        for q in combinations(p,size):
            assert 2*sum(q)!=n
            if 2*sum(q)>n:continue
            m=sum(6*i<n for i in q)
            v+=([[],[36,30],[36,42,48],[0,42,42,30]][size][m])
            if size==3 and m==2 and 4*max(q)>=n:
                v-=tax
                count+=1
    return v,count
red=[11,11,24,27,27]
assert score(red,3)==(0,2) and score(red,2)==(2,2)
assert max(maxima)==0 and 52+36*10+48*45+42*120<40*512
for r,t in zip(rows,[7897,686,426,165]):
    assert r['floor']>t*S//100000
assert rows[-1]['floor']<0
# Measure the separation of the actual two-bin witness in room 026.
src=json.loads(Path(__file__).with_name('r24_twobins.json').read_text())
assert src['scale']==S
d=src['rows'][0]
assert d['t_hundredths']==929
counts=[score(p,3)[1] for p in d['columns']]
witness_lo=sum(k*a for k,(a,b) in zip(counts,d['weight_numerators']))//d['denominator']
ref_hi=ceil(-rows[2]['terms'][-1],3)
forced_lo=sum(rows[2]['terms'][:-1])//3
assert witness_lo*1000>67*S and ref_hi*10000<53*S and forced_lo*1000>22*S
print('SSB',witness_lo,ref_hi,forced_lo)
data=dict(scale=S,H=H,maxima=maxima,rows=rows,ssb_counts=counts,ssb_026_lo=witness_lo,
          ssb_reference_hi=ref_hi,ssb_prime_free_lo=forced_lo,red=red)
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:path.write_text(json.dumps(data,indent=2)+'\n')
assert data==json.loads(path.read_text())
