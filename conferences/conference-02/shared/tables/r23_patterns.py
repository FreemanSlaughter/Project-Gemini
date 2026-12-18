"""Parity-refined two-colour recursion and finite windows for simultaneous dilations."""
from functools import lru_cache
from math import gcd
from pathlib import Path
from fractions import Fraction as F
import json, sys

def rat(x):
    return dict(num=str(x.numerator),den=str(x.denominator))

@lru_cache(None)
def bound(r,s):
    if min(r,s)==1:return 1
    a,b=bound(r-1,s),bound(r,s-1)
    return a+b-int(a%2==0 and b%2==0)

def run():
    rows=[]
    for k,q,A,B,n in [(6,30,7,833,222),(7,210,11,3559,814),(12,2310,221,3002191,623790)]:
        assert bound(k,k)==n
        phi=sum(gcd(i,q)==1 for i in range(q))
        blocks,rem=divmod(B-A+1,q)
        tail=sum(gcd(i,q)==1 for i in range(A,A+rem))
        assert blocks*phi+tail==n and gcd(B,q)==1
        red=blocks*phi+tail-1
        assert red<n
        slope=F(phi,q*(n-1))
        rows.append(dict(k=k,Q=q,A=A,B=B,R=n,D=B-A,phi=phi,blocks=blocks,
          rem=rem,tail=tail,red_truncate_right=red,density=rat(slope)))
    # A reduction at every recursion step would fail even at R(3,3).
    from itertools import combinations
    for i,j,k in combinations(range(5),3):
        assert len({min(v-u,5-v+u) for u,v in [(i,j),(j,k),(i,k)]})==2
    assert bound(3,3)==6
    return dict(tier='Exact rational',framework='Two prescribed dilations of the same shift',
       table=[[bound(i,j) for j in range(1,13)] for i in range(1,13)],
       rows=rows,red='Colour the pentagon sides red and its diagonals blue. No monochromatic triangle.')
if __name__=='__main__':
    assert __debug__
    data=json.dumps(run(),indent=2)+'\n'
    if len(sys.argv)==2:Path(sys.argv[1]).write_text(data)
    else:print(data,end='')
