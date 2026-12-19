"""Exact stationary row prices by finite shortest paths. Run next to r36_lag_exact.json."""
from math import lcm
from fractions import Fraction as Q
import json
from pathlib import Path
def check(A,B,s,c):
    den=lcm(A.denominator,B.denominator,s.denominator,c.denominator)
    a,b,r,w=(int(v*den) for v in [A,B,s,c])
    m=1+(r+2*a-1)//(2*a) # alphabet 0,...,ceil(s/(2A))
    d=[[0]*m for _ in range(m)]
    shifts=[[(a*(k-1)+b*j-r)*k-w for k in range(m)] for j in range(m)]
    for step in range(m*m+1):
        e=[]
        for j,col in enumerate(zip(*d)):
            # Lower envelope of col[i] + i*k*den, with i decreasing.
            h=[]
            for i in range(m-1,-1,-1):
                while len(h)>1:
                    u,v=h[-2],h[-1]
                    if (col[v]-col[u])*(v-i)<(col[i]-col[v])*(u-v):break
                    h.pop()
                h.append(i)
            z=0
            row=[]
            for k,offset in enumerate(shifts[j]):
                while z+1<len(h) and col[h[z+1]]-col[h[z]]<=(h[z]-h[z+1])*k*den:z+=1
                i=h[z]
                row.append(min(d[j][k],col[i]+i*k*den+offset))
            e.append(row)
        if e==d:return step
        d=e
    raise ArithmeticError((s,c))
if __name__=='__main__':
    data=json.loads(Path(__file__).with_name('r36_lag_exact.json').read_text())
    A,B=Q(*data['A']),Q(*data['B'])
    longest=0
    for count,(s,c) in enumerate(data['lines'],1):
        longest=max(longest,check(A,B,Q(*s),Q(*c)))
        if count%100==0:print(count,longest,flush=True)
    print('All',count,'prices hold. Longest relaxation',longest)

# Evaluate the supporting lines and the four corners of the feasible mixing box.
from collections import Counter,defaultdict
from math import factorial,prod
def parts(n,lo=1):
    if n==0: yield ()
    for i in range(lo,n+1):
        for v in parts(n-i,i):yield (i,)+v
def z(v):return prod(i**j*factorial(j) for i,j in Counter(v).items())
def metrics(d):
    n=len(d)
    return [Q(sum(d),n),Q(sum(i*(i-1) for i in d),n),
            *(Q(sum(i*d[(j-k)%n] for j,i in enumerate(d)),n) for k in (1,2))]
if __name__=='__main__':
    K=Q(31,20)
    result=Q(*data['value'])
    prices={tuple(v):Q(*p) for v,p in data['marks']}
    assert set(prices)=={v for k in range(11) for v in parts(k)}
    lines={Q(*s):Q(*b) for s,b in data['lines']}
    y=defaultdict(Q)
    for a,r in prices.items():
        for v in parts(20-sum(a)):
            y[tuple(sorted(a+v))]+=r/z(v)
    lower=sum(prices.values())-K*(A+B)
    radius=Q(*data['radius'])
    assert A>0 and B>0 and radius>Q(56,10**8)
    for u,v in [(0,0)]+[(i*radius,j*radius) for i in (1,-1) for j in (1,-1)]:
        total=[Q(0)]*3
        h={(20,):0}
        for (row,s,mix),directions in zip(data['rows'],data['directions'],strict=True):
            row=tuple(row)
            mu=Q(10,min(row))
            p=[1,0,0,0,0]
            for i in row:
                for k in range(4,i-1,-1):p[k]-=p[k-i]
            W=Q(20*sum((5-i)*c for i,c in enumerate(p))**2,75*z(row))/mu**2
            if u==v==0:
                s=Q(*s)
                lower+=W*lines[s]+2*min(0,W*s*mu-y[row])
            norm=t=0
            for (d,b),(dx,dy) in zip(mix,directions,strict=True):
                alpha=Q(*b)+u*Q(*dx)+v*Q(*dy)
                assert alpha>=0 and all(type(x)==int and x>=0 for x in d)
                norm+=alpha
                m,*g=metrics(d)
                t+=alpha*m
                for j,x in enumerate(g):total[j]+=W*alpha*x
            assert norm==1 and 0<=t<=2*mu and row not in h
            h[row]=t/mu
        assert set(h)==set(parts(20))
        for a in prices:
            assert sum(h[tuple(sorted(a+v))]/z(v) for v in parts(20-sum(a)))==1
        assert total==[K+u,K+v,result-u*A-v*B]
    assert lower==result
    print('Exact minimum',result)
