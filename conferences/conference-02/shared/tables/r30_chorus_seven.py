from fractions import Fraction as Q
from itertools import combinations
from collections import defaultdict
import json,sys
from pathlib import Path
def subsets(seq):
    for j in range(len(seq)+1):yield from combinations(seq,j)
def partitions(n):
    if n==0:
        yield ()
        return
    for p in partitions(n-1):
        b=1<<(n-1)
        yield p+(b,)
        for i in range(len(p)):yield p[:i]+(p[i]|b,)+p[i+1:]
def masses(v):
    u=[0]
    for a in v:u+=[x+a for x in u]
    return u
def score(v):
    u=masses(v)
    return sum((-1)**i.bit_count()*(2*x-sum(v)) for i,x in enumerate(u) if 2*x<sum(v))
def build(v):
    n=len(v)
    u=masses(v)
    assert all(2*x!=sum(v) for x in u)
    parts=list(partitions(n))
    rows=[]
    for h in parts:
        row=defaultdict(int);row[()]=1
        for S in subsets(h):
            if 2*u[sum(S)]<sum(v):row[tuple(sorted(S))]+=(-1)**len(h)*(-2)**len(S)
        rows.append(dict(row))
    V=sorted(set().union(*rows))
    for S in V[1:]:
        for J in subsets(S):
            if S==J:continue
            row={}
            for W in subsets(tuple(i for i in S if i not in J)):row[tuple(sorted(J+W))]=(-1)**len(W)
            rows.append(row)
    return parts,V,rows
def cand(v):
    u=masses(v)
    pp=list(partitions(len(v)))
    C={}
    for i,h in enumerate(pp):
        if len(h)!=6:continue
        a=sorted(u[j] for j in h)
        if 15*min(a)<=sum(a) or any(7*sum(v)<=15*z<=8*sum(v) for z in masses(a)):continue
        k=score(a)
        if k<0:C[i]=(a,k)
    return C
def read(d):return Q(d['num'],d['den'])
def vector(S,n):
    a=[Q(0)]*n
    for i,q in S:
        assert 0<=i<n and a[i]==0
        a[i]=read(q)
        assert a[i]>0
    return a
rays=[(2,2,2,3,7,7,7),(4,4,5,5,14,14,14),(6,6,6,6,17,17,17),
      (6,7,7,7,21,21,21),(7,7,7,7,20,21,21),(8,8,8,8,24,24,25),
      (9,9,9,9,28,28,28)]
def geometry():
    from math import prod,factorial
    def det(A):
        if len(A)==1:return A[0][0]
        return sum((-1)**j*t*det([v[:j]+v[j+1:] for v in A[1:]]) for j,t in enumerate(A[0]))
    ref=masses([1]*4+[3]*3)
    for v in rays:
        s=sum(v)
        assert sorted(v)==list(v) and 15*v[0]>=s
        assert all(15*z<=7*s for z,u in zip(masses(v),ref) if 2*u<13)
        assert 9*v[4]>=2*s and 21*v[6]<=5*s and 25*sum(v[1:4])<=6*s
        for i in range(4):
            for j in range(4,7):
                w=sorted([v[h] for h in range(7) if h not in (i,j)]+[v[i]+v[j]])
                assert w[5]==v[i]+v[j] and score(w)==4*sum(w[3:5])-2*s
                assert -15*score(w)>=2*s
    V=Q(abs(det(rays)),prod(map(sum,rays))*factorial(6))
    assert V==Q(1,661348800000000)
    assert Q(5,21)-Q(2,9)==Q(1,63)
    assert Q(1,15)+Q(2,9)>Q(5,21)
    C=Q(1203,203)
    gap=C-Q(995,183)
    assert C-2>2*gap
    gain=gap*144*V*Q(63,12)*Q(2,15)/(Q(2,25)*Q(19,75))**3
    assert gain==Q(29875,3337033448448)
    assert gain>Q(8953 if '--red-price' in sys.argv else 8952,10**12),'floor too high'
    return dict(volume=V,gain=gain,gap=gap)
def check():
    assert __debug__
    v=(1,1,1,1,3,3,3)
    pp,V,rows=build(v)
    assert len(pp)==len(set(pp))==877 and len(V)==355 and len(rows)==2369
    assert pp[25]==(1,2,4,40,16,64) and pp[89]==(1,2,20,8,32,64)
    assert cand(v)[25]==cand(v)[89]==([1,1,1,3,3,4],-2)
    doc=json.loads(Path(__file__).with_suffix('.json').read_text())
    C=Q(1203,203)
    for case,I,Y in [('single',[25],Q(308,45)),('pair',[25,89],Q(995,183))]:
        d=doc[case]
        assert d['ids']==I and read(d['Y'])==Y
        p=dict(zip(V,[Q(1)]+vector(d['primal'],len(V)-1)))
        vals=[sum(p[k]*t for k,t in r.items()) for r in rows]
        assert min(vals)>=0 and all(vals[i]==Y for i in I)
        assert max(vals[:877])==Y
        W=vector(d['dual'],len(rows)+len(I))
        if '--red-dual' in sys.argv and case=='pair':W[0]=0
        assert sum(W[len(rows):])==1
        result=defaultdict(Q)
        for w,r in zip(W,rows+[rows[i] for i in I]):
            if w:
                for k,t in r.items():result[k]+=w*t
        assert result[()]==Y and all(result[k]<=0 for k in V[1:]),'dual mismatch'
        print(case,Y,'max coarsening',max(vals[:877]),'weights',W[len(rows):])
    assert C-Q(995,183)==Q(18164,37149)
    if '--red' in sys.argv:assert Y>=C,'simultaneous saturation impossible'
    for k,t in geometry().items():assert read(doc[k])==t
    print('PASS')
if __name__=='__main__':check()
