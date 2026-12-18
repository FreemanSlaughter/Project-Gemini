"""Exact replay of ordinary and distinguished-block inequalities at level 1/2."""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter,defaultdict
from itertools import combinations
from math import comb
import json,sys
assert __debug__
root=Path(__file__).resolve().parent
def parts(total,lo=1):
    if total==0:yield ()
    for a in range(lo,total+1):
        for q in parts(total-a,a):yield (a,)+q
def terms(m,p):
    assert min(p,default=1)>0 and sum(p)<=2*m
    r=sum(p)
    rows={():1}
    for j,c in Counter(p).items():
        rows={q+(j,)*a:b*comb(c,a) for q,b in rows.items() for a in range(min(c,(m-sum(q))//j)+1)}
    for q,b in rows.items():
        if q:yield q,b
        if r-sum(q)>m:yield (-r,)+q,b
def span(j,a,b,n):
    return (j*a,j*b) if j>0 else (n+j*b,n+j*a)
def rule(d):
    k=sum(map(int,next(iter(d)).split(',')))
    h=k//2
    assert k==2*h+1
    c=Counter()
    for key,t in d.items():
        p=tuple(map(int,key.split(',')))
        assert sum(p)==k and min(p)>0 and type(t)==int
        # Count choices by multiplicity of each block size.
        choices={():1}
        for x,b in Counter(p).items():
            choices={q+(x,)*i:v*comb(b,i) for q,v in choices.items()
                     for i in range(min(b,(h-sum(q))//x)+1)}
        for q,v in choices.items():
            if q:c[tuple(sorted(q))]+=t*v
    err=sum(abs(v)*2**len(q) for q,v in c.items() if len(q)>1)
    B=2*(sum(c[(r,)] for r in range(1,h+1))-sum(max(0,x) for x in d.values())-err)
    assert B>0
    return k,[F(c[(r,)],comb(k,r)*B) for r in range(1,h+1)]
def check(path):
    vals=json.loads(Path(path).read_text())
    n=vals['n']
    assert type(n)==int and n%4==0
    M=n//2
    density=[F(0)]*(M+1)
    reward=F(0); tol=F(0)
    counts=Counter()
    den=10**20
    def add(a,b,c):
        assert 0<=a<b<=M
        v=c*n/F(b-a)
        density[a]+=v; density[b]-=v
    rules={int(i):rule(d) for i,d in vals['cuts'].items()}
    for num,label,*p in vals['old']:
        assert type(num)==int and num>0
        mass=F(num,den)
        reward+=mass
        if label==-2:
            i,=p
            add(i,i+1,mass/2);add(M-1-i,M-i,mass/2)
        elif label==-3:
            assert len(p)==3 and sum(p)==n
            for a in p:add(a-1,a+1,mass/4)
        else:
            k,w=rules[label]
            assert len(p)==k and sum(p)==n
            tab=[Counter() for _ in range(len(w)+1)]
            tab[0][0]=1
            for x in p[:-1]:
                for r in range(len(w),0,-1):
                    for a,v in tab[r-1].items():tab[r][a+x]+=v
            for r,c in enumerate(w,1):
                for blue in (0,1):
                    width=k-r if blue else r
                    for a,count in tab[r-blue].items():
                        a+=blue*p[-1]
                        add(a-width,a+width,mass*count*c)
    for m,a,b,ys in vals['blue']:
        assert 2<=m and a<b and a*(2*m+2)>=n and b*(2*m)<=n
        agg=Counter()
        for y,p in ys:
            assert type(y)==int and all(type(j)==int for j in p)
            counts[m]+=1
            reward-=F(max(y,0),den)
            for q,c in terms(m,tuple(p)):agg[q]+=y*c
        for q,v in agg.items():
            if len(q)==1:
                reward+=F(v,den)
                add(*span(q[0],a,b,n),F(v,2*den))
            else:tol+=F(2**len(q)*abs(v),den)
    reward-=tol
    d=excess=F(0)
    for i in range(M):
        d+=density[i]
        w=F(2*n,2*n-2*i-1)
        start=d-w+w*w/(2*n)
        length=min(F(1,n),max(0,start/(w*w)))
        excess+=length*(start-w*w*length/2)
    assert d+density[-1]==0
    logupper=sum(F(2,(2*j+1)*3**(2*j+1)) for j in range(20))+F(9,4*41*3**41)
    assert reward>2*excess
    out=(reward-2*excess)/logupper
    print('old',len(vals['old']),'blue',counts,'price',float(reward),'tol',float(tol),'excess',float(excess))
    print('Phi >=',out.numerator*10**9//out.denominator,'/ 10^9')
if __name__=='__main__':check(sys.argv[1])
