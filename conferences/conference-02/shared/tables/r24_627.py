"""Visible subset budget bound. All arithmetic integer, normalized by scale S."""
from math import comb as c
from array import array
from pathlib import Path
import sys,json
def upper(k,m,l):
    r=2**(k-1)-1-m-l-c(m,2)-c(m,3)
    if r<0:return None
    sl=min(m*l,r)
    a=min(c(m,2)*l,r-sl)
    b=max(112*m-84,0)
    v=min(c(l,2)*b,(r-sl-a)*b//(m+1))
    if k==3 and m==0:v=-84*(3-l)
    return 334+418*(k%2)-372*m-84*l+492*c(m,2)+204*sl-168*c(m,3)+176*a+v-125*2**(k-1)
maxima=[]
for k in range(2,10):
    maxima.append(max(value for m in range(k+1) for l in (k-m,k-m-1)
                      if l>=0 and (value:=upper(k,m,l)) is not None))
assert max(maxima)==0
assert 752+492*c(10,2)+176*c(10,3)<125*512
# Red: increase SSL 176 -> 177. Four 9s and three 13s divided by 75.
assert 4*9+3*13==75 and 6*9<75<6*13 and 2*(9+13+13)<75
assert upper(7,4,3)==0
assert 752-372*4-84*3+492*6+204*12-84*3-168*4+177*18+112*12-125*64==18
H=60000
S=10**14
N=10*H
l=array('q',[S])*(N+1)
u=l[:]
bl=l[:]
bu=u[:]
mass=array('q',[752*S])*(N+1)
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
        mass[j]+=(334+418*(k%2))*a[j]
        full[j]+=2**(k-1)*b[j]
    bl,bu=a,b
L=array('q',[0])*(N+1)
U=L[:]
for j in range(H+1,N+1):
    L[j]=L[j-1]+S//j
    U[j]=U[j-1]+(S+j-2)//(j-1)
def row(n):
    assert n%6==0
    h=n//6
    lo=min(l[n-i-1]*H//(n-i) for i in range(H,n//2))
    hi=max((u[n-i]*H+n-i-2)//(n-i-1) for i in range(H,n//2))
    single=sum(-n*u[n-i]*(372 if i<h else 84)//(i*(n-i-1)) for i in range(H,n//2))
    pair=0
    # 204 = (492-84)/2, so pair charge is the mean of the two endpoint charges.
    for i in range(2*H,n//2):
        # 492*log(v-1) up to v=a+1, then 288*log(a/(v-a))+204*log(v-1).
        f=492*L[i-H] if i<H+h else 288*(L[h]-U[i+1-h])+204*L[i-H]
        pair+=n*(u[n-i] if f<0 else l[n-i-1])*f//(S*(i if f<0 else i+1)*(n-i-1 if f<0 else n-i))
    sss=-168*n*hi*U[h]**3//(6*H*S**3)
    ssl=sll=0
    for j in range(2*H,2*h):
        a=L[j-H] if j<H+h else L[h]-U[j+1-h]
        b=L[n//2-j-1]-U[h]
        ssl+=176*n*lo*max(a,0)*max(b,0)//(H*(j+1)*S**2)
    for j in range(2*h,n//2-H):
        a=L[j-h]-U[h]
        b=L[n//2-j-1]
        sll+=112*n*lo*max(a,0)*b//(H*(j+1)*S**2)
    terms=[mass[n],-125*full[n],single,pair,sss,ssl,sll]
    floor=sum(terms)//627
    print(n/H, floor/S, terms)
    return dict(n=n,terms=terms,floor=floor)
rows=[row(H*i//100) for i in [900,915,920,925,928,929]]
print(maxima)
assert all(row['floor']>v*10**9 for row,v in zip(rows,[7334,3460,2169,878,103]))
assert rows[-1]['floor']<0
r=dict(mesh=H,scale=S,coefficients=[752,334,-372,-84,492,204,-84,-168,176,112,-125],
       order=['odd','even','S','L','SS','SL','LL','SSS','SSL','SLL','F'],
       maxima_k2_to9=maxima,red_177=18,rows=rows)
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:path.write_text(json.dumps(r,indent=2)+'\n')
assert json.loads(path.read_text())==r
