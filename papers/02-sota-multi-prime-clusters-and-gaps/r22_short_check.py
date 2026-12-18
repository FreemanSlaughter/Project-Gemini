"""Finite omission witnesses at two dimensions reported by Lewulis."""
from pathlib import Path
from math import isqrt
import json

def check(ok):
    if not ok:
        raise ValueError("Invalid finite witness")

def verify(data):
    k,a,b=data['K'],data['lo'],data['hi']
    check((k,b-a) in [(3438,31072),(197454,2555516)])
    sieve=bytearray([1])*(k+1)
    for p in range(2,isqrt(k)+1):
        if sieve[p]:
            for j in range(p*p,k+1,p):sieve[j]=0
    primes=[p for p in range(2,k+1) if sieve[p]]
    check(len(primes)==len(data['excluded']))
    alive=bytearray([1])*(b-a+1)
    for p,r in zip(primes,data['excluded']):
        check(type(r)==int and 0<=r<p)
        for i in range((r-a)%p,len(alive),p):alive[i]=0
    count=sum(alive)
    check(count>=k)
    h=[a+j for j,m in enumerate(alive) if m]
    span=min(y-x for x,y in zip(h,h[k-1:]))
    check((count,span) in [(3438,31072),(197455,2555504)])
    print(k,a,b,len(primes),count,span)

cert=json.loads(Path(__file__).with_name("r22_short.json").read_text())
check([c["K"] for c in cert]==[3438,197454])
for c in cert:verify(c)
