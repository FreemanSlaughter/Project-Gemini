"""Replay the length-four pinning bounds beside r31_chorus_blocks.json."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
import json,sys
from pathlib import Path

assert __debug__

def rat(q):
    return dict(num=q.numerator,den=q.denominator)

def check(arm, red=False):
    n=arm['n']
    coeff=Counter()
    price=loss=0
    outside=[]
    for j,(blocks,w) in enumerate(arm['rows']):
        assert all(type(b)==int and b>0 for b in blocks) and sum(blocks)==n
        assert type(w)==int and w and blocks==sorted(blocks)
        if red and j==0: w+=1
        k=len(blocks)
        assert k in (2,3,4)
        hit=False
        for h in range(k+1):
            for sub in combinations(blocks,h):
                t=sum(sub)
                assert 2*t!=n and 4*t!=n and 10*t!=3*n
                if 4*t>n and 10*t<3*n: hit=True
                if 2*t<n: coeff[sub]+=(-1)**k*w
        if hit: price+=abs(w)
        else:
            assert k==3 and 2*blocks[-1]<n and w<0
            loss-=w
            outside.append(blocks)
    residue={s:v for s,v in coeff.items() if s and v}
    assert not residue,('uncancelled nonempty coefficients',residue)
    assert len(outside)==2
    q=Q(coeff[()]-loss,price)
    assert q>Q(101,400)>Q(137278,544043)
    return dict(count=len(arm['rows']),empty=coeff[()],positivity=loss,
                outside=outside,cost=price,lower=rat(q),gap_to_s6_upper=rat(Q(169,668)-q))

if __name__=='__main__':
    arms=json.loads(Path(__file__).with_suffix('.json').read_text())
    assert [a['n'] for a in arms]==[207,267]
    for a in arms:
        d=check(a, '--red' in sys.argv or '--red-'+str(a['n']) in sys.argv)
        assert d==a['result']
        print('PASS',a['n'],d)
