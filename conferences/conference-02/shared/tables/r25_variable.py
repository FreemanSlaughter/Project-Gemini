"""Span 116 by continuous tail means and a quadratic line perturbation."""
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
b=F(4,5)
A=F(1812,1000)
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
def visit(r,h,c):
    H=F(-(-max(c)*unit//1),unit)
    K=F(rebate(r)*unit//1,unit)
    assert H>0
    top=A+(H*(A-K)-b)**2/(4*b*H)
    if top<F(3999,1000):
        cells.append([r,h,H,K,top])
        return
    assert h>F(1,2**16),(r,h,top,H,K)
    l,rr=split(c)
    visit(r,h/2,l)
    visit(r+h/2,h/2,rr)
rows=[]
payments=[70]*22+[210,500,980,1650]
for d,co in enumerate([[311379,-670756,503966],[345759,-732308,571538],
         [379288,-789335,640634],[410514,-839738,708186],[438669,-882433,771504]],21):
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
size(list(range(117)))
def charge(t,D):
    costs=[payments[min(25,bisect_right(t,x+D)-j-1)] for j,x in enumerate(t) if x<0]
    return sum(sorted(costs,reverse=True)[:25])
counts=[0]*len(primes)
def test(t,i=0):
    counts[i]+=1
    if charge(t,116)<=12000:return
    p=primes[i]
    if len({x%p for x in t})<p:test(t,i+1)
    else:
        for j in range(1,p):test([x for x in t if x%p!=j],i+1)
test(list(range(-116,117)))
red=[-118,-112,-100,-96,-90,-76,-72,-70,-66,-58,-52,-48,-42,-36,-28,-22,-16,-12,-10,-6,0,2,8,12,14,18,20,30,32,42,44,50,54,60,62,68,78,84,90,98,102,104,110]
assert all(len({x%p for x in red})<p for p in primes)
assert max(bisect_right(red,x+118)-j-1 for j,x in enumerate(red))<=25
assert charge(red,118)>12000
if '--red' in sys.argv:assert charge(red,118)<=12000,'incoming total exceeds .012 at 118'
print(json.dumps(dict(rows=rows,counts=counts,red118=red,
    rationals=dict(A=rat(A),b=rat(b),pair=rat(4*A),red_cost=rat(F(charge(red,118),10**6)))),indent=2))
