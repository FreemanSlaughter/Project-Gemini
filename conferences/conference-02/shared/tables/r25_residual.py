"""Span 118 by continuous tail means and a quadratic line perturbation."""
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
    u=prod(prod(p,{(0,0):d,(0,1):-1}),{(0,1):1,(1,1):-1,(0,0):-1})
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
        return A+s*(H*(A-K)-b)-b*H*s*s
    def rect(l,z):
        K=tail(1-z*(1-r))
        s=min(z,max(l,(H*(A-K)-b)/(2*b*H)))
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
rows=[]
payments=[58]*22+[180,420,820,1380]
for d,co in enumerate([[311966,-698166,528463],[351496,-777692,610204],
         [388356,-850323,691268],[423695,-918777,773597],[455141,-972931,845157]],21):
    tail.cache_clear()
    L,U=logbr(F(d,16))
    L+=4*l
    U+=4*u
    assert 4*co[0]*co[2]>co[1]**2 and max(co[0],sum(co))<500000
    a=F(payments[d],10**6)
    cells=[]
    visit(F(0),F(1),bern(majorant()))
    rows.append(dict(d=d,a=rat(a),coeffs=[rat(F(z,10**6)) for z in co],
       count=len(cells),peak=rat(max(t[-1] for t in cells)),minwidth=rat(min(t[1] for t in cells))))
from bisect import bisect_right
primes=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53]
def size(t,i=0):
    if len(t)<27:return
    assert i<len(primes) and primes[i]<=len(t)
    p=primes[i]
    if len({x%p for x in t})<p:size(t,i+1)
    else:
        for j in range(1,p):size([x for x in t if x%p!=j],i+1)
size(list(range(119)))
def charge(t,D):
    costs=[payments[min(25,bisect_right(t,x+D)-j-1)] for j,x in enumerate(t) if x<0]
    return sum(sorted(costs,reverse=True)[:25])
counts=[0]*len(primes)
def test(t,i=0):
    counts[i]+=1
    if charge(t,118)<=12000:return
    p=primes[i]
    if len({x%p for x in t})<p:test(t,i+1)
    else:
        for j in range(1,p):test([x for x in t if x%p!=j],i+1)
test(list(range(-118,119)))
red=[0,2,6,8,12,18,20,26,30,32,36,42,48,50,56,62,68,72,78,86,90,96,98,102,110,116,120]
assert len(set(red))==27 and all(len({x%p for x in red})<p for p in primes)
if '--red' in sys.argv:assert len(red)-1<=25,'26 later neighbors at 120'
print(json.dumps(dict(rows=rows,counts=counts,red120=red,
    rationals=dict(A=rat(A),b=rat(b),pair=rat(4*A))),indent=2))
