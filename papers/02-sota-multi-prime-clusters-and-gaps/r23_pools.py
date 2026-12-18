"""Ordinary pools for the S3 bounds."""
from math import isqrt
from pathlib import Path
import json
def check(c):
    if not c:raise ValueError('pool failed')
def table(rows):
    out={}
    for k in [455,209000]:
        n=3*k-2
        a,b,r=rows[str(n)]
        flags=bytearray([1])*(n+1)
        for p in range(2,isqrt(n)+1):
            if flags[p]:flags[p*p::p]=bytes(len(flags[p*p::p]))
        ps=[p for p in range(3,n+1,2) if flags[p]]
        check(len(ps)==len(r))
        alive=bytearray([1])*(b-a+1)
        for p,x in zip(ps,r):
            check(0<=x<p)
            start=(x-a)%p
            alive[start::p]=bytes(len(alive[start::p]))
        check(sum(alive)==n and alive[0] and alive[-1] and sum(alive[:-1])==n-1)
        check(n>3*(k-1)==n-1)
        out[str(k)]=dict(num=2*(b-a),den=1)
    return out
if __name__=='__main__':
    data=json.loads(Path(__file__).with_suffix('.json').read_text())
    check(table(data['rows'])==data['rationals'])
    print(data['rationals'])
