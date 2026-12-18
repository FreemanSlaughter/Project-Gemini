"""Shared four-entry masks, independent split labels. Exact geometric and LP replay."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import json,sys
if not __debug__:raise RuntimeError("assertions required")
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from r24_middle import shapes
def read(x):return Q(x['num'],x['den'])
def subs(v):
    for i in range(len(v)+1):yield from combinations(v,i)
def partitions(n):
    if n==0:yield ();return
    b=1<<(n-1)
    for h in partitions(n-1):
        yield h+(b,)
        for i in range(len(h)):
            yield h[:i]+(h[i]|b,)+h[i+1:]
parts=list(partitions(6))
assert len(parts)==len(set(parts))==203
def mass(v,m):return sum(x for i,x in enumerate(v) if m>>i&1)
def low(v):return {m for m in range(64) if 2*mass(v,m)<sum(v)}
def ko(v,L):return sum((-1)**m.bit_count()*(2*mass(v,m)-sum(v)) for m in L)
def rows0(vs,actual,sign):
    rows=[]
    for i,v in enumerate(vs):
        L=low(v)
        assert all(15*mass(v,m)<7*sum(v) or 15*mass(v,m)>8*sum(v) for m in range(64))
        def key(m):
            if actual:return mass(v,m)
            tail=m>>4
            return (m&15,0 if tail==0 else 1 if tail==3 else 2*i+tail+1)
        for h in parts:
            row=defaultdict(int);row[()]=1
            for S in subs(h):
                if sum(S) in L:
                    row[tuple(sorted(map(key,S)))]+=(-1)**len(h)*((-2)**len(S) if sign else 1)
            rows.append(row)
    V=sorted({s for r in rows for s in r})
    if sign:
        for S in V[1:]:
            for J in subs(tuple(range(len(S)))):
                row=defaultdict(int)
                for U in subs(tuple(i for i in range(len(S)) if i not in J)):
                    row[tuple(sorted(S[i] for i in J+U))]+=(-1)**len(U)
                rows.append(row)
    return V,rows
def decode(data,n):
    a=[Q(0)]*n
    for j,u in data:
        assert 0<=j<n and a[j]==0
        a[j]=read(u)
    return a
from r24_middle import shapes
doc=json.loads(Path(__file__).with_suffix('.json').read_text())
fans=defaultdict(dict)
for i,(vertices,F,_) in enumerate(shapes(6,15)):
    u=tuple(map(sum,zip(*vertices)))
    negative=min(ko(v,low(u)) for v in vertices)<0
    for j,k in combinations(range(6),2):
        v=tuple(u[t] for t in range(6) if t not in (j,k))+(u[j],u[k])
        L=low(v)
        core=tuple(sorted(m for m in L if m<16))
        smaller=tuple(sorted(m-16 for m in L if 16<=m<32))
        if smaller in fans[core]:
            old,m,flag=fans[core][smaller]
            assert low(old)==L and flag==negative and m==i
        fans[core][smaller]=(v,i,negative)
assert len(fans)==12
def geometry(vs):
 A=[];b=[]
 for t,v in enumerate(vs):
    for m in sorted(low(v)):
        co=[int(m>>k&1) for k in range(4)]+[0]*len(vs)
        if m&32:co[:4]=[e-1 for e in co[:4]]
        co[4+t]=int(bool(m&16))-int(bool(m&32))
        A.append(co);b.append(7-15*int(bool(m&32)))
    A.append([1]*4+[2*int(l==t) for l in range(len(vs))]);b.append(15)
 for i in range(4+len(vs)):
    row=[0]*(4+len(vs));row[i]=-1
    if i in (1,2,3):row[i-1]=1
    A.append(row);b.append(0 if i in (1,2,3) else -1)
 return A,b
def subsets0(n):
 for m in sorted(range(1,2**n),key=lambda t:-t.bit_count()):
    yield tuple(i for i in range(n) if m>>i&1)

cap=Q(235548,38933)
assert read(doc['ceiling'])==cap
seen=0
for j,(key,dd) in enumerate(fans.items()):
 good=[];excluded=[]
 for d in doc['excluded']+doc['feasible']:
    if d['j']!=j:continue
    h=d['h']
    assert h==sorted(set(h)) and 0<=min(h)<=max(h)<len(dd)
    vs,ids,neg=zip(*[list(dd.values())[i] for i in h])
    A,b=geometry(vs)
    if 'w' in d:
        w=decode(d['w'],len(A))
        if '--red-geometry' in sys.argv and not excluded:w[next(i for i,t in enumerate(w) if t)]=0
        assert min(w)>=0 and sum(w)==1 and sum(x*y for x,y in zip(w,b))<=0
        assert all(sum(x*y for x,y in zip(w,col))==0 for col in zip(*A))
        excluded.append(set(h))
        continue
    pt=list(map(read,d['point']))
    assert len(pt)==4+len(vs) and all(sum(x*y for x,y in zip(pt,r))<t for r,t in zip(A,b))
    good.append(set(h))
    V,rows=rows0(vs,False,True)
    n=len(vs)*203
    p=dict(zip(V,[Q(1)]+decode(d['primal'],len(V)-1)))
    Y=read(d['opt'])
    assert min(p.values())>=0 and Y>=cap
    val=[sum(p[s]*t for s,t in row.items()) for row in rows]
    assert min(val)>=0 and max(val[:n])<=Y and all(val[203*i]==Y for i,g in enumerate(neg) if g)
    if 'dual' in d:
        assert Y==cap
        obj=[rows[203*i] for i,g in enumerate(neg) if g]
        sysrows=[(r,1,0) for r in rows]+[(r,-1,1) for r in rows[:n]]+[(r,1,-1) for r in obj]
        w=decode(d['dual'],len(sysrows))
        if '--red-dual' in sys.argv:w[next(i for i,e in enumerate(w) if e)]=0
        assert min(w)>=0
        out=defaultdict(Q);target=1
        for q,(row,sign,b) in zip(w,sysrows):
            target+=q*b
            if q:
                for m,c in row.items():out[m]+=sign*q*c
        assert target==0 and out[()]==cap and all(out[m]<=0 for m in V[1:]),'dual residual'

        seen+=1
        assert ids==(0,4,8)
        for v,i in zip(vs,(480,720,241)):
            a=(240,250,480,730,i,1450-i)
            assert low(a)==low(v) and ko(a,low(a))<0
            assert max(mass(a,m) for m in low(a))<1470
 for h in subsets0(len(dd)):
    if not any(list(dd.values())[i][2] for i in h):continue
    if any(not (set(t)<=set(u) or set(u)<=set(t)) for t,u in combinations([list(dd)[i] for i in h],2)):continue
    assert any(set(h)<=k for k in good) or any(set(h)>=k for k in excluded)
 assert all(not a<=b for i,a in enumerate(good) for k,b in enumerate(good) if i!=k)
 print(j,len(good),len(excluded))
assert seen==1 and len(doc['feasible'])==32 and len(doc["excluded"])==296
assert 1+1/Q(198 if '--red' in sys.argv else 199,1000)<=cap,'joint ceiling exceeded'
assert Q(797,203)*187897649>737206463
print('PASS',cap,'threshold',1/(cap-1))
