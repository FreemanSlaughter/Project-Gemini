"""Replay with Python 3, NumPy and GNU C++17. Integer arithmetic only.
The option 'matrix' skips the two C++ mask enumerations.
"""
from math import gcd,isqrt,prod
from pathlib import Path
from itertools import combinations
from tempfile import TemporaryDirectory
from subprocess import run
from functools import lru_cache
import sys,json
import numpy as np
root=Path(__file__).resolve().parent
def check(v):
    if not v:raise ValueError('flip494 certificate failed')
def prime(p):return p>=2 and all(p%j for j in range(2,isqrt(p)+1))
P=[4,8]+[p for p in range(3,98) if prime(p)]
def conductor(mask):
    return (8 if mask&2 else 4 if mask&1 else 1)*prod(p for i,p in enumerate(P) if i>=2 and mask>>i&1)
def unit(mask,x):
    v=1
    if mask&1:v*=1 if x%4==1 else -1
    if mask&2:v*=1 if x%8 in (1,7) else -1
    for i,p in enumerate(P):
        if i>=2 and mask>>i&1:v*=1 if pow(x,(p-1)//2,p)==1 else -1
    return v
def verify(t):
    check(50<=len(t)<=98 and sorted(set(t))==t and t[-1]-t[0]<=494)
    for p in range(2,len(t)+1):
        if prime(p):check(len({x%p for x in t})<p)
def margin(M):
    # Eliminate an integer rank-one column at a time on a scaled matrix.
    # Absolute entries of residuals and columns are checked before every update.
    check(np.max(abs(M))<=100000000 and np.array_equal(M,M.T))
    scale=10**17//int(max(M.diagonal()))
    tau=10**11
    r=scale*M-np.eye(90,dtype=np.int64)*tau
    for j in range(90):
        b=r[j:,j:]
        check(np.max(abs(b))<2*10**18 and b[0,0]>0)
        d=isqrt(int(b[0,0]))
        x=(b[:,0]+d//2)//d
        x[0]=d
        check(np.max(abs(x))<=10**9)
        b-=x[:,None]*x[None,:]
    check(np.max(abs(r))<=10**10)
    z=tau+2*r.diagonal()-abs(r).sum(axis=1)
    return int(min(z))
def test(pools,weights,extra,cpp=True):
    for t in pools:verify(t)
    t=pools[0]
    check(len(t)==90 and t[0]==0 and t[-1]==494)
    @lru_cache(None)
    def local(p):
        a=-np.ones(p,dtype=np.int64);a[0]=0;a[np.arange(1,p)**2%p]=1
        y=a[(np.arange(p)[:,None]+t)%p]
        z=(y==0).sum(axis=1)
        u=y[z==0]
        return y,z,u.T@u,len(u)
    ps=[p for p in range(101,371) if prime(p)]
    elementary=ordinary=special=0
    low=10**18
    for p,q in combinations(ps,2):
        if 26*p*q>2250*(p+q)+8100:
            elementary+=1
            continue
        a,z,g,b=local(p)
        c,y,f,d=local(q)
        key=f'{p}_{q}'
        if key not in weights:
            M=90*(g*f)-64*b*d*np.eye(90,dtype=np.int64)
            ordinary+=1
        else:
            # z counts zeros in the product, including common zeros only once.
            v=(a[:,None,:]*c[None,:,:]).reshape((-1,90))
            z=(v==0).sum(axis=1)
            v=v[z<=1];z=z[z<=1]
            w=np.array(weights[key],dtype=np.int64)
            check(w.tolist()==weights[key] and w.shape==z.shape and w.min()>=0 and w.max()<=10**6 and 0<w.sum()<=10**6)
            M=90*((v.T*w)@v)-(w@(8+z)**2)*np.eye(90,dtype=np.int64)
            special+=1
            if (p,q)==(101,103):
                # Failing direction for the old restriction to unit rows.
                red=90*(g*f)-64*b*d*np.eye(90,dtype=np.int64)
                x=np.zeros(90,dtype=np.int64)
                x[[5,8,10,12,28,52,60,63]]=-1
                x[[33,68]]=2
                x[[34,61,69,80]]=1
                redscore=int(x@red@x)
                check(redscore==-103120)
        m=margin(M)
        check(m>0)
        low=min(m,low)
    check(special==len(weights))
    count=7*2**23
    for k,row in extra.items():
        b=int(k)
        check(len(row)==50)
        verify(row)
        check(all(gcd(x,conductor(b))==1 and unit(b,x)==1 for x in row))
    if cpp:
        with TemporaryDirectory() as d:
            exe=Path(d)/'flip'
            src=root/'r23_flip494.cpp'
            check('P[]={'+','.join(map(str,P))+'}' in src.read_text())
            run(['g++','-std=c++17','-O3','-march=native',src,'-o',exe],check=True)
            data=''.join(' '.join(map(str,[len(y)]+y))+'\n' for y in pools)
            def output(*args):
                return run([exe,*args],text=True,capture_output=True,input=data,check=True).stdout.splitlines()
            check(output()==[f'miss 1 {b}' for b in sorted([4]+list(map(int,extra)))]+[f'small {count}'])
            check(output('large')==[f'large {count*len(ps)}'])
    return dict(small=count,large=count*len(ps),miss=len(extra)+1,primes=len(ps),elementary=elementary,
        ordinary=ordinary,special=special,low=low,redscore=redscore,green=26*371-9630,red=26*370-9630)
if __name__=='__main__':
    doc=json.loads(Path(__file__).with_suffix('.json').read_text())
    v=test(doc['pools'],doc['weights'],doc['extra'],'matrix' not in sys.argv)
    print(v)
    check(doc['rationals']=={k:dict(num=x,den=1) for k,x in v.items()})
