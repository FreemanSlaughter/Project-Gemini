"""Span 120 by continuous tail means and a quadratic line perturbation."""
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
b=F(84,100)
A=F(1852,1000)
def prod(p,q):
    t={}
    for (a,b),x in p.items():
        for (c,d),y in q.items():
            t[a+c,b+d]=t.get((a+c,b+d),0)+x*y
    return t
def majorant():
    Snum={(0,0):-1,(1,0):d,(0,1):1,(1,1):-1}
    p={}
    for i,x in enumerate(reversed(co)):
        p=prod(p,Snum)
        p[0,0]=p.get((0,0),0)+x*(d-1)**i
    Lp={}
    for i,x in enumerate(reversed(line)):
        Lp=prod(Lp,Snum)
        Lp[0,0]=Lp.get((0,0),0)+x*(d-1)**i
    z=prod(p,{(0,1):1,(1,1):-1,(0,0):-1})
    for k,x in Lp.items():z[k]=z.get(k,0)+x*delta
    u=prod(z,{(0,0):d,(0,1):-1})
    den=1000000*(d-1)**3
    g={(0,0):1}
    poly=[F(0)]*19
    for j in range(7):
        for (i,m),x in g.items():
            c=F(d*(-1)**j*x*(2 if j==6 else 1),(d-1)*den**j)
            I=(F(d)**(m-j)-1)/(m-j) if m!=j else (U if c>0 else L)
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
from functools import lru_cache
@lru_cache(None)
def tail(t):
    return F(rebate(t)*unit//1,unit)
def visit(r,h,c):
    H=F(-(-max(c)*unit//1),unit)
    assert H>0
    def f(s,K):
        return A+s*(H*(E-K)-b)-b*H*s*s
    def rect(l,z):
        K=tail(1-z*(1-r))
        s=min(z,max(l,(H*(E-K)-b)/(2*b*H)))
        top=f(s,K)
        if top<F(3999,1000):return [(r,h,l,z,top)]
        if f(z,K)>=F(3999,1000) or z-l<=F(1,1024):return []
        m=(l+z)/2
        y=rect(l,m)
        if not y:return []
        w=rect(m,z)
        return y+w if w else []
    k=rect(F(0),F(1))
    if k:
        cells.extend(k)
        return
    assert h>F(1,2**16),(r,h,H)
    l,rr=split(c)
    visit(r,h/2,l)
    visit(r+h/2,h/2,rr)
data=[
[46,13731,9887,304061,-681155,512587,3956534,-1224438,633577],
[150,13731,9584,343733,-761946,594465,4043137,-1290208,621466],
[365,13630,9308,381335,-836979,676695,4082612,-1217208,498776],
[670,12960,8791,412208,-897898,748643,4025507,-856970,161832],
[1050,11373,7885,437009,-941965,806315,4122980,-980578,185621],
[1500,9919,6519,460448,-985713,864644,3918164,-122906,-546519]]
from bisect import bisect_right as br
payments=[46]*21+[t[0] for t in data]
primes=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61]
def size(t,i=0):
    if len(t)<28:return
    assert i<len(primes) and primes[i]<=len(t)
    p=primes[i]
    if len({x%p for x in t})<p:size(t,i+1)
    else:
        for j in range(1,p):size([x for x in t if x%p!=j],i+1)
size(list(range(121)))
counts=[0]*len(primes)
def test(t,i=0):
    counts[i]+=1
    pos=br(t,0)
    pay=[(payments[min(26,br(t,x+120)-j-1)],br(t,x+120)-pos) for j,x in enumerate(t[:pos-1])]
    v=sum(sorted((p for p,k in pay),reverse=True)[:26])
    for d in range(21,max(21,min(26,len(t)-pos))+1):
        uv=sum(sorted((p*min(k,d) for p,k in pay),reverse=True)[:26])
        if v>data[d-21][1] or uv>d*data[d-21][2]:break
    else:return
    assert i<len(primes) and primes[i]<=len(t)
    p=primes[i]
    if len({x%p for x in t})<p:test(t,i+1)
    else:
        for j in range(1,p):test([x for x in t if x%p!=j],i+1)
test(list(range(-120,121)))
rows=[]
for d,T in enumerate(data,21):
    p0,v0,m0=T[:3];co=T[3:6];line=T[6:]
    tail.cache_clear()
    L,U=logbr(F(d,16))
    L+=4*l
    U+=4*u
    assert 4*co[0]*co[2]>co[1]**2 and max(co[0],sum(co))<470000
    assert sum(abs(x) for x in line)<=6500000
    assert min(bern(line))>0 and max(bern([0]+co))<340000
    a=F(p0,unit)
    V,M=F(v0,unit),F(m0,unit)
    A=1+V+b
    for x in [0,V]:
        delta=x-M
        assert abs(delta)<=F(1,100)
        E=1+x+b
        cells=[]
        visit(F(0),F(1),bern(majorant()))
        rows.append(dict(d=d,delta=rat(delta),count=len(cells),peak=rat(max(t[-1] for t in cells)),minwidth=rat(min(t[1] for t in cells))))
red=[-112,-108,-106,-102,-96,-88,-82,-78,-72,-70,-66,-60,-58,-52,-46,-42,-40,-36,-30,-28,-18,-16,-12,0,2,14,18,20,24,32,38,42,44,48,54,60,62,68,72,74,84,90,98,102,110]
assert all(len({x%p for x in red})<p for p in primes)
red_cost=sum(payments[br(red,x+122)-j-1] for j,x in enumerate(red) if x<0)
assert len(red)-br(red,0)==21 and red_cost==13845
if '--red' in sys.argv:assert red_cost<=data[0][1],'incoming cost exceeds row 21 at 122'
print(json.dumps(dict(rows=rows,counts=counts,red122=red,columns=['a','V','M','P0','P1','P2','L0','L1','L2'],
    parameters=[[rat(F(t,unit)) for t in row] for row in data],
    rationals=dict(max_factor=rat(F(1853731,unit)),b=rat(b),pair=rat(F(7414924,unit)),red_cost=rat(F(red_cost,unit)))),indent=2))
