"""Three aligned completions of one core. Rational primal and dual replay."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import json,sys
if not __debug__:raise RuntimeError("assertions required")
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

d=json.loads(Path(__file__).with_suffix('.json').read_text())
core=(24001,25003,48009,73027)
r=315000-sum(core)
vs=[core+(t,r-t) for t in (48045,48045+core[2]-core[0],24093)]
# Formal affine forms on (constant,c1,c2,c3,c4,x,y). Check no accidental coincidences.
def form(i,m):
    a=int(bool(m&16));b=int(bool(m&32));t=a-b
    u=[int(bool(m&(1<<j)))-b for j in range(4)]
    if i==1:u[2]+=t;u[0]-=t
    return (b,*u,t if i!=2 else 0,t if i==2 else 0)
seen={}
for i,v in enumerate(vs):
    assert sum(v)==315000 and min(v)>21000 and max(v)<147000
    L=low(v)
    assert len(L)==len(set(mass(v,m) for m in L))==32 and ko(v,L)<0
    for m in L:
        u=mass(v,m)
        assert u<147000
        assert seen.setdefault(u,form(i,m))==form(i,m)
cap=Q(522444,86383)
V,rows=rows0(vs,True,True)
n=203*len(vs)
p=dict(zip(V,[Q(1)]+decode(d['primal'],len(V)-1)))
Y=read(d['opt'])
assert min(p.values())>=0 and Y==cap
val=[sum(p[s]*t for s,t in row.items()) for row in rows]
assert min(val)>=0 and max(val[:n])<=Y and all(val[203*i]==Y for i in range(3))
obj=[rows[203*i] for i in range(3)]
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
goal=1+1/Q(198 if '--red' in sys.argv else 203,1000)
assert 2<goal<=cap<Q(235548,38933),'padding comparison'
print('PASS',Y,'goal',goal,'gap',cap-goal)
