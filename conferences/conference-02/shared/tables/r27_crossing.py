"""Rational moving cutoff quadrature on the giant region. See r27_crossing.md."""
from fractions import Fraction as Q
from functools import cache
from math import factorial as fac,comb,prod
from pathlib import Path
import sys,json
assert __debug__
H=Q(1,2)

def frac(x):return dict(num=x.numerator,den=x.denominator)

# Polynomial in t=sum z_i^2 and u=sum z_i^4, four residual proportions.
def add(*ps):
    r={}
    for p in ps:
        for ij,x in p.items():r[ij]=r.get(ij,0)+x
    return {ij:x for ij,x in r.items() if x}

def scale(p,c):return {ij:x*c for ij,x in p.items() if x*c}

def mul(p,q):
    r={}
    for (i,j),x in p.items():
        for (a,b),y in q.items():r[i+a,j+b]=r.get((i+a,j+b),0)+x*y
    return r

@cache
def raw(k,i,j):
    if k==1:return fac(2*i+4*j)
    return sum(comb(i,a)*comb(j,b)*fac(2*a+4*b)*raw(k-1,i-a,j-b)
               for a in range(i+1) for b in range(j+1))

def mean(p):
    return sum(x*Q(6*raw(4,i,j),fac(3+2*i+4*j)) for (i,j),x in p.items())

def at(ps,y):
    r={}
    for p in reversed(ps):r=add(mul(r,y),p)
    return r

one={(0,0):Q(1)}
t={(1,0):Q(1)}
u={(0,1):Q(1)}
def const(x):return scale(one,x)
assert mean(t)==Q(2,5) and mean(u)==Q(4,35) and mean(mul(t,t))==Q(6,35)

def check(ps,is8):
    tests=0
    for n in range(9,20):
        for r in range(4,(n+1)//2):
            for a in range(1,r//4+1):
                for b in range(a,(r-a)//3+1):
                    for c in range(b,(r-a-b)//2+1):
                        p=[a,b,c,r-a-b-c]
                        terms=[(0,1)]
                        for j in p:terms+=[(i+j,-s) for i,s in terms]
                        def g(i):
                            v=(H-Q(i,n))**2
                            return v*(Q(31,16)+v*(Q(-23,8)+v*(3-v))) if is8 else v*(Q(15,8)+v*(Q(-5,2)+2*v))
                        actual=sum(s*g(i) for i,s in terms)*Q(n**4,prod(p))
                        z=[Q(i,r) for i in p]
                        T=sum(w*w for w in z)
                        U=sum(w**4 for w in z)
                        pred=sum(v*T**i*U**j for (i,j),v in at(ps,const(Q(r,n))).items())
                        assert pred==actual,(p,n,pred,actual)
                        tests+=1
    return tests

def price(is8):
    if is8:
        ps=[const(96),const(-120),add(const(-360),scale(t,-120)),add(const(420),scale(t,420)),
            add(const(-105),scale(t,-210),scale(mul(t,t),-35),scale(u,0 if '--red' in sys.argv else 14))]
        m,D=75,198
    else:
        ps=[const(120),const(-360),add(const(180),scale(t,60))]
        m,D=120,180
    tests=check(ps,is8)
    # Initial h = 1/2 - Y. The interpolated replacement below uses 1/14.
    h=scale(at(ps,const(H)),Q(-1,D))
    assert Q(9,D)<=Q(1,16) if is8 else Q(45,4*D)<=Q(1,16)
    if not is8 and '--red-linear' not in sys.argv:
        # Interpolate h=1/2-2/(3+sqrt(3-2t)) at five rational nodes.
        from math import isqrt
        nodes=[Q(i,16) for i in (4,6,8,12,16)]
        h={}
        for a in nodes:
            v=Q(isqrt((3-2*a)*10**22//1),10**11)
            term=const(H-2/(3+v))
            for b in nodes:
                if b!=a:term=mul(term,scale(add(t,const(-b)),1/(a-b)))
            h=add(h,term)
        # Bernstein coefficients on [1/4,1].
        for k in range(5):
            b=sum(c*comb(i,j)*Q(1,4)**(i-j)*Q(3,4)**j*Q(comb(k,j),comb(4,j))
                   for (i,_),c in h.items() for j in range(min(i,k)+1))
            assert 0<=b<=Q(1,14),b
    Y=add(const(H),scale(h,-1))
    R=at(ps,Y)
    error=mean(mul(R,R))/(8*m)
    # I = integral y^3 F(y)/(1-y) dy, 0..1/2.
    # Mean I to absolute error <= sum |coeff| 2^-64.
    log2lo=sum(H**i/i for i in range(1,65))
    whole=sum(mean(p)*(log2lo-sum(H**i/i for i in range(1,j+4))) for j,p in enumerate(ps))
    logerr=sum(abs(mean(p)) for p in ps)*H**64
    # Subtract the terminal interval, expanding 1/(1/2+w) in w.
    forms=[{}]*3+ps
    M=12
    hp=[one]
    for i in range(M+len(forms)):hp.append(mul(hp[-1],h))
    tail=Q(0)
    for l,p in enumerate(forms):
        for j in range(l+1):
            q=comb(l,j)*H**(l-j)*(-1)**j
            tail+=q*sum(Q(2*(-2)**i,i+j+1)*mean(mul(p,hp[i+j+1])) for i in range(M))
    # |F|<=500, w<=1/14. The reciprocal remainder <=2*(1/7)^M.
    assert sum(sum(abs(c) for c in p.values())*H**i for i,p in enumerate(ps))<=500
    err=logerr+Q(500*2,8*14*7**M)
    lo=(whole-tail-err)/144
    hi=(whole-tail+err+error)/144
    N=10**10
    l=Q(lo*N//1,N); r=Q(-((-hi*N)//1),N)
    print('degree',8 if is8 else 6,tests,l,r,'times 10^10',l*N,r*N, 'width', (r-l)*N)
    assert 0<l<r and r-l<Q(1,10**6)
    if not is8:assert Q(1831009,10**9)<=l<r<=Q(1833709,10**9) and r-l<=Q(1,10**7)
    return dict(count=tests,m=m,h=[dict(i=i,j=j,coef=frac(x)) for (i,j),x in h.items()],lo=frac(l),hi=frac(r),residual2=frac(mean(mul(R,R))))
data=dict(scope='Positive charge on giant k=5 sector only, unscaled.',degree8=price(True),beta02=price(False))
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(data,indent=2)+'\n')
assert json.loads(p.read_text())==data
