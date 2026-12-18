"""Python 3.10+. Replay the prime-index bound and the large-prime cubic case."""
import json
from pathlib import Path
from fractions import Fraction as F
from math import prod,isqrt

def check(b):
    if not b:raise ArithmeticError("index check")
def sieve(z):
    a=bytearray([1])*(z+1)
    for i in range(2,isqrt(z)+1):
        if a[i]:a[i*i::i]=bytes(len(a[i*i::i]))
    return [i for i in range(2,z+1) if a[i]]
def verify(data):
    primes=sieve(49*1400+1)
    def up(n):
        for p in primes:
            if p>n:return
            yield p
    cost=49*prod(F(p,p-1) for p in up(47))
    def total(t):
        return cost*F(t,t-1)*prod(1+F(1,2*i*t) for i in range(1,25))
    check(353<cost<total(1400)<354)
    check(total(1399)>354)
    def allowed(h,p):return p==h or (p-1)%h==0
    cases=data["initial"]
    check([row[0] for row in cases]==list(up(1399)))
    for h,need,actual,*r in cases:
        t=bytearray([1])*(177*h+1)
        check(len(r)==14)
        for p,x in zip(list(up(47))[1:],r):
            check(0<=x<p)
            t[x::p]=bytes(len(t[x::p]))
        check(sum(t)==actual>=need)
        def left(n):
            for p in up(49*h+1):
                if p>47 and allowed(h,p):n-=n//p
            return n
        check(left(need)>49*h>=left(need-1))
    T=data["pool"]
    check(len(T)==len(set(T))==149 and max(T)-min(T)==888)
    check([p for p in up(149) if len({x%p for x in T})==p]==[53,59])
    check(149*78>147*79>=148*78)
    def row(a):return dict(num=a.numerator,den=a.denominator)
    return {k:row(x) for k,x in dict(cost=cost,large=total(1400),red=total(1399),
        cases=len(cases),linear=354,cubic=888,small_targets=88572).items()}
if __name__=='__main__':
    data=json.loads(Path(__file__).with_suffix('.json').read_text())
    check(verify(data)==data['rationals'])
    print("finite rows, red tests, 149-point pool and tail checked")
