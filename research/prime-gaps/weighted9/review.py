"""Validate the weighted gates independently. Optionally prove the pilot maximum."""
import argparse,os,sys,subprocess
from decimal import Decimal as D
from math import log,prod
from pathlib import Path
import study
from study import HERE,output,run,readcover,table
parser=argparse.ArgumentParser()
parser.add_argument('--root',type=Path,default=HERE.parent)
parser.add_argument('--bin',type=Path,default=HERE/'build')
parser.add_argument('--generate',action='store_true',help='Generate pilot maximum certificates')
parser.add_argument('task',choices=['blocks','retention','proof'])
a=parser.parse_args()
root=a.root.resolve()
sys.path[:0]=[str(root/'rank8'),str(root/'cascade')]
from check import direct,wheel,primes,A
from groups import limits
from pilot import gates
study.limits=limits
study.wheel=wheel
N=13800
R=[abs(2*x+1-N) for x in range(N)]
bounds=[367,16384,32768,65536,196607]
stops={max(p for p in primes if p<=bound) for bound in bounds}

def count(start):
    # Work in ordinary integer offsets, including all even positions.
    ok=bytearray([1])*N
    counts=[]
    sums=[]
    for p in primes:
        j=(-start)%p
        ok[j::p]=bytes(len(range(j,N,p)))
        if p in stops:
            counts.append(sum(ok))
            sums.append(sum(r for r,v in zip(R,ok) if v))
    return counts,sums

def evaluate(counts,sums,cuts):
    c,*ns=counts
    total,*rs=sums
    weighted=[5*N*c*(2*n-2*cut-1)<=4*(r*c-n*total) for n,r,cut in zip(ns[1:],rs[1:],cuts[1:],strict=True)]
    return ns[0]<=cuts[0] and all(weighted)

def origin(row):
    length,*res=readcover(root,row)
    return -sum(r*(A//q)*pow(A//q,-1,q) for r,q in zip(res,wheel,strict=True))%A

def blocks():
    output(*'row first probes max_relative_error selected tests skipped stopped best_m'.split())
    for row in [5,11,18]:
        first=16777217
        cuts=study.policies(row)['weighted'][1]
        raw,_=run(root,a.bin/'weighted',row,first,1,cuts,True)
        entries=raw.splitlines()
        probes=entries[::max(1,len(entries)//12)]
        keep=[]
        norm=study.norm(root,row)
        err=[]
        for line in entries:
            m,c,x,y,z,s,u,v,w=line.split()
            counts=[norm[0],*map(int,[c,x,y,z])]
            sums=[norm[1],0,*map(int,[u,v,w])]
            if evaluate(counts,sums,cuts):keep.append(int(m))
            if line in probes:
                B=origin(row)
                start=B+A*int(m)
                numbers,ds=count(start)
                assert numbers==counts and ds[0]==sums[0] and ds[2:]==sums[2:]
                _,exact=direct(start,log(B+A*(first+8192)))
                err.append(abs(float(s)-exact)/exact)
        assert max(err)<1e-10
        fast,a1=run(root,a.bin/'weighted',row,first,1,cuts)
        slow,a2=run(root,a.bin/'reference',row,first,1,cuts)
        assert fast==slow and a1[:8]+a1[9:]==a2[:8]+a2[9:] and len(keep)==int(a1[2])
        best=max(((float(t[0]),int(t[5])) for t in map(str.split,fast.splitlines())),default=(0,0))
        assert not best[1] or best[1] in keep
        output(row,first,len(probes),f'{max(err):.2g}',a1[2],a1[4],a1[12],a1[10],best[1])

def retention():
    output(*'source run m gap merit max16 max32 max65 max196 n16 n32 n65 n196 sum32 sum65 sum196 original weighted'.split())
    for source in ('cascade','frontier','expansion'):
        trials={t['run']:t for t in table(root/source,'counts') if t['primorial_bound']=='367' and t['window_length']=='13800'}
        for r in table(root/source,'results'):
            tag=r['run']
            if tag not in trials:continue
            if source=='cascade':
                row=int(tag[1:])
                cuts=limits(row)
            else:
                cuts=tuple(gates(int(trials[tag]['cutoff']))[2][1:])
            new=(cuts[0],cuts[1],cuts[2]+1,cuts[3])
            start=int(r['first_prime'])-int(r['left_offset'])
            numbers,sums=count(start)
            assert numbers[1]==int(r['survivors'])
            old=all(n<=c for n,c in zip(numbers[1:],cuts,strict=True))
            if source=='cascade':assert old
            weighted=evaluate(numbers,sums,new)
            output(source,tag,r['multiplier'],r['gap'],r['merit'],*cuts,*numbers[1:],*sums[2:],int(old),int(weighted))

def proof():
    v=root/'verify'
    r=max(table(HERE,'pilot'),key=lambda t:D(t['merit']))
    i,m,g=map(int,[r['row'],r['multiplier'],r['gap']])
    cuts=study.policies(i)[r['policy']][1]
    assert 5<=i<=18 and 16777217<=m<=17039360
    tsv=HERE/'winner.tsv'
    cert=HERE/'winner.json'
    if a.generate:
        data,_=run(root,a.bin/r['policy'],i,int(r['first']),int(r['windows'])//16384,cuts)
        line=next(x for x in map(str.split,data.splitlines()) if int(x[5])==m and int(x[1])==g)
        subprocess.run([os.environ.get('GAPCHECK',v/'gapcheck'),line[2],str(g),tsv],check=True,stdout=subprocess.DEVNULL)
        subprocess.run([sys.executable,v/'certify.py',line[2],str(g),cert],check=True,stdout=subprocess.DEVNULL)
    with tsv.open() as f:kind,lo,length=f.readline().split()
    assert kind=='gap-v1' and int(length)==g
    start=m*A+origin(i)
    x=int(lo)-start
    assert x<6900<=x+g
    merit=D(g)/D(lo).ln()
    assert abs(merit-D(r['merit']))<D('1e-9')
    numbers,sums=count(start)
    assert all(n<=c for n,c in zip(numbers[1:],cuts,strict=True)) if r['policy']=='original' else evaluate(numbers,sums,cuts)
    subprocess.run([sys.executable,v/'replay.py',tsv,cert],check=True,stdout=subprocess.DEVNULL)
    output(*'row m gap merit left right n16 n32 n65 n196'.split())
    output(i,m,g,f'{merit:.12f}',x,x+g,*numbers[1:])

if __name__=='__main__':
    {'proof':proof,'retention':retention,'blocks':blocks}[a.task]()
