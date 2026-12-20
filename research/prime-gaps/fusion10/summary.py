"""Verify deterministic search outputs and aggregate the CPU time of matched scan pairs."""
from collections import defaultdict
from hashlib import sha256
from math import fsum
from statistics import quantiles
from random import Random
from pathlib import Path
import csv
import json
import sys
import argparse
from paired import HERE,WHEELS,rows,table,WINDOWS

p=argparse.ArgumentParser()
p.add_argument('--root',type=Path,default=HERE.parent)
p.add_argument('--input',type=Path,default=HERE)
a=p.parse_args()
data=table(a.input/'paired.tsv')
plan=rows(a.root)
records=[json.loads(l) for l in (a.input/'output.jsonl').read_text().splitlines()]
assert len(data)==152 and len(plan)==len(records)==76
def normalized(lines):
    return ''.join(v+'\n' for v in lines)
out=[]
for first,second,r,result in zip(data[:76],data[76:],plan,records,strict=True):
    q=int(r['wheel'])
    assert all(first[k]==second[k] for k in first if k not in ['pass','original_first','original_s','fused_s'])
    assert all(first[k]==r[k] for k in ['group','row','wheel','first'])
    assert int(first['windows'])==WINDOWS
    assert r['group']==result['group'] and int(r['row'])==result['row']
    for j,row in enumerate((first,second),1):
        assert int(row['pass'])==j and int(row['original_first'])==int((j+int(row['row'])+WHEELS.index(q))%2==0)
    raw,log=normalized(result['pairs']),normalized(result['counters'])
    assert first['sha256']==sha256((raw+'\0'+log).encode()).hexdigest()
    fields=result['counters'][-1].split()
    assert [first[k] for k in ['windows','selected','tests','early','skipped','entered','pass32','pass65']]==[fields[i] for i in (0,2,4,9,11,13,15,17)]
    best=(0.,0,0)
    for line in result['pairs']:
        merit,gap,lo,hi,row,m,x,y=line.split()
        assert int(gap)==int(hi)-int(lo)==int(y)-int(x)>0
        assert int(x)<7600<=int(y) and row==r['row']
        assert int(r['first'])<=int(m)<int(r['first'])+WINDOWS
        best=max(best,(float(merit),int(gap),int(m)))
    assert best==(float(first['best']),int(first['gap']),int(first['m']))
    short=(a.root/f'accelerated10/cover/custom.15200.{q}').read_text().splitlines()
    count=int(short[result['row']-1].split()[0])
    selected=int(first['selected'])
    out.append(dict(first,outputs=len(result['pairs']),old_bytes=selected*(7600+(count+7)//8),
                    new_bytes=selected*4*((count+15)//16),
                    old1=float(first['original_s']),old2=float(second['original_s']),
                    new1=float(first['fused_s']),new2=float(second['fused_s'])))
def total(subset,k):return fsum(r[k] for r in subset)
def mean(subset,k):return (total(subset,k+'1')+total(subset,k+'2'))/2
def rate(subset):return mean(subset,'old')/mean(subset,'new')
def interval(subset):
    strata=defaultdict(list)
    for r in subset:strata[r['wheel']].append((r['old1']+r['old2'],r['new1']+r['new2']))
    rng=Random(621409)
    pool=[]
    for i in range(5000):
        a=b=0
        for grp in strata.values():
            for x,y in rng.choices(grp,k=len(grp)):
                a+=x
                b+=y
        pool.append(a/b)
    qs=quantiles(pool,n=40,method='inclusive')
    return qs[0],qs[-1]
write=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
keys='windows entered pass32 pass65 selected early tests skipped outputs old_bytes new_bytes'.split()
write(['wheel','rows',*keys,*'cpu_old cpu_new gain_pct pass1_pct pass2_pct low_pct high_pct faster best gap row m'.split()])
for q in [*WHEELS,'all']:
    subset=[r for r in out if q=='all' or int(r['wheel'])==q]
    best=max(subset,key=lambda r:float(r['best']))
    assert sum(int(r['original_first']) for r in subset)*2==len(subset)
    ratios=[rate(subset),*(total(subset,'old'+str(k))/total(subset,'new'+str(k)) for k in (1,2)),*interval(subset)]
    write([q,len(subset),*(sum(int(r[k]) for r in subset) for k in keys),
           *(f'{mean(subset,k):.7f}' for k in ('old','new')),
           *(f'{(r-1)*100:.5f}' for r in ratios),sum(rate([r])>1 for r in subset),
           *(best[k] for k in ('best','gap','row','m'))])
