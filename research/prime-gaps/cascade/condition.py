"""Estimate early-stop survival after conditioning on staged selection."""
from pathlib import Path
import sys
import subprocess
import math
import csv
import tempfile
from experiment import run,root,here,BASE,limits,start,blocks,k,n
sys.path[:0]=[str(root/'rank8'),str(root/'pursuit')]
from check import primes
from review import cover
alpha=math.prod(p/(p-1) for p in primes)

with (here/'counts.tsv').open() as f:
    counts={r['run']:r for r in csv.DictReader(f,delimiter='\t')}
with (here/'estimates.tsv').open() as f:
    estimated={r['run']:r for r in csv.DictReader(f,delimiter='\t')}
print('run','sample_selected','mean_remaining','selected','observed','expected',sep='\t')
with tempfile.TemporaryDirectory() as tmp:
    exe=Path(tmp)/'screen'
    subprocess.run([sys.executable,root/'rank8/compile.py','--prefix-counts','-o',exe],check=True)
    for i in BASE:
        tag='k'+str(i)
        step,b=cover(367,n,i,here)
        selected=int(counts[tag]['selected'])
        observed=selected-int(counts[tag]['early_exits'])
        remaining=[]
        probs=[]
        for j in range(4):
            offset=(2*j+1)*blocks//8-4
            raw,_=run(exe,i,start+offset*16384,8,True)
            for line in raw.splitlines():
                m,a,x,y,z,_,t=line.split()
                if all(w<=c for w,c in zip(map(int,[a,x,y,z]),limits(i),strict=True)):
                    r=int(t)
                    assert 0<=r<=2*k
                    remaining.append(r)
                    probs.append((1-alpha/math.log(step*int(m)+b))**r)
        size=len(remaining)
        assert size==int(estimated[tag]['cascade_selected'])
        print(tag,size,f'{sum(remaining)/size:.6f}',selected,observed,
              f'{selected*math.fsum(probs)/size:.5f}',sep='\t',flush=True)
