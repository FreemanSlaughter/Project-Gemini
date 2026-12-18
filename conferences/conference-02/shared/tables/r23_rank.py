"""Python 3.10+. Upper bound sieve for the rank-two recurrence.
An unstruck composite only increases the certified bound.
"""
from fractions import Fraction as F
from math import isqrt,prod
from pathlib import Path
import json

def check(c):
    if not c: raise ArithmeticError('rank two bound')
def primes(m):
    a=bytearray([1])*(m+1)
    for p in range(2,isqrt(m)+1):
        if a[p]:a[p*p::p]=bytes(len(a[p*p::p]))
    return [p for p in range(2,m+1) if a[p]]

def costs(ell,d,x,P):
    y=z=x*ell**2
    n=y//d
    a=bytearray([1])*(n+1)
    for p in P:
        if p==ell:continue
        # Strike only id+1 divisible by p and >=p^2.
        lo=(p*p-1+d-1)//d
        if lo>n:break
        b=lo+(-pow(d,-1,p)-lo)%p
        if b<=n:a[b::p]=bytes((n-b)//p+1)
    for i in range(n,0,-1):
        if a[i] and i*d+1>47:
            if i%ell:y+=y//(i*d)
            z+=z//(i*d)
    return y,z

def run():
    P=primes(8192)
    rows=[]
    for ell in primes(47):
        d=1;x=49
        while d<(65536 if ell==2 else 512):
            d*=ell
            x,z=costs(ell,d,x,P)
            rows.append([ell,d,x,z])
    return rows
def table(rows):
    P=prod(F(p,p-1) for p in primes(47))
    for l,d,y,z in rows:
        check(y<=z and z<=d*d*(F(75144,1000) if l==2 else 63))
    t2=F(75144,1000)/(1-F(26,65536))
    todd=63/(1-F(19,512))
    large=49*F(53,52)/(1-F(13,53))
    red=F(rows[15][-1],65536**2)*P
    check(rows[15]==[2,65536,322736106230,322740297169])
    check(todd<t2 and large<t2<76 and 541<red<P*t2<542)
    return {k:dict(num=v.numerator,den=v.denominator)
            for k,v in dict(P=P,dyadic=t2,odd=todd,large=large,red=red,final=t2*P).items()}
if __name__=='__main__':
    data=json.loads(Path(__file__).with_suffix('.json').read_text())
    rows=run()
    check(rows==data['rows'] and table(rows)==data['rationals'])
    print(len(rows),'rows and all tail tests passed')
