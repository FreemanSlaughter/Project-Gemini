"""Python 3.10+. Quadratic residue tuples and score arithmetic for the S3 compositum."""
import json
from pathlib import Path
from math import isqrt
from fractions import Fraction as F
def check(c):
    if not c:raise ValueError("certificate mismatch")
def table(rows):
    P=bytearray([1])*209001
    for p in range(2,isqrt(209000)+1):
        if P[p]:P[p*p::p]=bytes(len(P[p*p::p]))
    theta=F(4999,10000)
    out=dict(theta=theta,theta_red=F(4998,10000))
    for k,n in [(455,600174659),(209000,1200274586)]:
        Q=F(n,10**8)
        t=F(1,3) if k==455 else F(1,6)
        check(t*theta*Q>1 and t*out['theta_red']*Q<1)
        out[f'Q{k}']=Q
        for q in [3,11,23,59,229]:
            tag=f'k{k}_q{q}'
            l,r,res=rows[tag]
            ps=[p for p in range(3,k+1,2) if P[p] and p!=q]
            check(P[q] and len(res)==len(ps))
            # Shift h=2j+1, j in [l,r]. First retain nonzero quadratic residues.
            seed=bytearray(q)
            for x in range(1,q):seed[((x*x-1)*pow(2,-1,q)-l)%q]=1
            alive=(seed*((r-l)//q+1))[:r-l+1]
            for p,v in zip(ps,res):
                check(type(v)==int and 0<=v<p)
                j=(v-l)%p
                alive[j::p]=bytes(len(alive[j::p]))
            check(sum(alive)==k and alive[0] and alive[-1] and sum(alive[:-1])==k-1)
            out[tag]=2*(r-l)
            print(k,q,l,r,2*(r-l))
    return {key:dict(num=F(x).numerator,den=F(x).denominator) for key,x in out.items()}
if __name__=='__main__':
    data=json.loads(Path(__file__).with_suffix('.json').read_text())
    check(table(data['rows'])==data['rationals'])
