"""Finite checks for the 1/33 twelve-position interval bound."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json
import sys

def rat(x):
    x=F(x)
    return dict(num=str(x.numerator),den=str(x.denominator))

def run():
    w=[7,0,1,13,1,10,12,10,6,3,3,6]
    assert len(w)==12 and [len(set(i%p for i in w)) for p in (3,5)]==[2,4]
    A=[]
    savings=[]
    for j,x in enumerate(w):
        d=[min((x-y)%15,(y-x)%15) for y in w[:j]]
        a=[2*d.count(0)]+[d.count(i) for i in range(1,8)]
        A.append(a)
        savings.append(sum(2-a[i] for i in [1,2,4,5,7]))
        assert max(a)<=2 and savings[-1]>=4
    cases=[]
    for r in range(2,13):
        J=[9,11,11,12] if r<8 else [2,2,5,7]
        assert r not in J
        c=[sum(A[j-1][i] for j in J) for i in range(8)]
        V=sum(j-1-int(j>r) for j in J)
        assert 12*V>=70*max(c)>0
        cases.append(dict(r=r,J=J,cols=c,V=V))
    covers=[list(C) for C in combinations(range(11),6) if 0 in C and
            len(set(C)|{(i+1)%11 for i in C})==11]
    assert len(covers)==6
    third=[]
    for v in [0,1,3,8,10]:
        safe=[z for z in range(11) if len({0,v,z})<3 or
              not any(v in C and z in C for C in covers)]
        assert len(safe)>=6
        third.append(dict(second=v,safe=safe))
    words=[]
    for seq in [[0,0,1,-1,1,-1],[0,1,-1,0,1,-1]]:
        counts=[]
        for j,x in enumerate(seq):
            d=[abs(x-y) for y in seq[:j]]
            h=[d.count(i) for i in range(3)]
            assert all(a<=b for a,b in zip(h,[1,2,2]))
            counts.append(h)
        assert len(set(seq)|{x+1 for x in seq})==4
        words.append(dict(base=seq,counts=counts))
    assert 70-4==66 and 70+7==77 and 77-7==2*35 and 7*6>35
    assert F(70,2310)==F(1,33)
    # Using 2 instead of 3 lets the second choice have only three safe continuations.
    bad=[z for z in range(11) if z in (0,2) or not any(2 in C and z in C for C in covers)]
    assert bad==[0,1,2] and 7*len(bad)<35
    return dict(tier="Exact rational",framework="Twelve positions with shifted columns and an eleven-cycle",
                slope=rat(F(1,33)),budget=70,word=w,twice_cost=A,savings=savings,
                cases=cases,covers=covers,third=third,columns=words,
                red=dict(second=2,safe=bad,capacity=21,required=35))
if __name__=='__main__':
    assert __debug__
    text=json.dumps(run(),indent=2)+'\n'
    if len(sys.argv)==2:
        Path(sys.argv[1]).write_text(text)
    else:
        print(text,end="")
