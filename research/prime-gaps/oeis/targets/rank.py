"""Estimate first-PRP and missing-gap probabilities under a simple independent model.

After sieving through B, a survivor near N has estimated prime probability
exp(EulerGamma)*log(B)/log(N). This is a ranking heuristic.
"""
import math, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from compare import terms, compare_catalogs, HERE

upper = terms("A033932")
alternate = terms("A037153")
gaps1,gaps2 = compare_catalogs(HERE.parent/'records')
catalog = gaps1 | gaps2
print('n a digits E_tests P_missing P_missing_first100 P_missing_first500 first_five_missing(rank,offset,gap) first_missing_after_skipping cost_score')
for a,n in sorted(((v,n) for n,v in upper.items()),reverse=True)[:5]:
    assert alternate[n]==a
    data = [list(map(int, row.split())) for row in (HERE/'targets'/f"{n}.txt").read_text().splitlines()]
    assert all(q+a==g for q,g in data)
    logn = math.lgamma(n+1)
    p = math.exp(0.5772156649)*math.log(10**7)/logn
    missing = [(i,q,g) for i,(q,g) in enumerate(data,1) if g not in catalog]
    expected = sum(p * (1-p)**(i-1) for i,q,g in missing)
    truncated = [sum(p*(1-p)**(i-1) for i,q,g in missing if i<=n) for n in (100,500)]
    print(n,a,int(logn/math.log(10))+1, round(1/p,1), round(expected,6), *map(lambda x:round(x,6),truncated),
          missing[:5],round((1-p)**(missing[0][0]-1),6),round(1000*expected*p*(20000/logn)**2.4,6))
    with (HERE/'targets'/f"{n}.tsv").open('w') as f:
        print('rank','q','gap','missing','p_first',sep='\t',file=f)
        for i,(q,g) in enumerate(data,1):
            print(i,q,g,int(g not in catalog),f'{p*(1-p)**(i-1):.8g}',sep='\t',file=f)
