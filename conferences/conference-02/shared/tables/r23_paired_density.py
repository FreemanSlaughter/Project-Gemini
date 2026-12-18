"""Check the residue words and the translated-pair bounds for twelve positions."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import sys

def rat(x):
    x = F(x)
    return dict(num=str(x.numerator), den=str(x.denominator))

def word_check(w, special, cases):
    assert len(w)==12 and all(len({i%p for i in w}) < p for p in [3,5])
    rows=[]
    for j,x in enumerate(w):
        d=[min((x-y)%15,(y-x)%15) for y in w[:j]]
        a=[2*d.count(0)]+[d.count(i) for i in range(1,8)]
        assert max(a)<=2 and a[special]<=1
        rows.append(a)
    checks=[]
    for r in range(2,13):
        J=cases(r)
        assert r not in J
        cols=[sum(rows[j-1][i] for j in J) for i in range(8)]
        V=sum(j-1-int(j>r) for j in J)
        assert 12*V>=69*max(cols)>0
        checks.append(dict(r=r,J=J,cols=cols,V=V))
    return dict(word=w,special=special,twice_cost=rows,cases=checks)

def completions():
    # Normalize the first column to 0 and complete a doubled progression.
    output=[]
    for v,w in product(range(1,5),range(5)):
        prefix=[0,v,w]
        if len(set(prefix))==3:
            center,=set(i for i in prefix if (sum(prefix)-3*i)%5==0)
            seq=prefix+[center]+[i for i in prefix if i!=center]
        else:
            u,=set(i for i in prefix if prefix.count(i)==2)
            s=(sum(prefix)-3*u)%5
            seq=prefix+[(u+s)%5]+[(u+2*s)%5]*2
        assert len(set(seq))==3
        costs=[]
        for j in range(3,6):
            d=[min((seq[j]-i)%5,(i-seq[j])%5) for i in seq[:j]]
            counts=[d.count(i) for i in range(3)]
            assert all(x<=y for x,y in zip(counts,[1,2,2]))
            costs.append(counts)
        output.append(dict(sequence=seq,counts=costs))
    return output

def run():
    d=F(44,81)
    T=66+d
    words=[word_check([7,0,1,13,1,10,12,10,6,3,3,6],1,
             lambda r:[2,2,5,7] if r>=8 else [9,11,11,12]),
           word_check([0,13,10,0,3,6,12,7,13,12,1,1],5,
             lambda r:[8,9,12] if r in (2,3,4,11) else [4,11])]
    assert T<69 and T-d==66 and T/(2*1155)==F(7,243)
    # First base zero. A second base from these three choices always
    # leaves at least four choices for the third base.
    choices=[]
    for t in range(11):
        seconds=sorted({0,t,(-t)%11}) if t else list(range(11))
        assert len(seconds)>=3
        for b in seconds:
            used={0,t,b,(b+t)%11}
            thirds=[r for r in range(11) if len(used|{r,(r+t)%11})<=4]
            assert len(thirds)>=4
            choices.append([t,b,thirds])
    bounds=[(1,d/11),(84,T+84*d/11),(140,2*T+140*d/11),(77,T+17*d)]
    assert all(c<=k for k,c in bounds) and bounds[2][1]==140
    red=F(11,20)
    failed=2*(66+red)+140*red/11
    assert failed>140
    return dict(tier="Exact rational", framework="Twelve positions by translated pairs",
                delta=rat(d), threshold=rat(T), slope=rat(T/2310), words=words,
                mod11=choices, columns=completions(),
                limits=[dict(capacity=k,upper=rat(c)) for k,c in bounds],
                red=dict(delta=rat(red),pair3=rat(failed),capacity=140,
                         description="The third-pair estimate fails at the larger threshold."))
if __name__=="__main__":
    assert __debug__
    data=json.dumps(run(),indent=2)+"\n"
    if len(sys.argv)==2:
        Path(sys.argv[1]).write_text(data)
    else:
        print(data,end="")
