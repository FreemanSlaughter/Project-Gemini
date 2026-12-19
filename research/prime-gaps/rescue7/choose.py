"""Validate separation from the known classes and published starts."""
import sys
import math
import csv
from pathlib import Path
import subprocess

root,exe=map(lambda s:Path(s).resolve(),sys.argv[1:3])
sys.path.insert(0,str(root/'aim'))
from audit_runs import expand, PRIMES, cover

def catalogue(lo,hi):
    with (root/'records/allgaps.sql').open() as f:
        for r in csv.reader((l[24:].strip()[:-2] for l in f if l.startswith('INSERT INTO gaps VALUES(')),quotechar="'"):
            if lo<=int(r[8])<=hi:
                yield expand(r[9])

def project(r,primes,a):
    return sum(-i*(a//q)*pow(a//q,-1,q) for i,q in zip(r,primes))%a

def select(p,n,ranges):
    primes=[q for q in PRIMES if q<=p]
    a=math.prod(primes)
    def sep(x,y):
        return min((x-y)%a,(y-x)%a,(x+y)%a,(-x-y)%a)
    old=[]
    for file in ('mid5/prior.txt','mid5/cover/custom.4400.137'):
        for l in (root/file).read_text().splitlines():
            r=list(map(int,l.split()[1:]))
            if len(r)>=len(primes):old.append(project(r,primes,a))
    listed=list(catalogue(*ranges))
    print('Prior rows',p,len(old),'catalogue starts',len(listed))
    pool=[]
    for line in subprocess.check_output([exe,str(p),str(n)],text=True).splitlines():
        row=line.split()
        r=list(map(int,row[8:]))
        b=project(r,primes,a)
        pool.append((-float(row[0]),row,b))
    chosen=[]
    path=Path(f'cover/custom.{n}.{p}')
    with path.open('w') as f:
        for _,row,b in sorted(pool):
            if min(sep(b,x) for x in old+listed+chosen)<10**6:continue
            chosen.append(b)
            print(*row[7:],file=f)
            print('Selection',p,len(chosen),*row[:8])
            if len(chosen)>=8:break
    assert len(chosen)==8
    for i,b in enumerate(chosen,1):
        assert cover(p,n,i,Path('.'))==(a,b)
    assert 513000001*a+n<=2**(154 if p==97 else 205)
    print('Minimum separation',min(sep(b,x) for i,b in enumerate(chosen) for x in old+listed+chosen[:i]))
    with path.open() as rows:
        scores=subprocess.check_output([exe,str(p),str(n),'report'],stdin=rows,text=True)
    with Path(f'weak.{p}.tsv').open('w') as out:
        print('row','gap','eligible_strata','placements','mass','share',sep='\t',file=out)
        for i,line in enumerate(scores.splitlines()):
            print(1+i//12,*line.split(),sep='\t',file=out)

select(137,3880,(53,62))
select(97,2820,(36,46))
