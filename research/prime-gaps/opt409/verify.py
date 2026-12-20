"""Verify stage counts for all retained pilot hits, prove the method winners and replay their blocks."""
from decimal import Decimal as D,getcontext
from collections import Counter
from pathlib import Path
import argparse
import csv
import subprocess
import sys
from design import A,here,N,WIDTH,BATCH,table,cover,primes,sieve
from trial import base

getcontext().prec=64
marks=[max(q for q in sieve if q<=bound) for bound in (16384,32768,65536,196607)]

def direct(origin):
    alive=bytearray([1])*WIDTH
    counts=[]
    for q in sieve:
        first=-origin%q
        alive[first::q]=bytes(len(range(first,WIDTH,q)))
        if q in marks:
            counts.append(sum(alive))
            if q==marks[0]:
                initial=alive[:]
    return counts,initial

def choose(a):
    sys.path.insert(0,str(a.root/'pursuit'))
    from review import catalogue,expand,cutoff
    old=catalogue()
    for folder in ['pursuit','aim','early359','expansion','frontier','cascade','staged9','sprint9']:
        for hit in table(a.root/folder/'results.tsv'):
            g=int(hit['gap'])
            if int(hit['first_prime'])<expand(old[g]):old[g]=hit['first_prime']
    starts=[]
    for _,*r in cover(here/'cover/custom.15200.409'):
        b,step=0,1
        for q,t in zip(primes,r,strict=True):
            b+=(-b-t)*pow(step,-1,q)%q*step
            step*=q
        assert step==A
        starts.append(b)
    outcomes=table(here/'paired.tsv')
    seen={}
    bymethod={}
    combos=0
    for r in outcomes:
        name=r['method']
        i=int(r['row'])
        values=[tuple(r[k] for k in ['merit','gap','m','x','y'])]
        if r['extras']!='-':values.extend(tuple(v.split('/')) for v in r['extras'].split(','))
        for idx,(value,g,m,x,y) in enumerate(values):
            g,m,x,y=map(int,[g,m,x,y])
            if not g:
                assert int(r['early'])==int(r['selected'])
                continue
            combos+=1
            assert x<WIDTH//2<=y and y-x==g and 1<=m<=N
            origin=A*m+starts[i-1]
            p=origin+x
            merit=D(g)/D(p).ln()
            assert abs(merit-D(value))<D('1e-9')
            assert not idx or merit>=24
            listed=expand(old[g])
            target=cutoff(p)[0]
            assert p>=listed and g<target
            if p not in seen:
                counts,coarse=direct(origin)
                assert min(sum(coarse[max(0,x+1):WIDTH//2]),sum(coarse[WIDTH//2:min(y,WIDTH)]))>=56
                if a.gapcheck:
                    subprocess.run([a.gapcheck,str(p),str(g)],check=True,stdout=subprocess.DEVNULL)
                seen[p]=(counts,g,merit,D(g)/D(listed).ln(),i,m)
            counts,h,_,_,j,k=seen[p]
            assert (h,j,k)==(g,i,m) and all(n<=c for n,c in zip(counts,base(r),strict=True))
            if name not in bymethod or merit>bymethod[name][0]:
                bymethod[name]=(merit,p,g,i,m,x,y,target,r)
    assert len(bymethod)==4
    print('Method hits',combos,'unique',len(seen),'above 24',sum(r[2]>24 for r in seen.values()))
    print('Highest merit minus previous merit for length',f'{max(r[2]-r[3] for r in seen.values()):.12f}')
    print('policy row multiplier gap merit prior target survivors16 survivors32 survivors65 survivors196')
    wins=set()
    for label in ('compact','phase','transfer','fit'):
        merit,p,g,i,m,x,y,target,r=bymethod[label]
        counts,_,_,prior,_,_=seen[p]
        print(label,i,m,g,f'{merit:.12f}',f'{prior:.12f}',target,*counts)
        if a.ref:
            first=(m-1)//BATCH*BATCH+1
            args=[WIDTH,i,first,1,r['cut16'],56,'cascade',r['cut32'],r['cut65'],r['cut196']]
            raw=subprocess.check_output([a.ref.resolve(),*map(str,args)],cwd=here,text=True,stderr=subprocess.DEVNULL)
            assert any(list(map(int,t.split()[1:]))==[g,p,p+g,i,m,x,y] for t in raw.splitlines())
            if a.phase:
                exe=a.compact if label=='compact' else a.phase
                test=subprocess.check_output([exe.resolve(),*map(str,args)],cwd=here,text=True,stderr=subprocess.DEVNULL)
                assert raw==test
        wins.add(p)
    for p in sorted(wins):
        counts,g,merit,_,i,m=seen[p]
        path=here/f'r{i}-{m}'
        witness=path.with_suffix('.tsv')
        cert=path.with_suffix('.json')
        if a.generate:
            subprocess.run([a.gapcheck or a.root/'verify/gapcheck',str(p),str(g),witness],check=True,stdout=subprocess.DEVNULL)
            subprocess.run([sys.executable,a.root/'verify/certify.py',str(p),str(g),cert],check=True,stdout=subprocess.DEVNULL)
        with witness.open() as f:
            assert next(f).split()==['gap-v1',str(p),str(g)]
            counts=Counter(line.split()[1] for line in f)
        assert counts['M']+counts['D']==g-1
        subprocess.run([sys.executable,a.root/'verify/replay.py',witness,cert],check=True,stdout=subprocess.DEVNULL)
        print('Proved',path.name,g,counts['D'],'divisors',counts['M'],'strong witnesses')
        print('P',p)
        print('Q',p+g)
        print('Merit',f'{merit:.24f}')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--root',type=Path,default=here.parent)
    p.add_argument('--gapcheck',type=Path)
    p.add_argument('--ref',type=Path)
    p.add_argument('--compact',type=Path)
    p.add_argument('--phase',type=Path)
    p.add_argument('--generate',action='store_true')
    choose(p.parse_args())
