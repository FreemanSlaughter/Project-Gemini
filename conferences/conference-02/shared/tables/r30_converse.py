"""A zero-prime witness for all projected profiles on modes 1,3,5,7.
See r30_converse.md for the integral derivation and scope.
"""
import json,sys,runpy
from fractions import Fraction as F
from math import factorial as fac, isqrt
from pathlib import Path
from functools import lru_cache
assert __debug__
path=Path(__file__).resolve()
m=runpy.run_path(str(path.with_name('r30_low.py')))
p,q,signed,rat=m['p'],m['q'],m['signed'],m['rat']
def interval(x):return (F(x),F(x))
def add(x,y):return x[0]+y[0],x[1]+y[1]
def sub(x,y):return x[0]-y[1],x[1]-y[0]
def mul(x,y):return m['mul'](x,y)
def scale(x,y):return mul(x,interval(y))
def div(x,y):
    assert y[0]*y[1]>0
    return mul(x,(1/y[1],1/y[0]))
def out(x,n=10**8):return F(x[0]*n//1,n),F(-((-x[1]*n)//1),n)
def get(pair):return tuple(F(x['num'],x['den']) for x in pair)
def encode(pair):return list(map(rat,pair))
def det(a):
    x,y,z=a
    terms=[mul(x[i],sub(mul(y[(i+1)%3],z[(i+2)%3]),mul(y[(i+2)%3],z[(i+1)%3]))) for i in range(3)]
    return add(add(*terms[:2]),terms[2])
K=48
s=F(isqrt(2*10**80),10**40)
t=s+F(1,10**40)
cos=[1,1,-1,-1,-1,-1,1,1]
@lru_cache(None)
def beta(n,b):
    lo=sum(b**i/i for i in range(n,n+80))
    return lo,lo+b**(n+80)/((n+80)*(1-b))
def giant(c,k,b):
    assert k in (3,5,7) and 0<b<=F(1,2)
    e=[F(1)]+[F(0)]*(k-2)
    total=interval(0)
    for n in range(1,K+1):
        z=F(sum(v*(2*i+1)**n*cos[(2*i+1-2*n)%8] for i,v in enumerate(c)),2**(n+1)*fac(n))
        coeff=scale((s*p**n,t*q**n),z)
        total=add(total,scale(mul(coeff,beta(n,b)),e[-1]))
        for j in range(k-2,0,-1):e[j]+=e[j-1]/n
    # e_(k-2) <= prod_{j<n}(1+1/j)=n. Bound the remaining exponential series.
    u=q*7*b/2
    assert u/(K+2)<F(1,2)
    rem=2*sum(map(abs,c))*u**(K+1)/(fac(K+1)*(1-b))
    return add(total,(-rem,rem))
def moment_row(j):
    c=[-1,0,0,0]
    c[j]=1
    if j==1:c=[-v for v in c]
    v=signed(c)
    E,G,S3,S5=[get(v[key]) for key in ('E','G','3','5')]
    x,y,h=F(3,16),F(7,16),F(1,2)
    A=giant(c,3,x)
    B=sub(S3,giant(c,3,y))
    C=add(sub(giant(c,5,h),giant(c,5,x)),sub(sub(sub(sub(E,G),S3),S5),giant(c,7,h)))
    return [out(z) for z in (A,B,C,E)]
def certify():
    matrix=[moment_row(j) for j in (1,2,3)]
    for r in matrix:print('row',[(int(a*10**8),int(b*10**8)) for a,b in r])
    den=det([r[:3] for r in matrix])
    numer=[det([[r[3] if i==j else r[i] for i in range(3)] for r in matrix]) for j in range(3)]
    boxes=[out(div(z,den)) for z in numer]
    print('weights',[(int(a*10**8),int(b*10**8)) for a,b in boxes])
    cap=F(3261 if '--red' in sys.argv else 3262,1000)
    assert all(0<a<=b<cap for a,b in boxes),'Cramer box escapes cap'
    doc=dict(K=K,cap=rat(cap),rows=[list(map(encode,r)) for r in matrix],det=encode(den),
             numerators=list(map(encode,numer)),weights=list(map(encode,boxes)))
    f=path.with_suffix('.json')
    if '--write' in sys.argv:f.write_text(json.dumps(doc,indent=1)+'\n')
    assert json.loads(f.read_text())==doc
    print('PASS')
if __name__=='__main__':certify()
