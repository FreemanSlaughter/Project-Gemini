"""Exact degree-six certificate for the C126 projection. Run after the twenty-one merger replay."""
import json,sys
from math import comb,prod
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations,combinations_with_replacement
if not __debug__:raise RuntimeError("assertions required")
root=Path(__file__).resolve()
def read(x):return Q(x['num'],x['den'])
def rat(x):return dict(num=x.numerator,den=x.denominator)
def load(name):return json.loads(root.with_name(name+'.json').read_text())
prev=load('r30_chorus_twentyone')
V=read(prev['volume'])
assert V==Q(1,871895390625)
mass=-read(load('r26_chorus_reference')['rationals']['six_signs_lo'])*10**12
tail=read(load('r28_chorus_oneway')['prices_in_trillionths']['tail'])
assert (mass,tail)==(188103549,811778)
rays=[(1,1,1,1,1,1,1),(2,2,2,2,2,2,3),(3,7,7,7,7,7,7),(4,4,4,4,4,5,5),
      (5,5,7,7,7,7,7),(6,6,6,6,7,7,7),(17,17,17,21,21,21,21)]
B=3780
# K and x at the seven vertices, multiplied by B.
data=[]
for i,j in combinations(range(7),2):
    u=[]
    for r in rays:
        assert B%(2*sum(r))==0
        w=[a*(B//sum(r)) for a in r]
        f=w[i]+w[j]
        others=[a for k,a in enumerate(w) if k not in (i,j)]
        H=14*B//15-2*sum(others[-2:])-f
        assert H>=0 and f%2==0
        x=f//2-3*H
        assert -7*B//45<=x<=7*B//45 and 4*B>=12*f
        u.append((4*B-12*f,x))
    data.append(u)
# Homogeneous product over six slots. For degree j choose one K and j of the remaining five x's.
def entry(terms):
    v=0
    for i,(k,x) in enumerate(terms):
        if not k:continue
        e=[1]+[0]*5
        for h,(_,y) in enumerate(terms):
            if h==i:continue
            for t in range(5,0,-1):e[t]+=y*e[t-1]
        v+=k*sum(e[t]*comb(6+t,t)*B**(5-t)*(10//comb(5,t)) for t in range(6))
    return 21*7**6*v
den=2*6*10*B**6
sums=[]
for I in combinations_with_replacement(range(7),6):
    a=sorted(entry([u[i] for i in I]) for u in data)
    assert a[0]>=0 and len(a)==21
    sums.append(sum(a[:5]))
assert len(sums)==924
W=Q(sum(sums),5*den*len(sums))
assert 566316<W<566317
def price(z,clip):
    C=1+1/z
    assert 21*(C-Q(9,2))>=5*C
    gain=42*V*566000*(C-Q(9,2))*10**12
    if clip:gain*=(C-2)/C
    price=(C-2)*mass+tail-gain
    print(z,'clipped' if clip else 'signed',price)
    assert price<737206463,'next lower padding mean fails this comparison'
    return {k:rat(x) for k,x in zip(('z','cap','gain','price'),(z,C,gain,price))}
doc=dict(scope='Common nonnegative half projection. Six-part cap. Prices in trillionths.',
    mean=rat(W),denominator_five_weights=5*den,ordered_sums=sums,
    signed=price(Q(193 if '--red' in sys.argv else 194,1000),False),
    clipped=price(Q(197 if '--red-clip' in sys.argv else 198,1000),True))
out=root.with_suffix('.json')
if '--write' in sys.argv:out.write_text(json.dumps(doc,separators=(',',':'))+'\n')
assert json.loads(out.read_text())==doc
print("PASS",len(sums),W)
