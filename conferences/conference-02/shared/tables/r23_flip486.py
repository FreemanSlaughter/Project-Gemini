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
    if not v:raise ValueError('flip486 certificate failed')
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
    check(50<=len(t)<=98 and sorted(set(t))==t and t[-1]-t[0]<=486)
    for p in range(2,len(t)+1):
        if prime(p):check(len({x%p for x in t})<p)
def margin(M):
    # Eliminate an integer rank-one column at a time on a scaled matrix.
    # Absolute entries of residuals and columns are checked before every update.
    check(np.max(abs(M))<=1000000000000 and np.array_equal(M,M.T))
    scale=10**17//int(max(M.diagonal()))
    tau=10**11
    r=scale*M-np.eye(89,dtype=np.int64)*tau
    for j in range(89):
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
def evaluate(data,which):
    t=data["pools"][0]
    check(data["bad"]==[] and 1 not in map(int,data["extra"]) and 4 not in map(int,data["extra"]))
    check(len(t)==89 and t[0]==0 and t[-1]==486)
    for y in data["pools"]:verify(y)
    masks=sorted([1,4]+[int(x) for x in data["extra"]]+[x for x,c in data["bad"]])
    for k,row in data["extra"].items():
        b=int(k)
        check(len(row)==50)
        verify(row)
        check(all(gcd(x,conductor(b))==1 and unit(b,x)==1 for x in row))
    for b,c in data["bad"]:check(conductor(b)==c)
    @lru_cache(None)
    def gram(p):
        a=-np.ones(p,dtype=np.int64);a[0]=0;a[np.arange(1,p)**2%p]=1
        y=a[(np.arange(p)[:,None]+t)%p]
        u=y[(y!=0).all(axis=1)]
        check(len(u)>0)
        return u.T@u,len(u)
    ps=[p for p in range(101,277) if prime(p)]
    low=10**18
    for p in ps:
        G,b=gram(p)
        low=min(low,margin(525*b*np.eye(89,dtype=np.int64)-89*G))
    check(low>0)
    tested=[]
    bad=[tuple(x) for x in data['subsets']]
    gone=set()
    for k in (2,3,4):
        passed=0
        for factors in combinations(ps,k):
            if k>2 and any(y in gone for y in combinations(factors,2)):continue
            if k>3 and any(y in gone for y in combinations(factors,3)):continue
            if factors in bad:
                check(k<=3)
                continue
            m=prod(gram(p)[0] for p in factors)
            size=prod(gram(p)[1] for p in factors)
            z=margin(89*m-81*size*np.eye(89,dtype=np.int64))
            check(z>0)
            low=min(z,low)
            passed+=1
            gone.add(factors)
        tested.append(passed)
    check(len(set(bad))==len(bad) and all(len(x) in (2,3) and sorted(set(x))==list(x) and set(x)<=set(ps) for x in bad))
    count=7*2**23
    singles=sum(prime(p) for p in range(101,608))
    if which:
        with TemporaryDirectory() as d:
            def execute(name,inp,*args):
                exe=Path(d)/name
                src=root/('r23_'+name+'.cpp')
                check('P[]={'+','.join(map(str,P))+'}' in src.read_text())
                run(['g++','-O3','-std=c++17','-march=native',src,'-o',exe],check=True)
                return run([exe,*args],input=inp,text=True,capture_output=True,check=True).stdout.splitlines()
            line=' '.join(map(str,t))+'\n'
            if 'small' in which:
                inp=''.join(' '.join(map(str,[len(y)]+y))+'\n' for y in data["pools"])
                check(execute('flip494',inp)==[f'miss 1 {b}' for b in masks]+[f'small {count}'])
                check(execute('max486',line)==['53 13433044'])
            if 'single' in which:check(execute('flip486',line,'101','607')==[f'large {singles*count}'])
            if 'many' in which:
                check(sys.byteorder=='little')
                inp=line+''.join(' '.join(map(str,x))+' 0\n' for x in bad)
                check(execute('many486',inp)==[f'passed {len(bad)}'])
    return dict(small=count,misses=len(masks),supplements=len(data["extra"]),max_abs=53,
        single=singles,single_masks=count*singles,pairs=tested[0],triples=tested[1],quads=tested[2],
        red=8*562-1691-53**2,green=8*608-1691-53**2,minimum=low,
        badpairs=sum(len(x)==2 for x in bad),badtriples=sum(len(x)==3 for x in bad),many_masks=len(bad)*2**26)
if __name__=='__main__':
    doc=json.loads(Path(__file__).with_suffix('.json').read_text())
    v=evaluate(doc,sys.argv[1:] if len(sys.argv)>1 else ['small','single','many'])
    print(v)
    check(doc['rationals']=={k:dict(num=x,den=1) for k,x in v.items()})
