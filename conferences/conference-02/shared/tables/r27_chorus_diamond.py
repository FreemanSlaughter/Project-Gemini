"""Exact length/total table on an open half of the (23,25) split rectangle."""
from pathlib import Path
from fractions import Fraction as Q
from collections import Counter
import json,sys
assert __debug__
p=Path(__file__).with_suffix('.json')
def rat(x,d=1):
 t=Q(x,d)
 return {'num':t.numerator,'den':t.denominator}
A=(23,25,44,46,47,70)
B=(23,24,25,44,46,93)
def merges(L):
 if len(L)==1:yield L;return
 for v in merges(L[1:]):
    yield (L[0],)+v
    for i,x in enumerate(v):
        yield v[:i]+(x+L[0],)+v[i+1:]
def cover():
 V=set()
 for L in (A,B):
    for j,m in enumerate(L):
        for h in range(m//2+1):
            V.update(tuple(sorted(v)) for v in merges((h,m-h)+L[:j]+L[j+1:]))
    R=list(L);R.remove(23);R.remove(25)
    for h in range(12):
        for l in range(13):
            V.update(tuple(sorted(v)) for v in merges((h,23-h,l,25-l)+tuple(R)))
 return V
coeff=json.loads(p.read_text())['coeff']
F=[[0]*128 for _ in range(9)]
for j,s,q in coeff:
    assert 0<=j<=7 and 0<=s<=127 and F[j][s]==0 and q['den']>0 and 10%q['den']==0
    x=q['num']*(10//q['den'])
    assert 0<abs(x)<=8 or (j,s,x)==(0,0,10)
    F[j][s]=x
assert F[0][0]==10
def score(v,scale=1):
    # Integer anchors or the denominator-three control
    S=[0]
    for x in v:S.extend([s+x for s in S])
    n=sum(v);k=len(v)
    assert n==255*scale
    C=[int(2*s<n) for s in S]
    for i in range(k):
        b=1<<i
        for a in range(0,len(C),2*b):
            for j in range(a,a+b):C[j]-=C[j+b]
    return 10+(-1)**k*sum(x*F[i.bit_count()][(S[i]+scale//2)//scale] for i,x in enumerate(C) if x)
V=cover()
freq=Counter()
zero=0
for v in V:
    y=score(v)
    assert 0<=y<=40
    if v[-1]>=128 and len(v)>1:assert 2<=y<=18
    freq[y]+=1
    zero+=v[0]==0
probe=(1,22,1,24,44,46,47,70)
assert (len(V),zero)==(201176,13685)
assert [score(v) for v in (A,B,(255,),probe)]==[40,0,0,7]
# v(t) = (11+t,12-t,t,25-t,44,46,47,70).
# Every varying sub-total has integer intercept and slope in [-2,2].
R=(34,35,1,74,132,138,141,210)
red=score(R,3)
assert red==-3
row=dict(model='Local length/total projection. Integer split anchors with labelled zeros, all merges.',
         coeff=coeff,counts=dict(all=len(V),zero=zero,positive=len(V)-zero),
         histogram_by_tenths={str(j):freq[j] for j in sorted(freq)},
         rectangle_fraction=rat(1,2),probe=rat(7,10),red=rat(red,10))
assert row==json.loads(p.read_text())
print(len(V),zero,len(coeff),freq[0],freq[40],red)
if '--red' in sys.argv:assert red>=0,'distance 2/3 from the integer lattice defeats this table'
