"""Nonnegative line weights for the inequality of Polymath8b Prop 38.
All numerical enclosures use rational arithmetic, no floating point.
"""
from fractions import Fraction as F
import json,sys
from functools import lru_cache
def rat(x):return dict(num=str(x.numerator),den=str(x.denominator))
@lru_cache(maxsize=50000)
def logbr(x):
    x=F(x)
    assert x>=1
    def sm(z):
        t=(z-1)/(z+1)
        a=sum(2*t**j/j for j in range(1,16,2))
        return a,a+2*t**17/(17*(1-t*t))
    n=0
    while x>=2:x/=2;n+=1
    return tuple(a+n*b for a,b in zip(sm(x),sm(F(2))))
def pars(d):
    e,c,D,s,m=next(z for cap,z in [
        (8,(1300,1700,3000,700,1120)),(16,(1240,1560,2500,650,1050)),
        (36,(1200,1430,2300,700,1020)),(72,(1150,1300,2000,730,1006)),
        (99,(1120,1235,2000,745,1003))] if d<=cap)
    return tuple(F(t,1000) for t in (e,c,D,s,m))
def line(d,h,l,u,side=1,cap=True):
    E,C,D,s,m=pars(d)
    def J(c,r,x,y):
        x=max(x,r)
        if y<=x:return F(0)
        return c*d/(d-1)*logbr(1+(d-1)*(y-x)/(c-r+(d-1)*(x-r)))[side]
    p=J(E,l,0,s)+J(C,min(u,max(s,l)),s,1)
    stop=1+u if cap else 100
    x=min(m,stop,max(F(1),u+((d/h-1)*D+u)/(d-1)))
    first=J(D,u,1,x)-h*(x+1)
    if stop<=m:return p+first
    y=min(stop,max(m,u*h/(h-1)))
    second=J(D,u,1,m)+(y-m)+u*logbr((y-u)/(m-u))[side]-h*(y+1)
    return p+max(first,second)
def cert(d):
    h=F((logbr(2*d-1)[0]*d*10**6)//(2*d-2),10**6)
    assert h>1
    leaves=[]
    def recurse(l,u):
        upper=line(d,h,l,u)
        if upper<0:
            leaves.append((l,u,upper))
            return
        assert u-l>F(1,2**16),('interval unresolved',d,l,u)
        a=(u+l)/2
        recurse(l,a);recurse(a,u)
    recurse(F(0),F(1))
    assert leaves[0][0]==0 and leaves[-1][1]==1 and all(a[1]==b[0] for a,b in zip(leaves,leaves[1:]))
    v=max(x[2] for x in leaves)
    hi=F(-((-v*10**10)//1),10**10)
    assert hi<0
    return dict(d=d,h=rat(h),upper=rat(hi),leaves=len(leaves),depths=[(x[1]-x[0]).denominator.bit_length()-1 for x in leaves])
def large():
    a,g,b=F(46,10),F(693,1000),F(127,100)
    assert logbr(2)[0]>g and logbr(3)[0]>F(109,100)
    assert logbr(100)[0]>a and 100*logbr(100)[1]/99**2<F(48,1000)
    assert 2*g*(a-1)/(a-g)>b
    # derivative lower bounds
    t=b-F(1,3)
    bounds=[]
    pts=list(map(F,['0','.5','1','1.5','2','2.5','2.75','3']))
    for l,u in zip(pts,pts[1:]):
        D=logbr(1+t*u)[0]/u-F(2,3)+max(0,(a-F(2,3))*l-1)*(b-1)/((1+2*u/3)*(1+t*u))
        assert D>F(1,100)
        bounds.append(F((10**6*D)//1,10**6))
    ell=F(109,100)
    end=F(2,3)-ell+F(48,1000)*(2-ell)+(1-g)/(1-(1-g)/(a-1))
    assert end<F(-1,25)
    return dict(derivative=[rat(x) for x in bounds],endpoint=rat(end))
def main():
    fail=line(3,3*logbr(5)[1]/4,F(1),F(1),0,False)
    assert fail>0
    if '--red' in sys.argv:assert fail<0,'removing full weight on unique lines fails at d=3,r=1'
    assert logbr(3)[0]>1
    L=large()
    rows=[cert(d) for d in range(3,100)]
    return dict(tier='Elementary',framework='Polymath8b Proposition 38, eligible lines only',
        note='Depths give each leaf width 2^-depth consecutively from 0. Red disables unique-slot rule. Large derivative bounds in the order of drafts/echo-repair.md.',
        rationals=dict(red=rat(fail),**{'derivative'+str(i):v for i,v in enumerate(L['derivative'])},endpoint=L['endpoint']),
        rows=rows)
if __name__=='__main__': print(json.dumps(main(),separators=(',',':')))
