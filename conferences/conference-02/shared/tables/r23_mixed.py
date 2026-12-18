"""Exact upper recurrence for cyclic 2,3-primary quotients. Python >=3.10."""
from math import prod,isqrt
from fractions import Fraction as F
from pathlib import Path
import json

def check(ok):
    if not ok:raise ArithmeticError("mixed certificate failed")

def primes(m):
    a=bytearray([1])*(m+1)
    for p in range(2,isqrt(m)+1):
        if a[p]:a[p*p::p]=bytes(len(a[p*p::p]))
    return [p for p in range(2,m+1) if a[p]]

def run(limit=65536):
    P=primes(8192)
    y=49
    u,v=1,1
    rows=[]
    steps=list("22323223223232")
    while min(2*u,3*v)<=limit:
        if (steps.pop(0)=='2' if steps else 2*u<3*v):
            u*=2
            d=u
            q=2
            other=3*v
        else:
            v*=3
            d=v
            q=3
            other=2*u
        y*=q
        n=y//d
        a=bytearray([1])*(n+1)
        for s in (q,other):a[::s]=bytes(n//s+1)
        for p in P:
            if p==q:continue
            lo=(p*p-1+d-1)//d
            if lo>n:break
            b=lo+(-pow(d,-1,p)-lo)%p
            if b<=n:a[b::p]=bytes((n-b)//p+1)
        for i in range(n,0,-1):
            if a[i] and i*d>46:y+=y//(i*d)
        rows.append([d,u,v,n,y])
    return rows

def table(rows):
    P=prod(F(p,p-1) for p in primes(47))
    check(len(rows)==26 and rows[-1]==[65536,65536,59049,4461309,292384313371])
    x=F(rows[-1][-1],65536*59049)
    check(76*65536<F(8,3)**16 and 3*19<2*29 and 3**11>=2*65536)
    t=x/(1-F(29,65536))
    check(544<x*P<t*P<545 and t<76)
    check(49*F(101,100)/(1-F(3,32))<61)
    return {k:dict(num=v.numerator,den=v.denominator)
            for k,v in dict(P=P,ratio=x,tail=t,red=x*P,upper=t*P).items()}

if __name__=='__main__':
    data=json.loads(Path(__file__).with_suffix('.json').read_text())
    rows=run()
    check(rows==data['rows'] and table(rows)==data['rationals'])
    print(len(rows),'mixed rows, tail tests and 544 red passed')
