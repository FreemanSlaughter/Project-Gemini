"""Exact shared rows on two completions, plus a translated overlap cost."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import json,sys
if not __debug__:raise RuntimeError("assertions required")
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
from r24_middle import shapes,clip,tri,det,prod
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
doc=json.loads(Path(__file__).with_suffix('.json').read_text())['pairs']
A=(23,25,44,46,47,70);B=A[:4]+(24,93)
C=(148,160,185,347,324,337);D=C[:4]+(146,515)
for name in ('255','255exact','255cap','255sum','49','49plain'):
    v=(A,B) if name.startswith('255') else (C,D)
    sign=name!='49plain'
    V,rows=rows0(v,name in ('255exact','255cap'),sign)
    data=doc[name]
    p=dict(zip(V,[Q(1)]+decode(data['primal'],len(V)-1)))
    dual=decode(data['dual'],len(rows))
    if '--red' in sys.argv:dual[next(i for i,e in enumerate(dual) if e)]=0
    assert min(dual)>=0 and (not sign or min(p.values())>=0)
    values=[sum(p[s]*t for s,t in row.items()) for row in rows]
    assert min(values)>=0
    pair=[values[0],values[203]]
    assert pair==list(map(read,data['point']))
    q=-1 if name in ('255','255exact') else 0 if name=='255cap' else 1
    opt=read(data['opt'])
    assert pair[0]+q*pair[1]==opt
    dual[0]+=1;dual[203]+=q
    d=defaultdict(Q)
    for w,r in zip(dual,rows):
        for s,c in r.items():d[s]+=w*c
    assert d[()]==opt and all(d[s]<=0 if sign else d[s]==0 for s in V[1:]),'dual residual'
    print(name,opt,*pair)
assert read(doc['255']['opt'])==Q(588,83)
assert read(doc['255exact']['opt'])==read(doc['255cap']['opt'])==Q(1991,310)
assert read(doc['49']['opt'])==Q(1386,103)
gap=Q(476,67)+Q(116,15)-read(doc['49']['opt'])
assert gap==Q(143006,103515)
sh=list(shapes(6,15))
def ctr(i):return tuple(map(sum,zip(*sh[i][0])))
assert low(sorted(C))==low(ctr(4)) and low(sorted(D))==low(ctr(9))
def image(v):
    t=19*sum(v)
    return (150*v[4]-t,150*v[0],150*v[1],150*v[2],150*v[5],150*v[3]+t)
def ka(v):return 150*(6*sum(v[:3])-2*sum(v[3:]))
def kb(v):
    y=image(v)
    return 2*sum(y[:4])+6*y[4]-6*y[5]
cuts=[lambda v:image(v)[0]-10*sum(v),lambda v:70*sum(v)-image(v)[5],ka,kb]
cuts += [lambda v,j=j:image(v)[j+1]-image(v)[j] for j in range(5)]
cuts += [lambda v,J=J:70*sum(v)-sum(image(v)[j] for j in J) for J in [(2,3,4),(3,5),(0,1,2,3)]]
P=sh[4][:2]
for f in cuts:P=clip(*P,f)
for v in P[0]:
    y=image(v)
    assert all(f(v)>=0 for f in cuts)
    assert y[0]<=150*v[3] and y[5]>=150*v[4]
    for x,ref,score in [((v[0],v[1],v[2],v[5],v[4],v[3]),C,ka(v)),((y[1],y[2],y[3],y[4],y[0],y[5]),D,kb(v))]:
        assert low(x)==low(ref)
        assert 15*min(x)>=sum(x)
        assert all(15*mass(x,m)<=7*sum(x) for m in low(x))
        assert -Q(ko(x,low(x)),sum(x))==Q(score,150*sum(v))
weighted=flat=Q(0)
simp=list(tri(*P,6))
for T in simp:
    vol=Q(det(T),120*prod(sum(v) for v in T))
    assert vol>0
    agg=[sum(Q(x,sum(v)) for v,x in zip(T,col)) for col in zip(*T)]
    for v in T:
        k=Q(min(ka(v),kb(v)),150*sum(v))
        flat+=vol*k*6**5
        weighted+=vol*k*7**6/(6*prod(t+Q(x,sum(v)) for t,x in zip(agg,v)))
print('simplices',len(simp),'flat',int(10**12*flat),'Jensen',int(10**12*weighted),'saving',int(10**12*weighted*gap))
o=json.loads(Path(__file__).with_suffix('.json').read_text())['overlap']
assert o['simplices']==len(simp)==42 and read(o['translation'])==Q(19,150)
assert weighted>read(o['weight_floor'])==Q(5380513,10**12)
assert weighted*gap>read(o['saving_floor'])==Q(7433180,10**12)
if '--red-overlap' in sys.argv:assert flat*gap>read(o['saving_floor']),'uniform reciprocal floor insufficient'
