"""Two continuum lower bounds and one upper construction for pinning through four.
Run next to sym6_echo_four.json. Pure integer and Fraction replay."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import sys,json

assert __debug__
def rat(x):
    return dict(num=x.numerator,den=x.denominator)

def dual(m,rows):
    # c times the row a_k - 1. Every point is interior to its chamber.
    total=Counter()
    cost=unpin=const=0
    counts=Counter()
    for idx,(X,c) in enumerate(rows):
        if '--red' in sys.argv and idx==0: c+=1
        assert X==sorted(X) and X[0]>0 and sum(X)==m and c
        k=len(X)
        counts[str(k)]+=1
        assert 2<=k<=4
        subs=[sum(t) for r in range(1,k) for t in combinations(X,r)]
        assert all(2*i!=m and 4*i!=m and 10*i!=3*m for i in subs)
        if any(4*i>m and 10*i<3*m for i in subs):
            cost+=abs(c)
        else:
            assert k==3 and 2*X[-1]<m and c<0
            unpin-=c
        if k==2:total[X[0]]+=c
        elif k==3 and 2*X[-1]>m:total[tuple(X[:2])]+=c
        elif k==3:
            const+=2*c
            for i in X:total[i]-=c
        else:
            assert 2*X[-1]<m
            for i in X:total[i]+=c
            for i,j in combinations(X,2):
                if 2*(i+j)<m:
                    total[i]-=c
                    total[j]-=c
                    total[(i,j)]-=c
    assert not any(total.values()),'uncancelled U or D'
    low=Q(const-unpin,cost)
    assert low>Q(1,4)
    return dict(counts=dict(counts),constant=const,positivity=unpin,pinned=cost,lower=rat(low))

def primal(p):
    # Scale deviations by M. Each cell index is floor(40*x).
    M=p['scale']
    U=p['U']
    D={(i,j,s):v for i,j,s,v in p['D']}
    assert M>0 and len(U)==20 and len(D)==len(p['D'])
    if '--red-profile' in sys.argv: U[10]+=1
    maximum=0
    counts=Counter()
    def check(typ,val,indices):
        nonlocal maximum
        counts[typ]+=1
        assert val>=-M,('negative density',typ,indices)
        if any(i in (10,11) for i in indices):
            maximum=max(maximum,abs(val))
            assert 668*abs(val)<=169*M,('failed pinning',typ,indices)
    for i,v in enumerate(U):check('pair',v,[i])
    for i,j in combinations_with_replacement(range(20),2):
        for s in (i+j,i+j+1):
            if s<20: check('giant3',D[i,j,s],[i,j,s])
    for X in combinations_with_replacement(range(20),3):
        if 40-sum(X) in (1,2):
            check('balanced3',2*M-sum(U[i] for i in X),X)
    for X in combinations_with_replacement(range(20),4):
        r=40-sum(X)
        if r not in (1,2,3):continue
        # Pair-sum carries for (01),(02),(03). Opposite carries sum to r-1.
        for bits in product((0,1),repeat=3):
            if any(r-1-b not in (0,1) for b in bits):continue
            val=sum(U[i] for i in X)
            indices=list(X)
            for j,b in enumerate(bits,1):
                y,z=[X[h] for h in range(1,4) if h!=j]
                P=[(X[0],X[j],X[0]+X[j]+b),(y,z,y+z+r-1-b)]
                assert P[0][2]+P[1][2]==39
                (a,d,s),=[q for q in P if q[2]<20]
                indices.append(s)
                val-=U[a]+U[d]+D[a,d,s]
            check('balanced4',val,indices)
    assert Q(maximum,M)==Q(169,668)
    return dict(counts=dict(counts),upper=rat(Q(maximum,M)))

def summaries(doc):
    return [dual(row['m'],row['rows']) for row in doc['duals']]+[primal(doc['primal'])]
if __name__=='__main__':
    doc=json.loads(Path(__file__).with_suffix('.json').read_text())
    result=summaries(doc)
    assert result==doc['results']
    print('PASS',result)
