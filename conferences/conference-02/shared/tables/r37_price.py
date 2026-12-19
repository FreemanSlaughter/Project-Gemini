"""Run beside r37_price.json and r37_mark_radius.py. Needs numpy."""
import json
from fractions import Fraction as Q
from pathlib import Path
from math import lcm
import numpy as np
from r37_mark_radius import setup
r=json.loads(Path(__file__).with_suffix('.json').read_text())
V,w,M=setup(20)
A,B,C=r['prices']
S=100000
assert A+S>=B>=4*S and 0<=8*C<=S
a,b,c,d=A-4*C,B-2*C,S+4*C,2*C
def point(word):
    n=len(word)
    return Q(sum(word),n), Q(sum(x*(a*x+b*word[i-1]+c*word[i-2%n]+d*word[i-3%n])
                                 for i,x in enumerate(word)),n)
def certify(m,h):
    K=int(m/(2*a)+Q(1,2))
    L=lcm(m.denominator,h.denominator)
    assert K>=0 and (a+b+c+d)*(K+1)**2*L+abs(m*L)*(K+1)+abs(h*L)<2**49
    x,y,z,u=np.ogrid[:K+1,:K+1,:K+1,:K+1]
    edge=(L*(a*x+b*y+c*z+d*u)-int(m*L))*x-int(h*L)
    assert edge.dtype==np.int64
    P=np.zeros((K+1,)*3,dtype=np.int64)
    for k in range(2000):
        R=(P[:,:,:,None]+edge).min(axis=0)
        if (P<=R).all():return
        P=np.minimum(P,R)
    raise ValueError('no potential')
pts=list(map(point,r['words']))
for (x,y),(u,v) in zip(pts,pts[1:]):
    assert x<u
    m=(v-y)/(u-x)
    certify(m,y-m*x)
def g(x):return x*x+(x%1)*(1-x%1)
def tail(x):
    return (A+S-B)*g(x)+(B-4*S)*g(2*x)/2+(S-8*C)*g(4*x)/2+C*g(8*x)
assert pts[-1][1]==tail(pts[-1][0])
pts.extend((Q(i,8),tail(Q(i,8))) for i in range(int(8*pts[-1][0])+1,161))
Y=list(map(Q,r['marks']))
lower=sum(Y)-Q(31*(A+B),20*S)
F=C1=C2=T=D=0
h={}
for p,(v,mix) in zip(V,r['upper'],strict=True):
    assert p==tuple(v) and sum(Q(*q) for word,q in mix)==1
    mu=Q(10,p[0])
    W=w[p]/mu**2
    rate=sum(y*m.get(p,0) for y,m in zip(Y,M,strict=True))
    def price(x,y):return W*(y+(-A+Q(2,25)*C)*x)/S-rate*x/mu
    vals=[]
    for x,y in pts:
        if x>2*mu:
            vals.append(price(2*mu,y0+(y-y0)*(2*mu-x0)/(x-x0)))
            break
        vals.append(price(x,y))
        x0,y0=x,y
    lower+=min(vals)
    h[p]=0
    for word,q in mix:
        n=len(word)
        prob=Q(*q)/n
        assert prob>=0 and min(word)>=0
        for i,x in enumerate(word):
            y,z,u=(word[(i+j)%n] for j in (1,2,3))
            h[p]+=prob*x/mu
            T+=W*prob*x
            F+=W*prob*x*(x-1)
            C1+=W*prob*x*y
            C2+=W*prob*x*z
            D+=W*prob*(x+y-z-u)**2
    assert 0<=h[p]<=2
assert all(sum(h[p]*v for p,v in m.items())==1 for m in M)
assert F==C1==Q(31,20) and D/(4*T)==Q(1,50)
print('bounds in trillionths',int(10**12*lower),-(-10**12*C2//1))
