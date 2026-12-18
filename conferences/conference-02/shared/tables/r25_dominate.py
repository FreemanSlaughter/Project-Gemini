"""Finite support replacement, cycle moments and scalar identities. No LP."""
from collections import Counter
from math import factorial,prod
from fractions import Fraction as F
from pathlib import Path
import sys,json
assert __debug__
def rat(x):
    x=F(x)
    return dict(num=x.numerator,den=x.denominator)
def parts(n,i=1):
    if n==0: yield ()
    for j in range(i,n+1):
        for tail in parts(n-j,j): yield (j,)+tail
def weight(L):
    return F(1,prod(j**u*factorial(u) for j,u in Counter(L).items()))
def run(h):
    n=2*h+1
    T=(h-2,1,1)
    J=(1,)*(h+1) if h%2==0 else (2,)+(1,)*(h-1)
    assert sum(T+J)==n and len(T+J)%2==0 and max(T+J)<h
    assert set(J)<={1,2}
    # Coefficient checks of a(L) - a(replaced L) = m*(Y_h - Y(T)).
    mass=[F(0)]*3
    count=[0]*3
    for C in parts(h+1):
        if len(C)%2: continue
        L=C+(h,)
        m=L.count(h)
        R=tuple(i for i in L if i!=h)+T*m
        assert sum(R)==n and len(R)%2==1 and h not in R
        assert Counter(L+T*m)==Counter(R+(h,)*m)
        assert max(L)==h # ramp equals 2 on this support
        mass[m]+=weight(L)
        count[m]+=1
    assert mass[1]==F(h-2,2*h*h) and mass[2]==F(1,2*h*h)
    E=lambda q:sum(mass[m]*(2*h*m)**q for m in [1,2])
    for q in range(1,9):
        assert E(q)==(2*h)**(q-1)*(1+F(2**q-2,h))
    if '--red' in sys.argv:
        assert E(2)<=2*h,'omitting the doubled-part correction undercounts the second moment'
    assert E(2)==2*h+4
    ramp2=sum(weight(L)*(1+(-1)**len(L)*(1-F(2*sum(i for i in L if i<=h),n)))**2
              for L in parts(n))
    assert ramp2==F(3,2)+F(1,2*n*n)
    for theta in [F(0),F(1,3),F(1,2),F(3,4),F(1)]:
        assert theta**2*E(2)+4*theta*(1-theta)+ramp2*(1-theta)**2==2+(2*h+2)*theta**2-(2-ramp2)*(1-theta)**2
    c=(1-F(2,n-6))*F(h-2,h+4)
    assert 0<c<1
    return dict(n=n,ramp2=rat(ramp2),c=rat(c),fillers=list(J),counts=count[1:],mass=list(map(rat,mass[1:])),
                moments=[rat(E(q)) for q in range(1,9)])
doc=dict(tier='Finite identities only',framework='Additive parity laws, ordinary prefixes of size below h. q=1..8.',
         rows=[run(h) for h in (6,7,8,10,12,15,19)])
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(doc,indent=2)+'\n')
assert doc==json.loads(p.read_text())
print('support checks',sum(sum(r['counts']) for r in doc['rows']))
