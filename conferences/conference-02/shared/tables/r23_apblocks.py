"""DMS Paper 02, forty relative tuples and arithmetic checks.
The three large absolute tuples require r23_wheel_large.cpp as well.
"""
from math import isqrt,prod
from pathlib import Path
from fractions import Fraction as F
import json

K=(3520,210000,2520,121000)
S=(1,3,5,7,15,21,35,105,1155,15015)
def check(c):
    if not c:raise ValueError("certificate failed")
def table(data):
    primes=bytearray([1])*(max(K)+1)
    for p in range(2,isqrt(max(K))+1):
        if primes[p]:
            for j in range(p*p,len(primes),p):primes[j]=0
    odd=[p for p in range(3,len(primes)) if primes[p]]
    out={}
    for s in S:
        spans=[]
        for k in K:
            tag=f'k{k}_s{s}'
            l,r,res=data['rows'][tag]
            ps=[p for p in odd if p<=k and s%p]
            check(len(res)==len(ps))
            alive=bytearray([1])*(r-l+1)
            for p,v in zip(ps,res):
                check(type(v)==int and 0<=v<p)
                j=(v-l)%p
                alive[j::p]=bytes(len(alive[j::p]))
            check(sum(alive)==k and alive[0] and alive[-1] and sum(alive[:-1])<k)
            spans.append(r-l)
            out[tag]=r-l
        print(s,*spans)
    # BV threshold from the displayed lower endpoints
    theta=F(4999,10000)
    for m,q in [(2,F("8.0038766552")),(3,F("12.0174571216"))]:
        check(theta*q>2*m and F(499,1000)*q<2*m)
        out['Q'+str(m)]=q
    out.update(theta=theta,theta_red=F(499,1000))
    U=178074168917;A=7883000675
    ps=(3,5,7,11,13,17,19,23,29)
    rs=(0,3,0,5,4,2,1,10,11)
    M=prod(ps)
    check(all(any(j%p==r for p,r in zip(ps,rs)) for j in range(22)))
    check(23*A<=U+M<23*(A+1) and M<A)
    out.update(U=U,A=A,M=M,piU=7162650057,piA=362650057,piRed=7162650056)
    check(2*(out['piU']-out['piA'])==13600000000>2*(out['piRed']-out['piA']))
    for m,k,d,old in [(2,2520,2*out['k2520_s1'],23746),(3,121000,2*out['k121000_s1'],1640600),
                      (4,5660000,93366706,99678546),(5,268000000,5675557918,5973999998),
                      (6,13600000000,2*U,358299999998)]:
        check(d<old)
        for key,v in dict(k=k,diameter=d,old=old,gain=old-d).items():out[f'm{m}_{key}']=v
        print('absolute',k,d,old-d)
    return {key:dict(num=F(x).numerator,den=F(x).denominator) for key,x in out.items()}
if __name__=='__main__':
    doc=json.loads(Path(__file__).with_suffix('.json').read_text())
    check(doc['rationals']==table(doc))
