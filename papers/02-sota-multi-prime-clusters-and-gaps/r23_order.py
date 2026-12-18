"""Replay the nonmonotone local orders. Each signed integer encodes p-1,
with a negative sign selecting a prime for simultaneous averaging.
"""
from math import prod,isqrt
from fractions import Fraction as F
from pathlib import Path
import json
def check(q):
    if not q: raise ArithmeticError('local order')
def primes(n):
    a=bytearray([1])*(n+1)
    for p in range(2,isqrt(n)+1):
        if a[p]:a[p*p::p]=bytes(len(a[p*p::p]))
    return [p for p in range(2,n+1) if a[p]]
def run(tag,initial,limit=65536):
    mix=tag=='M'
    steps=list("22323223223232" if mix else "")
    r=2 if tag=='R' else 1
    u=v=1;y=49
    deferred=[2,3] if mix else [2]
    rows=[]
    P=primes(8192)
    while (min(2*u,3*v) if mix else 2*u)<=limit:
        if not mix or (steps.pop(0)=='2' if steps else 2*u<3*v):
            u*=2;d=u;q=2;other=3*v
        else:
            v*=3;d=v;q=3;other=2*u
        y*=q**r
        M=(u*v)**r
        if len(rows)<len(initial):
            order=initial[len(rows)]
            check(y<=120*M)
            eligible=[p-1 for p in primes(120*M+1) if p>(3 if mix else 2) and
                        (p-1)%d==0 and (p-1)%(d*q) and (not mix or (p-1)%other)]
            check(sorted(map(abs,order))==eligible)
            for a in order:
                if a<0:deferred.append(1-a)
                else:y+=y//a
        else:
            n=y//d
            a=bytearray([1])*(n+1)
            for s in ([q,other] if mix else [q]):a[::s]=bytes(n//s+1)
            for p in P:
                if p==q:continue
                lo=(p*p-1+d-1)//d
                if lo>n:break
                b=lo+(-pow(d,-1,p)-lo)%p
                if b<=n:a[b::p]=bytes((n-b)//p+1)
            for i in range(n,0,-1):
                if a[i]:y+=y//(i*d)
        rows.append([u,v,M,y])
    return rows,sorted(deferred)
def wheel(w):
    return prod(F(p,p-1) for p in w)

def verify(orders):
    check(set(orders)==set("CRM"))
    result={}
    rats={}
    for t,bound,stages in [('C',418,6),('R',518,4),('M',535,6)]:
        check(len(orders[t])==stages)
        rows,w=run(t,orders[t])
        check(len(set(w))==len(w))
        x=F(rows[-1][-1],rows[-1][-2])
        z=wheel(w)
        tail=x/(1-F(40,65536))
        check(tail<105 and bound-1<x*z<tail*z<bound)
        result[t]=dict(rows=rows,averaged=w)
        rats.update({t+'_wheel':z,t+'_x':x,t+'_red':x*z,t+'_upper':tail*z})
    check(105*65536<F(8,3)**17 and 3**11>=2*65536)
    P=wheel(primes(47))
    ps=set(primes(60*19683+1))
    odd=[]
    for ell in [3,5,7,11]:
        d=1
        y=49
        while d<8192:
            d*=ell
            y*=ell
            for i in range(60,0,-1):
                if i%ell and i*d+1 in ps and i*d+1>47:y+=y//(i*d)
            check(y<=56*d)
            odd.append([ell,d,y])
    check(sum(F(1,i) for i in range(1,61) if i*13+1>47 and i*13+1 in ps)<1)
    check(max(56/(1-F(5,8192)),49/(1-F(1,13)-F(2,156)),49*F(53,52)/(1-F(2,16)))<F(115,2))
    check(P*F(115,2)<418 and max(63/(1-F(19,512)),49*F(53,52)/(1-F(13,53)))*P<518)
    result['odd_cyclic']=odd
    result['rationals']={k:dict(num=v.numerator,den=v.denominator) for k,v in rats.items()}
    return result
if __name__=='__main__':
    data=json.loads(Path(__file__).with_suffix('.json').read_text())
    check(verify(data["orders"])==data["verified"])
    print("All orders, sieve stages, tails and three red controls passed")
