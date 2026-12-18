"""Cell 10, shared conditional sign laws through every merger. No optimizer."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import sys,json
if not __debug__:raise RuntimeError('assertions required')
def rat(x):return dict(num=x.numerator,den=x.denominator)
def subsets(seq):
    for j in range(len(seq)+1):
        yield from combinations(seq,j)
def parts(n):
    if not n:
        yield ()
        return
    b=1<<(n-1)
    for p in parts(n-1):
        yield p+(b,)
        for i,a in enumerate(p):
            yield p[:i]+(a|b,)+p[i+1:]

lengths=[1000*x+(1<<i) for i,x in enumerate([28,32,34,38,39,69])]
mass=[sum(x for i,x in enumerate(lengths) if s>>i&1) for s in range(64)]
assert len(set(mass))==64
assert all(15*abs(2*x-mass[-1])>mass[-1] for x in mass)
def low(S):return 2*mass[sum(S)]<mass[-1]
for i in range(64):
    assert (2*mass[i]<mass[-1])==(i.bit_count() <= (2 if i&32 else 3))
def active(S):
    if any(b.bit_count()>1 for b in S):return Q(0)
    if 32 in S:return Q(2,3)
    return [Q(1),Q(2,3),Q(1,3),Q(0)][len(S)]
def base(S):
    if not S:return Q(1)
    if len(S)>1:return Q(0)
    return Q(1) if S[0]==32 else Q(bool(S[0]&32),2)
def neg(S):
    return Q(all(b.bit_count()==1 and b!=32 for b in S))
def check(S,m):
    probs=[]
    for B in subsets(S):
        U=tuple(i for i in S if i not in B)
        probs.append(sum((-1)**len(D)*m(B+D) for D in subsets(U)))
    assert min(probs)>=0 and sum(probs)==1
def score(S,m):
    return sum((-2)**len(T)*m(T) for T in subsets(S) if low(T))

rows=Counter()
families=list(parts(6))
assert len(set(families))==203
for S in families:
    a,r,n=[score(S,m) for m in (active,base,neg)]
    rows[len(S),a,r,n]+=1
    for T in subsets(S):
        if low(T):
            for m in (base,active,neg):
                check(T,m)
                assert abs(score(T,m))<=1
    if all(low((b,)) for b in S):
        if len(S)<6:assert abs(a)<=Q(23,3)
    else:assert max(abs(a),abs(r),abs(n))<=1
L=tuple(1<<i for i in range(6))
def defects(m):
    a,b,d=[sum(m(S) for S in combinations(L[:5],k)) for k in (1,2,3)]
    return a-2*b+3*d,2*a-3*b+3*d
assert defects(active)==(-Q(10,3),)*2 and defects(base)==(0,0) and defects(neg)==(15,10)
assert [score(L,m) for m in (active,base,neg)]==[Q(59,3),-1,-49]
def bounds(z):
    w=Q(6,59)/z
    v=w/48
    assert 1-w-v>=0
    for l,a,r,n in rows:
        for j in (0,1):
            for amplitude in [w if j==0 else Q(6,59),Q(0)]:
                val=1+(-1)**(l+j)*(a*amplitude+(1-w-v)*r+v*n)
                assert val>=0,(l,a,r,n,j,z,val)
    D=w*Q(59,3)
    assert D==2/z
    H,G=[w*(-Q(10,3))+v*k for k in (15,10)]
    assert H<0 and G<0
    return dict(z=rat(z),w=rat(w),v=rat(v),density=rat(D),H=rat(H),G=rat(G))
tests=[bounds(z) for z in (Q(1,2),Q(5201,10000),Q(71,125),Q(3,5),Q(1))]
assert tests[3]['density']==rat(Q(10,3))
if '--red' in sys.argv:assert (Q(6,59)+Q(1,10000))*score(L,active)<=2,'one padding now has negative density'
if '--red-sign' in sys.argv:assert tests[3]['H']['num']>=0,'negative integrated H survives'
doc=dict(scope='cell 10 local all macro partitions and any fixed infinitesimal padding count',
  lengths=lengths,tests=tests,
  classes=[dict(length=l,active=rat(a),base=rat(r),negative=rat(n),count=c) for (l,a,r,n),c in sorted(rows.items())])
path=Path(__file__).with_suffix('.json')
if '--make' in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(path.read_text())==doc
print('PASS',sum(rows.values()),len(rows),tests[3])
