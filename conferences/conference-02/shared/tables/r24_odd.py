"""Odd conditional masks and the sharp triple obstruction. No external dependencies."""
from fractions import Fraction as Q
from math import comb
import json, sys
def rat(q):
    return dict(num=str(q.numerator),den=str(q.denominator))
def run():
    values={}
    for n in range(51):
        counts=[comb(n,j)*int(n<=1 or j%2) for j in range(n+1)]
        den=sum(counts)
        assert den==2**(n-int(n>=2))
        if n<=10:
            masks=[x for x in range(1<<n) if n<=1 or x.bit_count()%2]
            assert len(masks)==den
        for j in range(n+1):
            v=Q(sum(counts[d]*comb(d,j) for d in range(j,n+1)),den*comb(n,j))
            if n<=10:
                assert v==Q(sum(x%(1<<j)==(1<<j)-1 for x in masks),den)
            target=Q(1,2**j)
            if j==n and n>=2:
                target*=2*(n%2)
            assert v==target
            if j<=3 or j==n: values[f'A{n}_T{j}']=rat(v)
        if n>=2:
            assert counts[2]==0
        if n>=3:
            assert Q(n,2)-1-Q(n*(n-1),12)==-Q((n-3)*(n-4),12)<=0
    cap=Q(249,1000) if '--red' in sys.argv else Q(1,4)
    assert Q(3,2)<=1+2*cap, 'three active slots, no two, singles 1/2 force triple >=1/4'
    return dict(tier='Elementary',framework='Half-cube conditional on n active coordinates',
        note='Probability of containing a specified j-subset of active coordinates. Red cap 249/1000 fails at n=3.',
        rationals=values)
if __name__=='__main__': print(json.dumps(run(),indent=2))
