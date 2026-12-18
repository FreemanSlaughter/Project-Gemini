"""Degree 23 by continuous tail means and a quadratic line perturbation."""
import sys,json
from fractions import Fraction as F
from math import comb
if not __debug__: raise RuntimeError("enable assertions")
def rat(x):return dict(num=str(x.numerator),den=str(x.denominator))
def logbr(x,terms=48):
    z=(x-1)/(x+1)
    lo=sum(2*z**j/j for j in range(1,2*terms,2))
    m=2*terms+1
    return lo,lo+2*z**m/(m*(1-z*z))
l,u=logbr(F(2))
L,U=logbr(F(23,16))
L+=4*l
U+=4*u
d=23
co=[3747,-7816,6313]
assert 4*co[0]*co[2]>co[1]**2 and max(co[0],sum(co))<5000
a,b=F(45,100000),F(4,5)
A=1+d*a+b
assert A<2
def prod(p,q):
    t={}
    for (a,b),x in p.items():
        for (c,d),y in q.items():
            t[a+c,b+d]=t.get((a+c,b+d),0)+x*y
    return t
def majorant():
    S22={(0,0):-1,(1,0):23,(0,1):1,(1,1):-1}
    p={}
    for i,x in enumerate(reversed(co)):
        p=prod(p,S22)
        p[0,0]=p.get((0,0),0)+x*22**i
    u=prod(prod(p,{(0,0):23,(0,1):-1}),{(0,1):1,(1,1):-1,(0,0):-1})
    den=10000*22**3
    g={(0,0):1}
    poly=[F(0)]*19
    for j in range(7):
        for (i,m),x in g.items():
            c=F(23*(-1)**j*x*(2 if j==6 else 1),22*den**j)
            I=(F(23)**(m-j)-1)/(m-j) if m!=j else (U if c>0 else L)
            poly[i]+=c*I
        g=prod(g,u)
    return poly
def bern(p):
    d=len(p)-1
    return [sum(p[k]*F(comb(i,k),comb(d,k)) for k in range(i+1)) for i in range(d+1)]
def split(c):
    l=[];r=[]
    while c:
        l.append(c[0]);r.append(c[-1])
        c=[(x+y)/2 for x,y in zip(c,c[1:])]
    return l,r[::-1]
def rebate(r):
    if r==0:return F(0)
    x=(a+b*(1-r))/(a*r)
    k=0
    while x>2:
        x/=2;k+=1
    I=b*(k*u+logbr(x,10)[1])/(a+b)**2+(1/r-1)/(a+b)
    return min(F(1,2),1/I)
cells=[]
unit=10**6
def visit(r,h,c):
    H=F(-(-max(c)*unit//1),unit)
    K=F(rebate(r)*unit//1,unit)
    assert H>0
    top=A+(H*(A-K)-b)**2/(4*b*H)
    if top<F(3997,1000):
        cells.append([r,h,H,K,top])
        return
    assert h>F(1,2**25),(r,h,top,H,K)
    l,rr=split(c)
    visit(r,h/2,l)
    visit(r+h/2,h/2,rr)
visit(F(0),F(1),bern(majorant()))
primes=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53]
def branches(t,i=0):
    if len(t)<25:return 0
    if i==len(primes) or primes[i]>len(t):return 1
    p=primes[i]
    if len({x%p for x in t})<p:return branches(t,i+1)
    return sum(branches([x for x in t if x%p!=j],i+1) for j in range(1,p))
assert branches(list(range(109)))==0
red=[0,2,6,8,12,18,20,26,30,32,36,42,48,50,56,62,68,72,78,86,90,96,98,102,110]
assert len(set(red))==25 and all(len({x%p for x in red})<p for p in primes)
if '--red' in sys.argv:assert len(red)-1<=d,'24 neighbors at span 110'
print(json.dumps(dict(rationals={k:rat(x) for k,x in dict(a=a,b=b,A=A,pair=4*A,
    peak=max(t[-1] for t in cells),minwidth=min(t[1] for t in cells)).items()},
    red110=red,P=[rat(F(x,10000)) for x in co],count=len(cells),
    columns=['left','width','H_upper','K_lower','peak'],cells=[[rat(z) for z in t] for t in cells]),indent=2))
