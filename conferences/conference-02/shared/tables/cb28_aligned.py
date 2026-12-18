"""Check the two simultaneous equalities in I1 054 using I1 053's rows."""
from collections import defaultdict
from itertools import combinations
from fractions import Fraction as Q
from pathlib import Path
import json,sys
if not __debug__:raise RuntimeError('assertions required')
# Reuse the finite row generator from r28_chorus_fan.py, I1 053.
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
def matrix(mode):
    t=3150
    c=[240,250,480,730]
    x,z=480,241
    if mode!='fixed':
        # Encode independent infinitesimal variations.
        e=10**9
        t*=e
        c=[v*e+10**i for i,v in enumerate(c)]
        x=x*e+10**4
        z=z*e+10**5
    if mode=='linked':z=x-c[0]
    y=x+c[2]-c[0]
    vs=[tuple(c+[u,t-sum(c)-u]) for u in [x,y,z]]
    p=t-sum(c)
    if mode in ('four','other'):
        vs=vs[:2]
        if mode=='four':vs.append(tuple(c+[x-c[0],p-x+c[0]]))
        vs.append(tuple(c+[p-y-c[2],y+c[2]]))
    for v,i in zip(vs,(480,720,241,241)):
        a=(240,250,480,730,i,1450-i)
        assert low(a)==low(v) and ko(v,low(v))<0 and min(v)*15>t
    assert mass(vs[0],20)==mass(vs[1],17)
    assert mass(vs[0],33)==mass(vs[1],36)
    V,rows=rows0(vs,True,True)
    N=203*len(vs)
    obj=rows[:N:203]
    rr=[(r,1,0) for r in rows]+[(r,-1,1) for r in rows[:N]]+[(r,1,-1) for r in obj]
    return V,rr
def verify():
    doc=json.loads(Path(__file__).with_suffix('.json').read_text())
    target=Q(1203,203)
    for mode in ('open','fixed','linked','other','four'):
        d=doc[mode]
        V,rr=matrix(mode)
        Y=read(d['cap'])
        p=dict(zip(V,[Q(1)]+decode(d['primal'],len(V)-1)))
        assert min(p.values())>=0
        vals=[sum(p[k]*s*a for k,a in r.items())+Y*f for r,s,f in rr]
        assert min(vals)>=0,'primal infeasible'
        w=decode(d['dual'],len(rr))
        if mode=='four' and '--red-dual' in sys.argv:w[-1]=0
        assert min(w)>=0
        out=defaultdict(Q)
        co=1
        for q,(r,s,f) in zip(w,rr):
            if q:
                co+=q*f
                for k,a in r.items():out[k]+=q*s*a
        assert co==0 and out[()]==Y and all(out[k]<=0 for k in V[1:]),'dual mismatch'
        if mode=='four':
            assert Y==Q(148,25) and target-Y==Q(31,5075)
            assert [25*q for q in w[-4:]]==[1,8,2,14]
            assert not any(q and f==1 for q,(_,_,f) in zip(w,rr))
            if '--red' in sys.argv:assert Y>=target,'four cannot saturate at .203'
        elif mode=='fixed':assert Y<target
        else:assert Y>target
        print(mode,len(V),len(rr),Y)
    print('PASS')
if __name__=='__main__':verify()
