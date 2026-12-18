"""Exact certificate for eighteen identical inputs at strict capacity 100."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json, sys
assert __debug__
def q(x):
    return dict(num=x.numerator,den=x.denominator)
def check():
    mass=(29,25,20)
    fee=(Q(29,3),Q(121,18),Q(29,6))
    if '--red' in sys.argv:
        fee=fee[:2]+(Q(5),)
    def dot(a,b):
        return sum(x*y for x,y in zip(a,b,strict=True))
    demand=(18,36,18)
    assert 17*100<dot(mass,demand)==18*99
    tight=[]
    count=0
    for row in product(*(range(1+99//x) for x in mass)):
        if not 0<dot(row,mass)<100:continue
        count+=1
        p=max(x for x,m in zip(mass,row) if m)
        assert dot(row,fee)<=p, (row,dot(row,fee),p)
        if dot(row,fee)==p:tight.append(row)
    assert tight==[(0,3,1),(2,0,2),(3,0,0)]
    solutions=[]
    for v in product(range(13),range(10),range(7)):
        if tuple(dot(v,c) for c in zip(*tight))==demand:solutions.append(v)
    assert solutions==[(12,3,4)]
    d=sum(solutions[0])
    assert d==19 and dot(solutions[0],(25,29,29))==dot(demand,fee)==503
    if '--red-count' in sys.argv:
        assert d<=18,('forced count',d)
    return dict(strict_capacity=100,masses=mass,demand=demand,fees=list(map(q,fee)),
                types_checked=count,tight=tight,multiplicities=solutions[0],
                initial_peak_sum=18*29,optimum=503,slot_ratio=q(Q(d,18)))
data=check()
path=Path(__file__).with_suffix('.json')
raw=json.dumps(data,indent=2)+'\n'
if '--write' in sys.argv:path.write_text(raw)
assert raw==path.read_text()
print('Verified',data)
