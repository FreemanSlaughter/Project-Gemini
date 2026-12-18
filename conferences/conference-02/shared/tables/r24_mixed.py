"""Mixed triples. Directed integer integration in the rough ninth model.
Uses the b_k mesh of r24_nine.py and extremal omega as in r24_refund.py.
"""
from array import array
from pathlib import Path
from math import comb
import json,sys
H=60000
S=10**14
N=10*H
l=array('q',[S])*(N+1)
u=l[:]
bl=l[:]
bu=u[:]
odd=l[:]
for k in range(2,11):
    a=array('q',[0])*(N+1)
    b=a[:]
    for j in range(k*H+1,N+1):
        i=j-H
        a[j]=a[j-1]+bl[i-1]//i
        b[j]=b[j-1]+(bu[i]+i-2)//(i-1)
        l[j]+=a[j]
        u[j]+=b[j]
        if k%2: odd[j]+=a[j]
    bl,bu=a,b
L=array('q',[0])*(N+1)
U=L[:]
for j in range(H+1,N+1):
    L[j]=L[j-1]+S//j
    U[j]=U[j-1]+(S+j-2)//(j-1)
def up(x,y): return -((-x)//y)
def row(n):
    assert n%6==0
    h=n//6
    lo=min(l[n-i-1]*H//(n-i) for i in range(H,n//2))
    hi=max(up(u[n-i]*H,n-i-1) for i in range(H,n//2))
    total=l[n]+2*odd[n]
    single=sum(up(n*u[n-i]*(1+(i<h)),i*(n-i-1)) for i in range(H,n//2))
    pair=0
    for i in range(2*H,n//2):
        f= -L[i-H] if i<H+h else U[i+1-h]-L[h]
        pair+=up(n*(u[n-i] if f>=0 else l[n-i-1])*f,S*(i if f>=0 else i+1)*(n-i-1 if f>=0 else n-i))
    sss=up(n*hi*U[h]**3,6*H*S**3)
    ssl=0
    for j in range(2*H,2*h):
        a=L[j-H] if j<H+h else L[h]-U[j+1-h]
        b=L[n//2-j-1]-U[h]
        ssl+=n*lo*max(a,0)*max(b,0)//(2*H*(j+1)*S**2)
    floor=(total-single-pair-sss+ssl)//3
    print(n/H,floor/S)
    return dict(n=n,total=total,single=single,pair=pair,sss=sss,half_ssl=ssl,floor=floor)
rows=[row(9*H),row(91*H//10),row(915*H//100)]
def two(m,j):
    return 2*(2*m-comb(m,2)+comb(m,3)+j+comb(j,2))-comb(m,2)*j
# For m>=4 and j>=3 all large pairs visible. If j<=2 ignore those pairs
# when j=2 and m=4, and use the even RHS. For m>=5 the pairs are visible.
cases=[]
for m in range(4,10):
    for j in range(6):
        if m*120+j*183>=1098:continue
        d=two(m,j)-2*int((m,j)==(4,2))
        cases.append([m,j,d])
        assert d>=2+4*((m+j)%2)
assert two(4,3)==6 and two(5,2)==6
# Four 9s and three 13s in units of 1/75. Every SSL is visible.
assert 4*9+3*13==75 and 9*9>75 and 6*9<75<6*13 and 2*(9+9+13)<75
assert two(4,3)*50-3*comb(4,2)==282<300
assert all(row["floor"]*100000>S*c for row,c in zip(rows,[4476,1537,62]))
r=dict(scale=S,H=H,rows=rows,twice_cost=cases,red=dict(m=4,j=3,cost100=300-18))
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:path.write_text(json.dumps(r,indent=2)+'\n')
assert r==json.loads(path.read_text())
