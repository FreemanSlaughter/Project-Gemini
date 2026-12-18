"""Shared four-end chamber integration for cb28_aligned."""
from pathlib import Path
from itertools import permutations
import sys,json
from fractions import Fraction as Q
root=Path(__file__).resolve().parent
if root.name=='drafts':root=root.parents[2]/'shared/tables'
sys.path.insert(0,str(root))
from cb28_aligned import mass,ko,low
from r24_middle import clip,tri,det,prod,shapes
def imgs(S):
    a,b,c,d,x,r=S
    P=x+r
    y=x+c-a
    return tuple((a,b,c,d,u,P-u) for u in (x,y,x-a,P-y-c))
refs=imgs((240,250,480,730,480,970))
masks=[low(v) for v in refs]
def score(v,j):return -ko(v,masks[j])
perms=[tuple(z for z in permutations(range(6)) if low([sorted(v)[i] for i in z])==L) for v,L in zip(refs,masks)]
def region():
    V=[tuple(int(i==j) for i in range(6)) for j in range(6)]
    P=V,[V[:j]+V[j+1:] for j in range(6)]
    for j,L in enumerate(masks):
        for i in range(6):
            P=clip(*P,lambda v: 15*imgs(v)[j][i]-sum(v))
        for m in sorted(L):
            P=clip(*P,lambda v: 7*sum(v)-15*mass(imgs(v)[j],m))
        P=clip(*P,lambda v:score(imgs(v)[j],j))
    return P
def volume(T):
    q=Q(det(T),120*prod(sum(v) for v in T))
    assert q>0
    return q
def rat(q):
    return dict(num=q.numerator,den=q.denominator)
def compute():
    P=region()
    V,F=P
    M=[]
    cells=list(shapes(6,15))
    for j,id_ in enumerate((0,4,8,8)):
        assert low(tuple(map(sum,zip(*cells[id_][0]))))==low(sorted(refs[j]))
        Y=[imgs(v)[j] for v in V]
        for t in Y:
            assert low(t)==masks[j] and 15*min(t)>=sum(t) and score(t,j)>=0
            assert all(15*mass(t,m)<=7*sum(t) for m in masks[j])
        R=[(i,k) for i in range(6) for k in range(6) if i!=k and all(t[i]<=t[k] for t in Y)]
        orders=[z for z in permutations(range(6)) if all(z[i]<z[k] for i,k in R)]
        assert all(z in perms[j] for z in orders)
        M.append(len(orders))
    assert M==[4,4,6,6]
    B=[M[0],8*M[1]]+[2*M[2]+14*M[3]]*2
    if '--red' in sys.argv:B[2]=B[3]=14*M[3]
    assert 2*Q(M[2],B[2])+14*Q(M[3],B[3])<=1,'cell 8 charged twice'
    vol=sum(volume(T) for T in tri(*P,6))
    check=weighted=flat=Q(0)
    counts=[]
    for j in (2,3):
        part=clip(*P,lambda t:imgs(t)[5-j][4]-imgs(t)[j][4])
        TT=list(tri(*part,6))
        counts.append(len(TT))
        for T in TT:
            size=volume(T)
            check+=size
            Y=[imgs(t)[j] for t in T]
            agg=[sum(Q(x,sum(v)) for v,x in zip(Y,col)) for col in zip(*Y)]
            for t,v in zip(T,Y):
                A=imgs(t)
                p=sum(t[4:])
                assert 15*p<=7*sum(t) and p>=t[2]+t[3]
                assert v[4]<=A[5-j][4]<=p//2
                for k in (2,3):
                    assert score(A[k],k)==4*(A[k][4]+t[2]+t[3]-p)
                for k in (0,1):
                    assert B[j]*score(A[k],k)>=4*B[k]*score(v,j)
                q=Q(score(v,j),B[j]*sum(t))
                flat+=size*q*6**5
                weighted+=size*q*7**6/(6*prod(h+Q(x,sum(v)) for h,x in zip(agg,v)))
    assert check==vol and counts==[15,9]
    gap=25*Q(1203,203)-148
    assert gap==Q(31,203)<Q(1203,203)-2
    saving=gap*weighted
    print('volume',vol,'simplices',counts,'multiplicities',M,'saving x 10^15',int(saving*10**15),'flat',int(flat*gap*10**15))
    floor=Q(int(saving*10**15),10**15)
    if '--red-flat' in sys.argv:saving=gap*flat
    assert saving>floor>0,'flat estimate misses the claimed floor'
    caps=[Q(356,47),Q(476,67),Q(20,3),Q(20,3)]
    D=sum(t*q for t,q in zip((1,8,2,14),caps))-148
    coeff=(5,8,5,14)
    assert D==Q(218008,9447) and all(l*(q-2)>=D for l,q in zip(coeff,caps))
    B2=[M[0]*5,M[1]*8]+[5*M[2]+14*M[3]]*2
    assert B2==[20,32,114,114]
    for t in V:
        A=imgs(t)
        for k in (0,1):
            assert all(114*score(A[k],k)>=4*B2[k]*score(A[j],j) for j in (2,3))
    base=weighted*Q(96,114)*D
    basefloor=Q(int(base*10**15),10**15)
    print('without padding x 10^15',int(base*10**15))
    assert base>basefloor>0
    sep=min(Q(150*min(imgs(t)[1][-2:])-75*sum(t[:2]),sum(t)) for t in V)
    assert sep==Q(190,9)>19
    old=json.loads((root/'r28_chorus_pair.json').read_text())['overlap']['saving_floor']
    assert Q(old['num'],old['den'])==Q(7433180,10**12)
    joint=basefloor+Q(7433180,10**12)
    assert joint>Q(7433861,10**12)
    return dict(separation=rat(sep),combined_floor=rat(joint),unpadded_floor=rat(basefloor),unpadded_gap=rat(D),unpadded_denominators=B2,volume=rat(vol),pieces=counts,multiplicities=M,denominators=B,gap=rat(gap),saving_floor=rat(floor),jensen_saving=rat(saving))
if __name__=='__main__':
    from cb28_aligned import verify
    result=compute()
    verify()
    assert result==json.loads(Path(__file__).with_suffix('.json').read_text())
    print('PASS')
