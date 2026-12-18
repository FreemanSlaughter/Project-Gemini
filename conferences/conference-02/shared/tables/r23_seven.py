"""Residue inequalities for seven positions and the sharp dilation examples."""
from fractions import Fraction as Q
from math import gcd
from pathlib import Path
import json,sys

def rat(x):
    x=Q(x)
    return dict(num=str(x.numerator),den=str(x.denominator))

def run():
    # With Q=105, X+2Y<35/3. Four unrestricted lifts, then three
    # in four columns, with only six lifts mod 7 on the last step.
    budget=Q(105,9)
    assert 3*budget==35 and 2*budget<24
    assert 2*budget==Q(70,3)
    # After absorbing 3, normalize to a+2b+2c<5. For a>=1 use
    # a unit mod 5 making b<=c. The last cost is a+4b+c.
    word=[0,1,2,3,0,2,1]
    hits=[]
    for i,x in enumerate(word):
        ds=[min((x-y)%5,(y-x)%5) for y in word[:i]]
        v=[ds.count(j) for j in range(3)]
        if i<6:assert all(l<=r for l,r in zip(v,[1,2,2]))
        hits.append(v)
    assert len(set(word))==4 and hits[-1]==[1,4,1]
    # 4*(6-last) = 5*(5-total) + (a-1) + 6*(c-b).
    assert [24,-4,-16,-4]==[5*5-1, -5+1,-10-6,-10+6]
    red=[Q(1),Q(3,2),Q(0)]
    costs=[sum(w*x for w,x in zip(row,red)) for row in hits]
    assert red[0]+2*sum(red[1:])==4 and max(costs[:-1])<5 and costs[-1]==7
    rows=[]
    for m in [1,2,3,6,21,42]:
        g=2//gcd(m,2)
        if m%3:K,mod,bound,p=9,105,budget,3
        elif m%7:K,mod,bound,p=7,35,Q(5),7
        else:K,mod,bound,p=6,5,Q(5,6),None
        cap=max(sum(x%p!=r for x in range(K)) for r in range(p)) if p else K
        assert cap==6 and (not p or (m*g)%p!=0)
        slope=bound/mod/g
        assert slope==Q(1,g*K)<Q(1,g*K-1)
        rows.append(dict(m=m,g=g,K=K,Q=mod,budget=rat(bound),cap=cap,
                         slope=rat(slope),red_larger_slope=rat(Q(1,g*K-1))))
    return dict(tier='Exact rational',framework='Seven admissible positions under dilation',
        lift_counts=[35,24],cost_bounds=[rat(3*budget),rat(2*budget)],word=word,
        counts=hits,rows=rows,red=dict(description='Omit the column relabelling, take uniform lifts mod 7. Each last lift costs 1.',
        masses=list(map(rat,red)),sums=list(map(rat,costs))))
if __name__=='__main__':
    assert __debug__
    data=json.dumps(run(),indent=2)+'\n'
    if len(sys.argv)==2:Path(sys.argv[1]).write_text(data)
    else:print(data,end='')
