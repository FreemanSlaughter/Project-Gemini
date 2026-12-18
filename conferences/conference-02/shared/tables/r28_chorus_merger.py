"""Verify exact primal and dual optima for the independent six-list merger tests."""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import json,sys
if not __debug__:raise RuntimeError("assertions required")
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from r24_middle import shapes,tri,clip,det,prod
def read(x):return Q(x['num'],x['den'])
def load(n):return json.loads((root/n).read_text())
def subsets(v):
    for i in range(len(v)+1):yield from combinations(v,i)
def partitions(n):
    if not n:
        yield ();return
    b=1<<(n-1)
    for h in partitions(n-1):
        yield h+(b,)
        for i in range(len(h)):yield h[:i]+(h[i]|b,)+h[i+1:]
parts=list(partitions(6))
assert len(set(parts))==203 and parts[0]==(1,2,4,8,16,32)
def decode(data,n):
    out=[Q(0)]*n
    for i,x in data:
        assert 0<=i<n and out[i]==0
        out[i]=read(x)
    return out
def check(L,d,sign):
    V=sorted({S for h in parts for S in subsets(h) if sum(S) in L})
    idx={S:j for j,S in enumerate(V)}
    # Column 0 is the constant. Each dictionary is a nonnegative row.
    rows=[]
    for h in parts:
        row={0:1+(-1)**len(h)}
        for S in subsets(h):
            if S and S in idx:
                row[idx[S]]=(-1)**len(h)*((-2)**len(S) if sign else 1)
        rows.append(row)
    if sign:
        for S in V[1:]:
            for B in subsets(S):
                rows.append({idx[T]:(-1)**(len(T)-len(B)) for T in subsets(S) if set(B)<=set(T)})
    x=[Q(1)]+decode(d['primal'],len(V)-1)
    w=decode(d['dual'],len(rows))
    opt=read(d['opt'])
    if '--red' in sys.argv:opt+=Q(1,1000)
    if '--red-dual' in sys.argv:w[next(i for i,t in enumerate(w) if t)]=Q(0)
    assert min(w)>=0 and (not sign or min(x)>=0)
    val=[sum(x[i]*a for i,a in r.items()) for r in rows]
    assert min(val)>=0 and val[0]==opt,'primal infeasible or unattained'
    w[0]+=1
    out=[Q(0)]*len(V)
    for t,r in zip(w,rows):
        for i,a in r.items():out[i]+=t*a
    assert out[0]==opt and all(a<=0 if sign else a==0 for a in out[1:]),'dual residual'
    assert max(val[:203])==opt
    return opt
doc=load('r28_chorus_merger.json')['cells']
ref=load('r26_chorus_reference.json')['rationals']
def lower(V,F,K):
    P,R=clip(V,F,lambda v:-K(v))
    t=Q(0)
    for T in tri(P,R,6):
        vol=Q(det(T),prod(sum(v) for v in T)*120)
        avg=[sum(Q(x,sum(v)) for x,v in zip(col,T)) for col in zip(*T)]
        for v in T:
            val=-Q(K(v),sum(v))
            assert val>=0
            t+=vol*val*7**6/(6*prod(z+Q(y,sum(v)) for y,z in zip(v,avg)))
    return (t*10**12)//1
bounds=[]
mass_lo=0
for i,(V,F,_) in enumerate(shapes(6,15)):
    u=list(map(sum,zip(*V)))
    def mass(v,m):return sum(x for j,x in enumerate(v) if m>>j&1)
    L={m for m in range(64) if 15*mass(u,m)<7*sum(u)}
    def K(v):return sum((-1)**m.bit_count()*(2*mass(v,m)-sum(v)) for m in L)
    if min(map(K,V))>=0:continue
    plain,sign=[check(L,doc[str(i)][tag],tag=='sign') for tag in ('plain','sign')]
    floor=max(Q(0),-read(ref['six%d_hi'%i]))
    assert sign>=Q(20,3)
    mass_lo+=floor*10**12
    if i==8:
        assert floor==0 and lower(V,F,K)>=462145
        mass_lo+=462145
    bounds.append((sign-2)*floor)
    print(i,plain,sign)
assert len(bounds)==len(doc)==10
total=sum(bounds)
assert total>Q(737206463,10**12)
print('PASS. Independent signed six excess floor, trillionths',int(total*10**12))

z=Q(204 if '--red-mean' in sys.argv else 203,1000)
cap=1+1/z
assert mass_lo==187897649
assert 2<cap<=Q(20,3)
assert (cap-2)*mass_lo>737206463,'mean no longer clears threshold'
mass_hi=-read(ref['six_signs_lo'])*10**12
assert mass_hi==188103549 and mass_hi*Q(199,51)+811778<737206463
print('PASS independent padding',mass_lo,cap)
