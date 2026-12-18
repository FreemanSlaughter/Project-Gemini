"""Exact joint merger certificate for the C126 projection. Run after the twenty-one merger replay."""
import json,sys
from math import comb,prod
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations,combinations_with_replacement
if not __debug__:raise RuntimeError("assertions required")
root=Path(__file__).resolve()
def read(x):return Q(x['num'],x['den'])
def rat(x):return dict(num=x.numerator,den=x.denominator)
def load(name):return json.loads(root.with_name(name+'.json').read_text())
prev=load('r30_chorus_twentyone')
V=read(prev['volume'])
assert V==Q(1,871895390625)
mass=-read(load('r26_chorus_reference')['rationals']['six_signs_lo'])*10**12
tail=read(load('r28_chorus_oneway')['prices_in_trillionths']['tail'])
assert (mass,tail)==(188103549,811778)
rays=[(1,1,1,1,1,1,1),(2,2,2,2,2,2,3),(3,7,7,7,7,7,7),(4,4,4,4,4,5,5),
      (5,5,7,7,7,7,7),(6,6,6,6,7,7,7),(17,17,17,21,21,21,21)]
B=3780
# K and x at the seven vertices, multiplied by B.
data=[]
for i,j in combinations(range(7),2):
    u=[]
    for r in rays:
        assert B%(2*sum(r))==0
        w=[a*(B//sum(r)) for a in r]
        f=w[i]+w[j]
        others=[a for k,a in enumerate(w) if k not in (i,j)]
        H=14*B//15-2*sum(others[-2:])-f
        assert H>=0 and f%2==0
        assert H%2==0
        x=f//2-7*H//2
        assert -B//5<=x<=B//5 and 4*B>=12*f
        u.append((4*B-12*f,x))
    data.append(u)
# Homogeneous product over six slots. For degree j choose one K and j of the remaining five x's.
def entry(terms):
    v=0
    for i,(k,x) in enumerate(terms):
        if not k:continue
        e=[1]+[0]*5
        for h,(_,y) in enumerate(terms):
            if h==i:continue
            for t in range(5,0,-1):e[t]+=y*e[t-1]
        v+=k*sum(e[t]*comb(6+t,t)*B**(5-t)*(10//comb(5,t)) for t in range(6))
    return 49*7**6*v
den=4*6*10*B**6
sys.path.insert(0,str(root.parent))
from r30_chorus_seven import build,subsets
from math import factorial
pp,VV,raw=build([1]*7)
# Convert to ordinary c variables, unconstrained in sign.
pos={s:i for i,s in enumerate(VV)}
rows=[[(pos[k],v//((-2)**len(k))) for k,v in r.items() if v] for r in raw[:877]]
assert len(rows)==877 and len(pos)==225
giant={tuple(sorted(b for b in h if b.bit_count()<=3)):i
       for i,h in enumerate(pp) if max(b.bit_count() for b in h)>=4}
assert set(giant)==set(pos)
unif=[prod(factorial(b.bit_count()-1) for b in h) for h in pp]
def add(v,i,w):
    for j,a in rows[i]:v[j]+=w*a
test=[0]*len(VV)
for i,w in enumerate(unif):add(test,i,w)
assert test==[5040]+[0]*224
I=[next(i for i,h in enumerate(pp) if len(h)==6 and (1<<a)+(1<<b) in h)
    for a,b in combinations(range(7),2)]
assert len(set(I))==21
d=load('r30_chorus_joint_dual')
M=d['den']
assert M==10000 and len(d['num'])==924
tot=[0,0,0,0]
for bidx,J in enumerate(combinations_with_replacement(range(7),6)):
    p=[entry([u[i] for i in J]) for u in data]
    assert min(p)>=0
    p=[w*M//den for w in p]
    r=[0]*225
    for i,w in zip(I,p):add(r,i,w)
    G=d['num'][bidx]
    assert len(set(i for i,w in G))==len(G)
    if bidx==0 and '--red-dual' in sys.argv:G[0][1]*=-1
    cap=0
    for i,w in G:
        assert type(w)==int and w>0 and 0<=i<898,'invalid dual multiplier'
        if i<877:add(r,i,w)
        else:
            cap+=w
            add(r,I[i-877],-w)
    # Cancel nonconstant columns using giant completions and permutation counts.
    fix=[0]*877
    for j,s in enumerate(VV[1:],1):
        if r[j]:
            for sub in subsets(s):fix[giant[sub]]+=(-1)**len(s)*r[j]
    extra=max(-(t//u) for t,u in zip(fix,unif))
    if '--red-repair' in sys.argv and bidx==0:extra-=1
    for i,(t,u) in enumerate(zip(fix,unif)):
        assert t+extra*u>=0,'repair too small'
        if t:add(r,i,t)
    assert not any(r[1:]),'nonconstant column remains'
    assert extra==1
    for j,n in enumerate([sum(p),cap,r[0],extra]):tot[j]+=n
W,U,L,E=tot
print('exact totals',tot)
def price(n,clip):
    z=Q(n,1000)
    C=1+1/z
    mean=((W-U)*C-L-5040*E)/(M*924*21)
    save=42*V*mean*10**12
    if clip:save*=(C-2)/C
    upper=(C-2)*mass+tail-save
    print(n,clip,mean,upper,-(-upper//1))
    assert upper<737206463,'comparison failed'
    return {k:rat(v) for k,v in zip(('z','cap','mean','save','upper'),(z,C,mean,save,upper))}
doc=dict(scope='Nonnegative shared half projection with six-part cap, prices in trillionths',
    totals=dict(zip(('W','U','L','E'),tot)),den=M*924*21,
    signed=price(190 if '--red' in sys.argv else 191,False),
    clipped=price(195 if '--red-clip' in sys.argv else 196,True))
out=root.with_suffix('.json')
if '--write' in sys.argv:out.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(out.read_text())==doc
print('PASS')
