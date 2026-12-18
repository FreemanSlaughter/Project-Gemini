"""Finite residue calculations for the dilation refinement of the six-shift lemma."""
from fractions import Fraction as Q
from itertools import combinations
from math import gcd
from pathlib import Path
import json, sys

def rat(x):
    x=Q(x)
    return dict(num=str(x.numerator),den=str(x.denominator))

def run():
    # Work with even dilation. With 3 already in the dilation,
    # use columns 0,1,2,3,0,2 in that order. Opposite costs coincide.
    cols=[0,1,2,3,0,2]
    histogram=[]
    for i,x in enumerate(cols):
        dist=[min((x-y)%5,(y-x)%5) for y in cols[:i]]
        hits=[dist.count(j) for j in range(3)]
        assert all(a<=b for a,b in zip(hits,[1,2,2]))
        histogram.append(hits)
    assert len(set(cols))==4
    # K = 6 if the dilation leaves the mod 3 constraint, K = 5 otherwise.
    rows=[]
    for m in [1,2,3,6]:
        K=5 if m%3==0 else 6
        g=2//gcd(2,m)
        # For m | all differences, divide out m and then g by parity.
        # K=6: a missing row mod 3 restricts the number of residues mod K.
        cap=max(sum(x%3!=r for x in range(K)) for r in range(3)) if K==6 else K
        assert cap<6
        density=Q(1,g*K)
        assert density==Q(gcd(m,2),2*K)
        red=Q(1,g*K-1)
        assert density<red
        rows.append(dict(m_representative=m,parity_multiplier=g,K=K,max_residues=cap,
                         density=rat(density),red=rat(red)))
    # The implicit interval loss depends on the set. Removing [a,2a)
    # hits every triple as the sum of two such differences is >= 2a.
    return dict(tier='Exact rational',framework='Admissible six-tuples under dilation, four m classes by gcd(m,6)',
        columns=cols,counts_of_0_pm1_pm2=histogram,rows=rows,
        witness='All positive nonmultiples of m together with positive multiples of m*g*K')
if __name__=='__main__':
    data=run()
    if len(sys.argv)==2:Path(sys.argv[1]).write_text(json.dumps(data,indent=2)+'\n')
    else:print(json.dumps(data))
