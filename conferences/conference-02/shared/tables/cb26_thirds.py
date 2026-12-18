"""All 15 mergers at 1/3. Check the high-rank residual on R26 negative six-cells.
Run with r24_middle.py and r26_defect.json on the shared shelf. --red omits one edge.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import json, sys
assert __debug__
root=Path(__file__).resolve().parent
if not (root/'r24_middle.py').exists():
    root=(root/'../../shared/tables').resolve()
sys.path.insert(0,str(root))
from r24_middle import shapes
def rat(x):
    return dict(num=x.numerator,den=x.denominator)
vertices=range(6)
pairs=list(combinations(vertices,2))
original=tuple((i,) for i in vertices)
def project(x,p=None):
    blocks=original if p is None else tuple((i,) for i in vertices if i not in p)+(p,)
    out=Counter()
    for d in range(len(blocks)+1):
        for S in combinations(blocks,d):
            m=15*sum(x[i] for b in S for i in b)
            if m>8*sum(x):continue
            assert m<7*sum(x)
            for t in range(d+1):
                for T in combinations(S,t):
                    out[tuple(sorted(T))]+=(-1)**(d-t)
    return out
def row(x):
    out=project(x)
    for p in pairs:
        if '--red' in sys.argv and p==(4,5):continue
        for T,v in project(x,p).items():
            out[T]-=Q(v,3)
    high=Counter()
    q=0
    for U in combinations(vertices,4):
        if 15*sum(x[i] for i in U)>=7*sum(x):continue
        q+=1
        high[tuple((i,) for i in U)]+=Q(2,3)
        for T in combinations(U,3):
            high[tuple((i,) for i in T)]-=Q(2,3)
        for p in combinations(U,2):
            T=tuple(sorted([p]+[(i,) for i in U if i not in p]))
            high[T]-=Q(1,3)
    assert {T:v for T,v in out.items() if len(T)>=3 and v}==dict(high), 'wrong high-order residual'
    assert sum(out.values())==-4
    return dict(low_quartets=q,absolute_nonempty=rat(sum(abs(v) for T,v in out.items() if T)))
A=row((23,25,44,46,47,70))
assert A==dict(low_quartets=0,absolute_nonempty=rat(58))
W=dict(json.loads((root/'r26_defect.json').read_text())['rows']['6'])
rows=[dict(index=i,**row(list(map(sum,zip(*V))))) for i,(V,_,_) in enumerate(shapes(6,15)) if i in W]
assert len(rows)==10 and [r['index'] for r in rows if not r['low_quartets']]==[1,4,5,10,11]
doc=dict(model='R26 labelled free six-part shapes, no bound on integrated remainder asserted',weight=rat(Q(1,3)),A=A,rows=rows)
# Affine inequalities on 0 < delta < 1/10, 1+2delta < x < (7/2-delta)/2.
# Each coefficient pair denotes constant and derivative in delta.
def add(a,b):return tuple(u+v for u,v in zip(a,b))
def sub(a,b):return tuple(u-v for u,v in zip(a,b))
def at(a,d):return a[0]+a[1]*d
y=(Q(7,2),-1)
s=(1,4)
x=(1,1 if '--red-band' in sys.argv else 2)
edge=add(add(s,y),sub(y,x))
assert edge==(7,0),'a split re-enters the band'
for d in [0,Q(1,10)]:
    a,b,h=at(s,d),at(y,d),at(x,d)
    assert a+4*b==15 and 1<=a<b and 1<=h<b/2 and 2*b<=7
    assert a+b<=7 and a+b+(b-h)<=7 and b+b<=7 and b+b+h>=8
    assert 2*(3*b-3*(a+b))== -6-24*d
doc['limiting_family']=dict(y=list(map(rat,y)),small=list(map(rat,s)),split_infimum=list(map(rat,x)))
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(path.read_text())==doc
print('PASS',A,rows)
