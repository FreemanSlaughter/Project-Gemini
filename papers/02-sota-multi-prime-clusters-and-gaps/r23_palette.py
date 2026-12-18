"""Exact 50-point minima and sign windows. Python 3.10+, standard library only.
Run python3 r23_palette.py to replay r23_palette.json.
"""
from math import isqrt,gcd
from pathlib import Path
import json

def check(c):
    if not c:raise ValueError("failed certificate")

def prime(p):return p>=2 and all(p%i for i in range(2,isqrt(p)+1))
def sign(p,e):return {i for i in range(1,p) if pow(i,(p-1)//2,p)==e%p}

P=[p for p in range(3,50) if all(p%d for d in range(2,isqrt(p)+1))]
def test(m,S,D):
    masks=[[sum(1<<j for j in range(i,D+1,2*p)) for i in range(0,2*p,2)] for p in P if m%p]
    def possible(x,j):
        if x.bit_count()<50:return 0
        for b in range(j,len(masks)):
            row=masks[b]
            if all(x&r for r in row):
                for r in row[1:]:
                    y=possible(x&~r,b+1)
                    if y:return y
                return 0
        return x
    for a in S:
        bits=sum(1<<j for j in range(0,D+1,2) if (a+j)%m in S)
        x=possible(bits,0)
        if x:return [a+j for j in range(0,D+1,2) if (x>>j)&1][:50]
    return []
def best(m,S,d):
    y=test(m,S,d)
    while y:
        last=y
        y=test(m,S,last[-1]-last[0]-1)
    return last

def verify_tuple(y,k):
    check(len(set(y))==len(y)==k and y==sorted(y))
    for p in range(2,k+1):
        if prime(p):check(len({x%p for x in y})<p)
def row(m,S,y,d):
    verify_tuple(y,50)
    check(y[-1]-y[0]<=d and all(x%m in S and gcd(x,m)==1 for x in y))
def rationals(data):
    r={'pool89':486,'pool98':546,'threshold89':1202,'threshold98':198}
    for v in data['minima']:r[v['name']]=v['D']
    return {k:dict(num=n,den=1) for k,n in r.items()}
def bound(p):
    if p==3:return 510
    return 486 if p%4==3 else 546
def small():
    for p in range(3,1202,2):
        if prime(p) and (p%4==3 or p<=546):
            for e in (-1,1):yield p,e
def run(data):
    check(data['rationals']==rationals(data))
    for n,d in [(89,486),(98,546)]:
        y=data['pool'+str(n)]
        verify_tuple(y,n)
        check(y[0]==0 and y[-1]==d)
    for v in data['minima']:
        m,S,d=v['m'],set(v['allowed']),v['D']
        row(m,S,v['tuple'],d)
        check(not test(m,S,d-1))
        if v['name'].startswith('minus_'):check(S==sign(m,-1))
    for p,e in small():row(p,sign(p,e),data['finite'][f'{p}_{e}'],bound(p))
    check(8*1202>89*89+19*89>=8*1201)
    check(98*198-98**2>99*98>=98*197-98**2)
    print(len(data['minima']),'minima verified;',len(data['finite']),'finite sign witnesses; both pools and red thresholds verified.')
if __name__=='__main__':run(json.loads(Path(__file__).with_suffix('.json').read_text()))
