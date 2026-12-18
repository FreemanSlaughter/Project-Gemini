"""Directed integer enclosures for the rough ninth prefix functional."""
from pathlib import Path
from array import array
from sys import argv
import json

S=10**14
def mesh(h,t):
    m=h*t
    L=[None,array('q',[S])*(m+1)]
    U=[None,L[1]]
    for k in range(2,t+1):
        l=array('q',[0])*(m+1)
        u=l[:]
        a,b=L[-1],U[-1]
        for j in range(k*h+1,m+1):
            i=j-h
            l[j]=l[j-1]+a[i-1]//i
            u[j]=u[j-1]+(b[i]+i-2)//(i-1)
        L.append(l)
        U.append(u)
    return L,U
def B(A,j):
    return sum(b[j] for b in A[1:])
def base(h,t):
    L,U=mesh(h,t)
    m=h*t
    assert m%2==0
    out=[[sum((1+2*(i%2))*a[m] for i,a in enumerate(A[1:],1)) for A in (L,U)]]
    for k in range(1,5):
        lo=hi=0
        for j in range(k*h,m//2):
            a=t*L[k][j]*B(L,m-j-1)
            b=t*U[k][j+1]*B(U,m-j)
            w,z=(18*j-7*m,18*(j+1)-7*m) if k==3 else (-m,-m)
            lo+=min(a*w//(S*(j+1)*(m-j)*t),b*w//(S*j*(m-j-1)*t))
            hi-=min(-a*z//(S*(j+1)*(m-j)*t),-b*z//(S*j*(m-j-1)*t))
        out.append([lo,hi])
    return out
def correction(h):
    L,U=mesh(h,6)
    m=9*h
    lo=hi=0
    # u=j/h is the sum of three scaled parts, y=i/h the distinguished one.
    # Integrate 9 B(9-u) b2(u-y) 90(1.5-y)(u-3-2y/3)
    #           / (81 y (u-y) (9-u)) dy du.
    for j in range(3*h,m//2):
        a=5*B(L,m-j-1)
        b=5*B(U,m-j)
        for i in range(h,min(3*h//2,j-2*h+1)):
            r=j-i
            v=3*j-9*h-2*i
            lc=a*(3*h-2*i-2)*L[2][r-1]
            uc=b*(3*h-2*i)*U[2][r+1]
            ld=3*h*S*(m-j)*(i+1)*(r+1)
            ud=3*h*S*(m-j-1)*i*(r-1)
            lo+=(lc*(v-2)//ld if v>=2 else uc*(v-2)//ud)
            hi-=(lc*(-v-3)//ld if v<=-3 else uc*(-v-3)//ud)
    return [lo,hi]
def margin(terms):
    return [sum(x)//3 if i==0 else -(-sum(x)//3) for i,x in enumerate(zip(*terms))]
a=base(40000,9)
d=correction(2000)
r=dict(scale=S,base_mesh=40000,correction_mesh=2000,terms=a+[d],plain=margin(a[:3]),tilted=margin(a),full=margin(a+[d]))
print(r)
path=Path(__file__).with_suffix('.json')
if '--generate' in argv: path.write_text(json.dumps(r,indent=2)+'\n')
assert json.loads(path.read_text())==r
assert r['plain'][1]<0 and r['tilted'][1]<0 and r['full'][0]*10**5>185*S
# Additional rational spot check of the pointwise claim. No LP.
from itertools import combinations
from fractions import Fraction as F
def parts(n,b,m):
    if n==0: yield ()
    for j in range(m,min(n,b)+1):
        for t in parts(n-j,j,m): yield (j,)+t
def cost(p):
    n=sum(p)
    y=[F(x,n) for x in p]
    total=0
    for j in range(1,5):
        for z in combinations(y,j):
            s=sum(z)
            if 2*s>1: continue
            w=1 if j!=3 else 7-18*s-90*sum(max(0,F(1,6)-x)*(s-F(1,3)-2*x/3) for x in z)
            total+=w*(F(1,2) if 2*s==1 else 1)
    return total
count=0
for n in range(1,41):
    for p in parts(n,n,n//9+1):
        assert cost(p)>=1+2*(len(p)%2)-3*(len(p)==1),p
        count+=1
print('Checked',count,'partitions.')
