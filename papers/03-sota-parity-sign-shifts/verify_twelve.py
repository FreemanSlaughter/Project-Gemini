"""Arithmetic for a 12-element admissible set from symmetric costs mod 1155."""
from fractions import Fraction as Q
from pathlib import Path
import json,sys

word=[0,1,3,6,7,10,1,10,7,3,6,0]
def rat(x):
    x=Q(x)
    return dict(num=str(x.numerator),den=str(x.denominator))

def run():
    assert len(word)==12 and len(set(x%3 for x in word))==2 and len(set(x%5 for x in word))==4
    mat=[]
    for j,x in enumerate(word):
        d=[min((x-y)%15,(y-x)%15) for y in word[:j]]
        mat.append([2*d.count(0)]+[d.count(i) for i in range(1,8)])
    assert max(max(row) for row in mat)==2
    cases=[]
    for r in range(2,13):
        J=([5,5,10,11,12] if r==2 else [2,6,6,7,10] if r<=5 else [3,5] if r==6 else [2,6])
        assert r not in J
        c=[sum(mat[j-1][i] for j in J) for i in range(8)]
        v=sum(j-1-int(j>r) for j in J)
        assert max(c)>0 and 33*max(c)<=6*v
        cases.append(dict(exempt=r,indices=J,column_sums=c,v=v,upper=33*max(c),lower=6*v))
    assert Q(66,2*1155)==Q(1,35)
    # Change just the final letter to 10. Every lift then pays twice 1/2.
    red=word[:-1]+[10]
    mass=Q(77,2)
    cost=Q(red[:-1].count(red[-1]),2)
    assert mass<66 and cost==1
    # Modular upper example for the implication itself.
    units=sum(i%2!=0 and i%3!=0 and i%5!=0 for i in range(30))
    assert units==8<12
    return dict(tier='Exact rational',framework='12-tuple positive difference density by two-sided extension',
      word=word,twice_cost=mat,cases=cases,density=rat(Q(1,35)),budget=66,
      red=dict(description='Changing the last letter to 10 blocks the strict extension rule for y=1/2 on multiples of 15, zero elsewhere.',step=12,cost=rat(cost),budget_used=rat(mass)),
      obstruction=dict(description='Multiples of 30 meet all admissible twelve-tuples.',max_cells=units,density=rat(Q(1,30))))
if __name__=='__main__':
    assert __debug__
    s=json.dumps(run(),indent=2)+'\n'
    if len(sys.argv)==2:Path(sys.argv[1]).write_text(s)
    else:print(s,end='')
