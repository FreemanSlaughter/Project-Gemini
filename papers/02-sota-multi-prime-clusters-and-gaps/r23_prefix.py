"""Mixed quotient prefix certificate. Python 3.10+ with standard library only."""
from fractions import Fraction as F
from math import prod,isqrt
from itertools import combinations_with_replacement
from pathlib import Path
from functools import lru_cache
import json

def check(ok):
    if not ok:raise ArithmeticError("prefix certificate")
def primes(n):
    a=bytearray([1])*(n+1)
    for p in range(2,isqrt(n)+1):
        if a[p]:a[p*p::p]=bytes(len(a[p*p::p]))
    return [p for p in range(2,n+1) if a[p]]
P=primes(8192)
T=10**12
N=210000

def screen(d,q,n):
    a=bytearray([1])*(n+1)
    a[::q]=bytes(n//q+1)
    for p in P:
        if p==q:continue
        lo=(p*p-1+d-1)//d
        if lo>n:break
        b=lo+(-pow(d,-1,p)-lo)%p
        if b<=n:a[b::p]=bytes((n-b)//p+1)
    return a

@lru_cache(maxsize=256)
def classes(d,q,n):
    a=screen(d,q,n)
    return [i*d for i in range(n,46//d,-1) if a[i]]

def prefix(B,cut):
    y=49;m=1
    U={q:1 for q in B}
    for d,q in sorted((q**i,q) for q in set(B) for i in range(1,9) if q**i<=cut):
        U[q]=d
        y*=q**B.count(q);m*=q**B.count(q)
        check(y<100*m)
        other=[t*U[t] for t in set(B) if t!=q]
        for a in classes(d,q,100*m//d):
            if a<=y and all(a%t for t in other):y+=y//a
    check(y<100*m)
    return y,m

def tails():
    out={}; trace=[]
    for q in primes(1024):
        s=F(0)
        d=q
        while d<8192:
            if d>47:
                n=min(N,100*d*d)
                a=screen(d,q,n)
                total=sum((T+i*d-1)//(i*d) for i in range(1,n+1) if a[i])
                j=0
                while N<<j<100*d*d:j+=1
                v=F(total,T)+F(48*j,210*d)
                trace.append([q,d,total,j])
                s+=v
                if d<=256 and q<=47:out[q,256]=out.get((q,256),0)-v
            d*=q
        s+=F(54 if q==2 else 27,8192)
        if q>47:
            check(s+F(1,q-1)<F(55,1000))
        else:
            out[q,47]=s
            out[q,256]=s+out.get((q,256),0)
    return out,trace

def verify():
    check(100*8192**2<F(27,10)**24 and 100*1024**2<2**27)
    check(F(30,1024)+F(1,1024)<F(55,1000))
    costs,trace=tails()
    rows=[]
    for n in range(4):
        for b in combinations_with_replacement(primes(47),n):
            cut=256 if b in ((2,2,3),(2,3,5)) else 47
            y,m=prefix(b,cut)
            z=sum((costs[q,cut] for q in set(b)),F(55,1000)*(3-n))
            j=-(-z.numerator*100000//z.denominator)
            rows.append([list(b),cut,y,m,j])
    def bound(row):
        b,c,y,m,j=row
        return F(y,m)/(1-F(j,3200000))**32
    worst=max(rows,key=bound)
    P0=prod(F(p,p-1) for p in primes(47))
    x=bound(worst)
    print(len(rows),len(trace),worst,float(x),float(x*P0))
    check(len(rows)==816 and worst[0]==[2,2,3] and x<100 and 677<x*P0<678)
    rats=dict(P=P0,worst=x,final=x*P0)
    return dict(rows=rows,tail=trace,rationals={k:dict(num=v.numerator,den=v.denominator) for k,v in rats.items()})
if __name__=='__main__':
    data=json.loads(Path(__file__).with_suffix('.json').read_text())
    check(verify()==data["verified"])
    print("All prefixes and tails, 678 upper and 677 red passed")
