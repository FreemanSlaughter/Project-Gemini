"""Exact chamber and price replay. No optimization packages."""
from fractions import Fraction as Q
from pathlib import Path
from itertools import combinations
from math import factorial,prod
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
        if k in (8,10):
            # Blocks of adjacent sorted coordinates, ending at the selected maxima.
            options=[]
            for S in low:
                if k-1 not in S:continue
                ends=[i+1 for i in sorted(S)]
                sizes=[v-u for u,v in zip([0]+ends,ends)]
                assert all(15*sum(v[i] for i in S)<=7*sum(v) for v in V)
                options.append((prod(factorial(t) for t in sizes),sizes))
            cases.append([index,*min(options)])
            continue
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
            assert all(r in (0,(-1)**len(T)) and (not r or len(T)<=3) for r,T in zip(residual,low))
            assert sum(r<0 for r in residual)<=16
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
caps={k:max(cost for _,cost,_ in cells[str(k)]) for k in [8,10]}
assert caps=={8:576,10:144}
tail=sum((caps[k]-2)*tails[k] for k in (8,10))
assert tail==811778
base=(A-B)*Q(77,20)+4*(B-C)+7*C
eps=Q(1,2000 if '--red' in sys.argv else 2500)
if '--red-group' in sys.argv:
    # All permutations in a single block. Valid but far too expensive.
    tail=sum((factorial(k)-2)*tails[k] for k in (8,10))
total=base+16*A*eps+tail
assert total<target,("price exceeds threshold in trillionths",total-target)
doc=dict(scope='One-sided lower bounds on c through arity four. Tail by cycles.',
    cases=cells,tail_fields=['id','group_factorial_product','block_sizes'],
    prices_in_trillionths=dict(six_base=rat(base),six_surcharge=rat(16*A*eps),
        tail=rat(Q(tail)),total=rat(total),margin=rat(target-total)),tolerance=rat(eps))
path=Path(__file__).with_suffix('.json')
if '--make' in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(path.read_text())==doc
print('PASS',total,target-total)
