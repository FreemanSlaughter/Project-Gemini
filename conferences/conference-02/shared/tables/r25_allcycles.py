"""Necessary degree for a score using all visible sublists on cycle lists."""
import sys,json
from fractions import Fraction as Q
from math import isqrt

def rat(q):
    return {'num':q.numerator,'den':q.denominator}
def cost(d):
    return d+sum((d//j)**2 for j in range(1,d+1))
def margin(r,d,v):
    return 2*(1+v)*cost(d)-(r-d-1)*(1-3*v)
rows=[]
for v in [Q(0),Q(1,5),Q(1,4),Q(1,3)]:
    for r in [10,100,1000,10000,10**6]:
        lo,hi=-1,isqrt(r)+1
        while hi-lo>1:
            k=(hi+lo)//2
            if margin(r,k,v)<0:lo=k
            else:hi=k
        assert margin(r,hi,v)>=0 and (hi==0 or margin(r,lo,v)<0)
        rows.append(dict(r=r,v=rat(v),minimum_degree_not_excluded=hi,
          previous_margin=rat(margin(r,lo,v)) if hi else None,margin=rat(margin(r,hi,v))))
# The derivative bound itself is attained by p(i)=1-2i/N.
N=19
values=[1-Q(2*i,N) for i in range(N+1)]
assert max(map(abs,values))==1
drop=N*(values[0]-values[1])
assert drop==2
if '--red' in sys.argv:
    assert drop<=1,'linear score saturates the factor two'
print(json.dumps(dict(tier="Exact finite necessary conditions",framework="All cycle lengths, signed score P=U-V",
    red_derivative_magnitude=rat(drop),rows=rows),indent=2))
