"""Cardinality-only low parity projections through seven. Exact rational checks."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
from itertools import combinations
import json,sys
from r24_middle import shapes
assert __debug__
def rat(x):return dict(num=x.numerator,den=x.denominator)
def pack(L):return list(map(rat,L))
def giant(c,t):
    return 1+(-1)**(t+1)*sum(comb(t,i)*c[i] for i in range(t+1))
def counts(k,H,h):
    return {3:[1,3],4:[1,4,3],5:[1,5,10-H,H],6:[1,6,15-H,10,H],7:[1,7,21-H,35-h,h,H]}[k]
def balanced(c,k,H=0,h=0):
    return 1+(-1)**k*sum(x*y for x,y in zip(c,counts(k,H,h)))
def verify(c,last):
    a=[giant(c,t) for t in range(last)]
    assert a[0]==0 and min(a)>=0
    rows={}
    for k in range(3,last+1):
        r=[balanced(c,k,H,h) for H in range(k if k>=5 else 1) for h in range(36 if k==7 else 1)]
        assert min(r)>=0
        rows[str(k)]=dict(min=rat(min(r)),max=rat(max(r)))
    return dict(coefficients=pack(c),giant=pack(a),balanced=rows)
c=list(map(Q,[1,'-4/5','2/5','2/5','-26/25',0,0]))
d=list(map(Q,[1,'-4/5','2/5','-2/25','-2/25',0,0]))
a=verify(c,6);b=verify(d,7)
parity=[Q(1)]+[Q(0)]*6
verify(parity,7)
assert all(balanced(parity,6,H)==2 for H in range(6))
assert balanced(c,7)==Q(-84,5)
assert balanced(d,6)==Q(12,5)
for parts,H,h in [([1]*7,0,0),([39]+[10]*6,0,15)]:
    assert [sum(2*sum(J)>sum(parts) for J in combinations(parts,j)) for j in [2,3]]==[H,h]
dual=[]
for H in range(6):
    # 6c1+(15-H)c2+10c3+Hc4 <= linear combination of nonpositive rows
    x=Q(H,15);y=Q(10-20*x,35);z=9-Q(8*H,5)
    v=Q(-1,2)+Q(3*H,5)
    assert min(x,y,z)>=0
    assert [7*x+7*y+z/2+v,21*x+21*y+z,20*x+35*y,15*x]==[6,15-H,10,H]
    assert v>=0 if H else v==-Q(1,2)
    assert balanced(d,6,H)==Q(12,5)-Q(12,25)*H
    dual.append(dict(H=H,weights=pack([x,y,z/2]),remaining=rat(v)))
root=Path(__file__).resolve().parent
if not (root/'r26_chorus_reference.json').exists():root=root.parents[2]/'shared/tables'
R=json.loads((root/'r26_chorus_reference.json').read_text())['rationals']
def ref(i,s):
    q=R['six'+str(i)+'_'+s]
    return Q(q['num'],q['den'])
net=Q(0);cells=[]
assert R['negative']==rat(Q(188104964,10**12))
raw=-2*Q(188104964,10**12)
for i,(V,F,_) in enumerate(shapes(6,15)):
    H=0
    for j,k in combinations(range(6),2):
        values=[Q(15*(v[j]+v[k]),sum(v)) for v in V]
        assert max(values)<=7 or min(values)>=8
        H+=min(values)>=8
    p=balanced(c,6,H)
    assert p==Q(36,5)-Q(36,25)*H
    K=ref(i,'hi')
    net-=p*K
    cells.append(dict(cell=i,H=H,price=rat(-p*K)))
assert -raw<Q(377,10**6) and net+raw>Q(9,10000)
assert Q(2,5)*Q(188104964,10**12)<Q(753,10**7)<Q(737206463,10**12)
print(net,raw,net+raw)
data=dict(scope='Order-only projected density through six vs seven. No global law.',six=a,seven=b,dual=dual,cells=cells,net=rat(net),net_after_two=rat(net+raw),red=rat(balanced(c,7)))
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(data,indent=1)+'\n')
assert data==json.loads(p.read_text())
if '--red' in sys.argv:assert balanced(c,7)>=0,'seven equal pieces break the six-part profile'
