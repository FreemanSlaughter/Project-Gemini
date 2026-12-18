"""Exact signed-thirds local check. Run with the adjacent JSON, no optimizer."""
from pathlib import Path
from fractions import Fraction as Q
import sys,json
assert __debug__
p=Path(__file__).with_suffix('.json')
A=(23,25,44,46,47,70)
B=(23,24,25,44,46,93)
unit=12000
def rat(x):
 t=Q(x,unit)
 return dict(num=t.numerator,den=t.denominator)
def merges(L):
 if len(L)==1:yield L;return
 for v in merges(L[1:]):
    yield (L[0],)+v
    for i,x in enumerate(v):
        yield v[:i]+(x+L[0],)+v[i+1:]
def cover(outer):
 V=set()
 for L in (A,B):
    if not outer:
        for j,m in enumerate(L):
            for h in range(m//2+1):
                V.update(tuple(sorted(v)) for v in merges((h,m-h)+L[:j]+L[j+1:]))
    R=list(L);R.remove(23);R.remove(25)
    if outer:
        T=tuple(3*x for x in R)
        for h in range(1,69,3):
            for l in range(1,75,3):
                V.update(tuple(sorted(v)) for v in merges((h,69-h,l,75-l)+T))
    else:
        for h in range(12):
            for l in range(13):
                V.update(tuple(sorted(v)) for v in merges((h,23-h,l,25-l)+tuple(R)))
 return V
coeff=json.loads(p.read_text())['coeff']
F=[[0]*128 for _ in range(9)]
for j,s,q in coeff:
    assert 0<=j<=7 and 0<=s<=127 and F[j][s]==0 and q['den']>0 and unit%q['den']==0
    x=q['num']*(unit//q['den'])
    assert (j>0 and 0<abs(x)*7<=6*unit) or (j,s,x)==(0,0,unit)
    F[j][s]=x
assert F[0][0]==unit
def terms(v,scale):
    S=[0]
    for x in v:S.extend([s+x for s in S])
    n=sum(v);k=len(v)
    assert n==255*scale
    C=[int(2*s<n) for s in S]
    for i in range(k):
        b=1<<i
        for a in range(0,len(C),2*b):
            for j in range(a,a+b):C[j]-=C[j+b]
    for i,x in enumerate(C):
        if x:yield i.bit_count(),(S[i]+scale//2)//scale,(-1)**k*x
def score(v,scale=1):return unit+sum(w*F[j][s] for j,s,w in terms(v,scale))
triples=[(69,72,75),(68,74,74),(70,73,73),(70,70,76),(71,71,74),(72,72,72)]
Z=[t+(132,138,279) for t in triples]
def main():
    assert score(A)==4*unit and score(B)==score((255,))==0
    if '--red' in sys.argv:
        red=score((18,28,21,29,88,92,94,140),2)
        assert rat(red)==json.loads(p.read_text())['red']
        assert red>=0,'one exact half-integer defeats this convention'
    counts=[]
    for outer in (False,True):
        scale=3 if outer else 1
        V=cover(outer)
        if outer:assert set(Z[1:5])<=V
        else:assert tuple(x//3 for x in Z[-1]) in V
        giants=lo=hi=0
        for v in V:
            if max(v)*2>255*scale and len(v)>1:
                giants+=1
                continue # exact inversion at a giant, |F| <= 6/7
            y=score(v,scale)
            assert 0<=y<=4*unit,(v,y)
            lo+=y==0;hi+=y==4*unit
        counts.append(dict(rows=len(V),giants=giants,zeros=lo,fours=hi))
        del V
        print(counts[-1],flush=True)
    assert [x['rows'] for x in counts]==[201176,999094]
    for ix in [(1,2),(3,4),(1,3,5)]:
        D={}
        for i,m in [(0,-len(ix))]+[(i,1) for i in ix]:
            for j,s,w in terms(Z[i],3):D[j,s]=D.get((j,s),0)+m*w
        assert not any(D.values())
    assert all(score(v,3)==0 for v in Z)
    probe=score((34,35,1,74,132,138,141,210),3)
    red=score((18,28,21,29,88,92,94,140),2)
    print('probe and red',rat(probe),rat(red))
    assert red<0<=probe
    row=dict(model='Nearest-integer length and total, fixed 23+25 double split off walls.',coeff=coeff,
             counts=counts,triples=list(map(list,triples)),probe=rat(probe),red=rat(red))
    assert row==json.loads(p.read_text())
if __name__=='__main__':main()
