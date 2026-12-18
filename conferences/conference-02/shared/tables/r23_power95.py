"""Replay the two-varying-prime test with Python 3, NumPy and GNU C++17.
Matrix entries in Python are unbounded Python integers.
"""
from math import isqrt
from pathlib import Path
import json
from tempfile import TemporaryDirectory
from subprocess import run
import numpy as np
root=Path(__file__).resolve().parent
def check(v):
    if not v:raise ValueError("power95 verification failed")
def rat(n):return dict(num=int(n),den=1)
def prime(p):return p>=2 and all(p%d for d in range(2,isqrt(p)+1))
def evaluate(t,dat,lines):
    n=95
    check(len(t)==n and sorted(set(t))==t and t[0]==0 and t[-1]==518)
    for p in range(2,98):
        if prime(p):check(len({x%p for x in t})<p)
    count=sum(prime(p) for p in range(101,2898))
    pairs=count*(count-1)//2
    cs=int(lines[-2].split()[0])
    total,_,spectral,_,miss,_,_,low=lines[-1].split()
    spectral,miss,low=map(int,(spectral,miss,low))
    check(int(total)==pairs and low>0 and spectral>=miss)
    gs=np.fromfile(dat,dtype=np.int64).reshape((-1,n,n))
    check(len(gs)==len(lines)-2==miss)
    rows=[]
    for arr,line in zip(gs,lines):
        _,p,q,_,l,_,s,_,m=line.split()
        p,q,l,s,m=map(int,(p,q,l,s,m))
        g=arr.astype(object)
        check(np.array_equal(g,g.T) and max(abs(g).sum(axis=1))==m)
        costs=[]
        for a in range(5):
            d=2**a
            M=int(max(abs(g).sum(axis=1)))
            costs.append(rat(M))
            if l**(2*d)>n**(3*d)*M:break
            if a<4:g=g@g
        check(1<d<=16 and l**(2*d)>n**(3*d)*M)
        hi=M
        for k in range(a):hi=isqrt(hi)
        hi+=int(hi**d<M)
        margin=l*l-n**3*hi
        check((hi-1)**d<M<=hi**d and margin>0)
        rows.append(dict(p=p,q=q,L=rat(l),S=rat(s),d=d,costs=costs,ceil_root=rat(hi),margin=rat(margin)))
    red=11378208**2-n**3*225371838
    check(red<0 and rows[0]['costs'][0]==rat(225371838))
    scalars=dict(primes=count,pairs=pairs,cauchy=cs,absolute=pairs-spectral-cs,
        first_gram=spectral-miss,first_gram_min=low,powers=miss,red=red)
    return dict(rationals={k:rat(v) for k,v in scalars.items()},rows=rows)
def replay(data):
    with TemporaryDirectory() as d:
        exe=Path(d)/'mix'
        path=Path(d)/'gram.dat'
        run(['g++','-O3','-march=native','-std=c++17',root/'r23_mix95.cpp','-o',exe],check=True)
        t=data['pool']
        res=run([exe,path],input=' '.join(map(str,t))+'\n',text=True,capture_output=True,check=True)
        check(evaluate(t,path,res.stdout.splitlines())==data['test'])
        print('verified',res.stdout.splitlines()[-1], 'all remaining powers pass')
if __name__=='__main__':replay(json.loads(Path(__file__).with_suffix('.json').read_text()))
