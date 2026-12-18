"""Sharp cell 10 ceiling with macro mergers. All certification uses rational arithmetic."""
from itertools import product
from math import comb
from fractions import Fraction as Q
import sys, json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
flags=sys.argv[1:]
sys.argv=sys.argv[:1]
from r28_chorus_two import rows, atomcheck, dot, incidence
assert __debug__

def rat(v):
    return dict(num=v.numerator,den=v.denominator)

def vertices():
    for k,a,b,c,d,e,f in product(range(4),*[(0,1)]*6):
        x=Q(k,3)
        yield (1,x,Q(comb(k,2),3),int(k==3),a*x+b*(1-x),a*x,e,c*x+d*(1-x),c*x,f)

V=sorted(set(vertices()))
R=sorted(rows)
assert len(V)==160 and len(R)==19
for i,L in [(13,(17,34,4,8)),(15,(9,18,4,32)),(16,(33,2,4,8,16)),(17,(17,2,4,8,32)),(18,(1,2,4,8,16,32))]:
    assert R[i]==(len(L),incidence(L))
for v in V:
    atomcheck(v)
    P=[dot(c,v) for _,c in R]
    W=3*(1188-111*P[13]-232*P[15]+111*P[16]+575*P[17])
    assert W>=max(881*P[18],57*P[18])
    if '--red' in flags:
        assert W-1725*(1-P[17])>=max(881*P[18],57*P[18]),'cannot drop row 17 from the price'
x=Q(5201,10000)
lo=Q(801094655979067,10**15)
hi=lo+Q(3,10**15)
def quartic(t):
    return (881-6651*x)*t**4+(6651*x**4+881)*t-57*(x**4+x)
assert x<lo<hi<1 and quartic(lo)>0>quartic(hi)
assert 4*(881-6651*x)*lo**3+6651*x**4+881<0
# b=824/[2643t^4-57(4t^3 x-x^4)], a=4bt^3, g=1-3bt^4.
def den(u,v):
    return 2643*u**4-57*(4*v**3*x-x**4)
assert den(lo,hi)>0
bl,bh=824/den(hi,lo),824/den(lo,hi)
al,ah=4*bl*lo**3,4*bh*hi**3
gl,gh=1-3*bh*hi**4,1-3*bl*lo**4
assert gl>0 and 1-al+bh<881*gl/57
cl=(1+lo**3)/(x*(hi**3-x**3))
ch=(1+hi**3)/(x*(lo**3-x**3))
def price(C):return 1+C+(6651-881*C)/57
ll,uu=Q(49828738490,10**10),Q(49828738491,10**10)
assert ll<price(ch)<=price(cl)<uu
assert ll<1+al+bl+6651*gl/57<=1+ah+bh+6651*gh/57<uu
# The affine weights are expressed in C. The actual law uses C at the root.
ids=[21,82,86,99,106,144,145]
def weights(C):
    y=Q(107,5000)
    return [(528-67*C)/38,(51*C-390)/19,(105-13*C)/19,
            (35*C-271)/19+y,(376-48*C)/19-y,y,(17*C-130)/38-y]
def coeff(C,i):
    products=[w*dot(R[i][1],V[v]) for w,v in zip(weights(C),ids)]
    U=sum(products[1:5])
    return U,sum(products)-U
for C in (cl,ch):
    assert min(weights(C))>0 and sum(weights(C))==1
    assert coeff(C,18)==(C,(6651-881*C)/57)
    for i in [0,13,15,16,17]:
        assert sum(coeff(C,i))==(-1)**(R[i][0]+1)
# Check all strict rows. Products of interval endpoints bound U*x^j + V*t^j.
margin=Q(1)
for i,(l,c) in enumerate(R):
    for C in (cl,ch):
        U,T=coeff(C,i)
        assert abs(U)*x**16+abs(T)*hi**16<1
        for j in range(16):
            if (j==0 and i in (0,13,15,16,17)) or (i==18 and j in (1,4)):continue
            for t in (lo,hi):
                margin=min(margin,1+(-1)**(l+j)*(U*x**j+T*t**j))
assert margin>Q(1,20)
doc=dict(scope='Cell 10 shared merger and stable padding model, sign means in [5201/10000,1]',
         x=rat(x),root=list(map(rat,[lo,hi])),density=list(map(rat,[ll,uu])),
         vertices=len(V),row_count=len(R),rows=[dict(length=l,coefficients=list(c)) for l,c in R],
         support=[dict(vertex=list(map(rat,V[i])),mean='x' if 1<=k<=4 else 'root',
                       intercept=rat(weights(Q(0))[k]),slope=rat(weights(Q(1))[k]-weights(Q(0))[k]))
                  for k,i in enumerate(ids)],
         denominator=57,positive=881,negative=57,dual_rhs=6651)
p=Path(__file__).with_suffix('.json')
if '--make' in flags:p.write_text(json.dumps(doc,indent=1)+'\n')
assert doc==json.loads(p.read_text())
print('Sharp price strictly between',ll,uu,'with',len(V),'local vertices')
