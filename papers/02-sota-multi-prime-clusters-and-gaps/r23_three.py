"""Exact majorants for local charges with at most three primary factors."""
from math import prod,isqrt
from fractions import Fraction as F
from pathlib import Path
import json
def check(b):
    if not b:raise ArithmeticError("R=3 certificate")
def primes(n):
    a=bytearray([1])*(n+1)
    for p in range(2,isqrt(n)+1):
        if a[p]:a[p*p::p]=bytes(len(a[p*p::p]))
    return [p for p in range(2,n+1) if a[p]]
P=primes(8192)
W=2000
L=75
N=210*1000
T=10**12
def charge(q,d):
    n=min(N,L*d*d)
    a=bytearray([1])*(n+1)
    a[::q]=bytes(n//q+1)
    for p in P:
        if p==q:continue
        lo=(p*p-1+d-1)//d
        if lo>n:break
        b=lo+(-pow(d,-1,p)-lo)%p
        if b<=n:a[b::p]=bytes((n-b)//p+1)
    total=0
    for i in range((W+d-1)//d,n+1):
        if a[i]:total+=(T+i*d-1)//(i*d)
    j=0
    while N<<j<L*d*d:j+=1
    return total,j
def run():
    rows=[];costs=[]
    for q in P:
        if q>1024:break
        d=q;s=F(0)
        while d<8192:
            total,j=charge(q,d)
            rows.append([q,d,total,j])
            s+=F(total,T)+F(48*j,210*d)
            d*=q
        s+=F(52 if q==2 else 26,8192)
        costs.append((s,q))
    return rows,sorted(costs,reverse=True)

def verify():
    rows,vals=run()
    check(len(rows)==221 and [q for _,q in vals[:3]]==[2,3,5])
    check(all(v<F(c,10000) for (v,q),c in zip(vals,[1701,968,816])))
    check((F(27,10)**23>L*8192**2) and (2**27>L*1024**2))
    check(F(60,1024)+F(1,W)<F(6,100))
    z=prod(F(p,p-1) for p in P if p<=W)
    check(z<F(13574,1000))
    y=49/(1-F(3485,10000)/128)**128
    check(y<75 and 942<y*z<y*F(13574,1000)<943)
    rat=dict(P=z,ratio=y,red=y*z,upper=y*F(13574,1000))
    return dict(rows=rows,totals=[[q,v.numerator,v.denominator] for v,q in vals],
                rationals={k:dict(num=v.numerator,den=v.denominator) for k,v in rat.items()})
if __name__=='__main__':
    data=json.loads(Path(__file__).with_suffix('.json').read_text())
    check(verify()==data['verified'])
    print("221 stage bounds, tails, 943 upper and 942 red passed")
