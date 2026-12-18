"""Exact chamber and price replay. No optimization packages."""
from fractions import Fraction as Q
from pathlib import Path
from itertools import combinations
from math import comb
import sys,json
if not __debug__:raise RuntimeError("assertions required")
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from r24_middle import shapes
def rat(q):
    return dict(num=q.numerator,den=q.denominator)
def price(k):
    cases=[]
    for index,(V,F,_) in enumerate(shapes(k,15)):
        A=list(map(sum,zip(*V)))
        low=[]
        for d in range(k+1):
            for S in combinations(range(k),d):
                if 15*sum(A[i] for i in S)<7*sum(A):
                    low.append(frozenset(S))
        def kernel(v):
            return sum((-1)**len(S)*(2*sum(v[i] for i in S)-sum(v)) for S in low)
        if min(map(kernel,V))>=0:continue
        counts=[sum(len(S)==i for S in low) for i in range(k+1)]
        assert max(map(len,low))<=6
        if k==6:
            quads=[S for S in low if len(S)==4]
            assert len(quads)<=2 and max(map(len,low))<=4
            rows=quads[:]
            if len(quads)==2:
                common=quads[0]&quads[1]
                assert len(common)==3
                rows.append(common)
            # E minus the giant rows in the nonnegative b coordinates
            residual=[(-1)**len(T)-sum((-1)**(len(S)-len(T)) for S in rows if T<=S) for T in low]
            assert all(r<=0 or len(T) in (0,2) for T,r in zip(low,residual))
            plus=[sum(max(0,r) for T,r in zip(low,residual) if len(T)==d) for d in (0,2)]
            assert plus==[[1,15],[0,8],[0,4]][len(quads)]
        cases.append([index,counts])
    return cases
cells={str(k):price(k) for k in (4,6,8,10)}
assert [len(v) for v in cells.values()]==[0,10,5,3]
a=json.loads((root/'r26_chorus_reference.json').read_text())['rationals']
def read(key):
    return Q(a[key]['num']*10**12,a[key]['den'])
tails={t[0]:t[4] for t in json.loads((root/'cb25_centroid.json').read_text())['rows']}
assert all(v==0 for k,v in tails.items() if k>10)
A=-read('six_signs_lo')
def upper(r):
    return A-sum(max(0,-read(f'six{j}_hi')) for j,c in cells['6'] if c[4]<r)
B,C=upper(1),upper(2)
assert (A,B,C)==(188103549,49272357,1139484)
target=10**12*Q(14,100)-40020915000-read('positive')-read('negative')
assert target==737206463
def result(x,y):
    b=[x,2+x,y]
    for i in range(3,7):
        b.append(2+sum(comb(i,j)*b[j] for j in range(i) if (i-j)%2))
    costs=[x+15*y,2+8*y,6+4*y]
    assert costs==sorted(costs)
    six=(A-B)*costs[0]+(B-C)*costs[1]+C*costs[2]
    tail=Q(0)
    for k in (8,10):
        maxcounts=[max(c[j] for i,c in cells[str(k)]) for j in (0,2,4,6)]
        assert maxcounts=={8:[1,28,35,1],10:[1,45,210,28]}[k]
        tail+=tails[k]*sum(c*w for c,w in zip(maxcounts,b[::2]))
    assert six+tail<target,('lost the C126 price',six+tail-target)
    return dict(bounds=list(map(rat,b)),six_costs=list(map(rat,costs)),six=rat(six),
                tail=rat(tail),total=rat(six+tail),margin=rat(target-six-tail))
main=result(Q(101,1000) if '--red' in sys.argv else Q(1,10),
            Q(251,1000) if '--red-triple' in sys.argv else Q(1,4))
triple=result(Q(0),Q(0))
doc=dict(scope='Conditional projected C126 excess in trillionths',negative_cells=cells,
         six_mass_bounds=list(map(rat,[A,B,C])),threshold=rat(target),main=main,triple=triple)
path=Path(__file__).with_suffix('.json')
if '--make' in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(path.read_text())==doc
print('PASS',main['total'],main['margin'],triple['total'])
