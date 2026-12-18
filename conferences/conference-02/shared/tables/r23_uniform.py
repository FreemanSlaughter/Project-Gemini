"""Replay all ordinary and one-prime-exempt pools for the S3 transfer.
The 127 odd conductors with even character per dimension are checked by
r23_smooth.cpp. Its stdout can be supplied as the only argument.
"""
from math import isqrt
from pathlib import Path
import json,sys
def check(c):
    if not c:raise ValueError('pool failed')
def table(rows):
    out={}
    for k,cap in [(455,7358),(209000,5919888)]:
        for p in [29,31,37,41,43,47,53,59,61,67]:
            n=(2*(k-1)*p)//(p-1)+1
            key=f'k{k}_p{p}'
            a,b,r=rows[key]
            flags=bytearray([1])*(n+1)
            for q in range(2,isqrt(n)+1):
                if flags[q]:flags[q*q::q]=bytes(len(flags[q*q::q]))
            ps=[q for q in range(3,n+1,2) if flags[q] and (p==67 or q!=p)]
            check(len(ps)==len(r))
            alive=bytearray([1])*(b-a+1)
            for q,x in zip(ps,r):
                check(type(x)==int and 0<=x<q)
                start=(x-a)%q
                alive[start::q]=bytes(len(alive[start::q]))
            check(sum(alive)==n and alive[0] and alive[-1] and sum(alive[:-1])==n-1)
            check(n*(p-1)>2*p*(k-1)>=(n-1)*(p-1))
            check(2*(b-a)<=cap)
            out[key+'_diameter']=2*(b-a)
            out[key+'_size']=n
            print(k,p,n,2*(b-a))
    out.update(length455=7358,length209000=5919888,smooth455=7272,smooth209000=5649208,cases=127)
    return {k:dict(num=n,den=1) for k,n in out.items()}
if __name__=='__main__':
    data=json.loads(Path(__file__).with_suffix('.json').read_text())
    check(table(data['rows'])==data['rationals'])
    if len(sys.argv)>1:
        check(data['direct']==[list(map(int,ln.split())) for ln in Path(sys.argv[1]).read_text().splitlines()])
