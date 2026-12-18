"""Two-frequency macro witness on a separated cell-10 patch. Exact endpoint replay."""
from fractions import Fraction as Q
from pathlib import Path
from itertools import combinations
import sys,json
assert __debug__
def subsets(seq):
    for j in range(len(seq)+1):
        yield from combinations(seq,j)
def partitions(n):
    if n==0:
        yield ()
        return
    for p in partitions(n-1):
        bit=1<<(n-1)
        yield p+(bit,)
        for i in range(len(p)):
            yield p[:i]+(p[i]|bit,)+p[i+1:]
def typ(S):
    return tuple(sorted((b&31).bit_count()+(6 if b&32 else 0) for b in S))
types=[(),(1,),(1,1),(1,1,1),(2,),(1,2),(3,),(6,),(1,6),(7,)]
def rat(v):
    return dict(num=v.numerator,den=v.denominator)
lengths=[28001,32002,34004,38008,39016,69032]
m=[sum(v for i,v in enumerate(lengths) if j>>i&1) for j in range(64)]
assert len(set(m))==64
assert all(15*abs(2*s-m[-1])>m[-1] for s in m)
assert min(lengths)*15>m[-1]
def low(S): return 2*m[sum(S)]<m[-1]
def incidence(p):
    c=[0]*10
    for S in subsets(p):
        assert low(S)==(typ(S) in types)
        if low(S): c[types.index(typ(S))]+=(-2)**len(S)
    return tuple(c)
def dot(c,v):return sum(x*y for x,y in zip(c,v,strict=True))
rows={}
parts=list(partitions(6))
assert len(set(parts))==len(parts)==203
for p in parts:
    assert sum(p)==63
    rows[len(p),incidence(p)]=p
    for S in subsets(p):
        if low(S):assert incidence(S)==incidence(S+(63-sum(S),))
assert len(rows)==19
def atomcheck(T):
    for C in types:
        masses=[]
        for B in subsets(tuple(range(len(C)))):
            rest=tuple(i for i in range(len(C)) if i not in B)
            masses.append(sum((-1)**len(U)*T[types.index(tuple(sorted(C[i] for i in B+U)))] for U in subsets(rest)))
        assert min(masses)>=0 and sum(masses)==T[0]
def run(z,red=False):
    f=6/(59*z)
    u=[1-f,(1-f)/3,(1-f)/30-f/40,0,0,0,0,0,0,0]
    v=[Q(1),Q(2,3),Q(1,3),0,0,0,0,Q(2,3),Q(2,3),0]
    assert 0<f<1
    atomcheck(u);atomcheck(v)
    A,B,D=5*v[1],10*v[2],10*v[3]
    assert A-2*B+3*D==2*A-3*B+3*D==-Q(10,3)
    c=incidence((1,2,4,8,16,32))
    assert dot(c,v)==Q(59,3) and dot(c,u)==-1
    assert 1+dot(c,u)+f*dot(c,v)==2/z
    assert dot(c,u)+z*f*dot(c,v)==1
    merge=incidence((3,4,8,16,32))
    margin=1-dot(merge,u)-f*dot(merge,v)
    assert margin==Q(8,5)-Q(239,30)*f
    if red:
        assert margin==-Q(6,295)
        assert margin>=0,'one merged pair gives negative unpadded density'
    for l,c in rows:
        X=dot(c,u);Y=f*dot(c,v)
        assert abs(X)<=1
        assert 1+(-1)**l*(X+Y)>=0
        assert 1-(-1)**l*(X+z*Y)>=0
    return dict(z=rat(z),f=rat(f),density=rat(2/z),pair_margin=rat(margin),base=list(map(rat,u)),conditional=list(map(rat,v)))
doc=dict(scope='Cell 10 local macro mergers and all stable padding counts. Two tiny frequencies.',
         lengths=lengths,types=list(map(list,types)),rows=len(rows),partitions=len(parts),
         examples=[run(z) for z in (Q(239,472),Q(13,25),Q(3,5),Q(1))],
         conditional_price=rat(Q(59,3)),red=rat(-Q(6,295)))
path=Path(__file__).with_suffix('.json')
if '--make' in sys.argv:path.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(path.read_text())==doc
if '--red' in sys.argv:run(Q(1,2),True)
print('PASS',len(parts),len(rows),Q(944,239))
