"""Replay the two-primary-factor bound for consecutive prime pairs."""
from math import prod,isqrt
from fractions import Fraction as F
from pathlib import Path
import json
from itertools import combinations

def check(ok):
    if not ok:raise ArithmeticError("two factors")
def primes(m):
    a=bytearray([1])*(m+1)
    for p in range(2,isqrt(m)+1):
        if a[p]:a[p*p::p]=bytes(len(a[p*p::p]))
    return [p for p in range(2,m+1) if a[p]]
P=primes(2048)
wheel=prod(F(p,p-1) for p in primes(47))
def run(k,l,limit,seq=''):
    moves=list(seq)
    y=49
    u,v=1,1
    while min(k*u,l*v)<=limit:
        if (moves.pop(0)=='a' if moves else k*u<l*v):
            u*=k;d=u;q=k;other=l*v
        else:
            v*=l;d=v;q=l;other=k*u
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
    check(not moves)
    return u,v,y
def value(k,l,x):
    u,v,y=x
    return F(y,u*v)*prod(F(q,q-1) for q in (k,l) if q>47)

def verify():
    rows=[]
    best=0
    for k,l in combinations(primes(256),2):
        if (k,l)==(2,3):continue
        u,v,y=run(k,l,4096 if (k,l)==(2,5) else 2048)
        rows.append([k,l,u,v,y])
        if (k,l)!=(2,5):
            best=max(best,value(k,l,(u,v,y)))
    check(len(rows)==1430 and rows[0]==[2,5,4096,3125,909129294])
    check(rows[1]==[2,7,2048,343,48531250] and best==F(48531250,2048*343))
    check(F(27,10)**10>76*256 and F(27,10)**13>76*4096)
    prefixes=[(k,*run(k,257,256)) for k in primes(256)]
    check(max(F(y,u)*(F(k,k-1) if k>47 else 1) for k,u,v,y in prefixes)==F(15578,256)<61)
    large=61*F(257,256)/(1-F(36,256))
    rest=best/(1-F(45,2048))
    small=F(909129294,4096*3125)/(1-F(45,4096))
    check(max(large,rest)<small<76 and 517<wheel*small<518)
    plain=run(2,3,8192)
    check(plain==(8192,6561,4081161525) and 535<wheel*value(2,3,plain))
    rat=dict(P=wheel,large=large,rest=rest,small=small,upper=small*wheel,red=wheel*value(2,3,plain))
    return dict(prefixes=[list(x) for x in prefixes],rows=rows,rationals={k:dict(num=v.numerator,den=v.denominator) for k,v in rat.items()})
if __name__=='__main__':
    data=json.loads(Path(__file__).with_suffix('.json').read_text())
    check(verify()==data['verified'])
    print('All 1430 pairs and three tails passed, plain (2,3) at 535 and (2,5) estimate at 517 fail')
