"""Exhaust the projection check. --red includes both endpoints of edge zero."""
from fractions import Fraction as F
from itertools import product
from math import prod
import sys,json
pairs=[(F(1,3),F(1,4)),(F(1,2),F(1,2)),(F(1,7),F(3,5))]
def law(p,q,ind):
    a=p*q if ind else 0
    return (1-p-q+a,p-a,q-a,a)
def projection(mask,ind):
    ans={}
    for xs in product(range(4),repeat=len(pairs)):
        key=tuple(v&m for v,m in zip(xs,mask))
        ans[key]=ans.get(key,0)+prod(law(p,q,ind)[v] for (p,q),v in zip(pairs,xs))
    assert min(ans.values())>=0 and sum(ans.values())==1
    return ans
def rat(x):return dict(num=x.numerator,den=x.denominator)
if __name__=='__main__':
    masks=list(product(range(3),repeat=len(pairs)))
    if '--red' in sys.argv:masks.insert(0,(3,0,0))
    for m in masks:
        a,b=projection(m,True),projection(m,False)
        assert a==b,('joint endpoint probe',m,a[(3,0,0)],b[(3,0,0)])
    red=(3,0,0)
    assert projection(red,True)[red]==F(1,12) and projection(red,False)[red]==0
    print(json.dumps(dict(tier="Exact rational finite model",framework="Three independent gap-two edges",
       masks=len(masks),rationals=dict(independent11=rat(F(1,12)),deleted11=rat(F(0)),**{
       f'{j}_{s}':rat(t) for j,pair in enumerate(pairs) for s,t in zip('pq',pair)})),indent=2))
