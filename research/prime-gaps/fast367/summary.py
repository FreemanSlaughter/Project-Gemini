"""Summarize paired time, paired-row resampling and deterministic snapshot payloads."""
from common import HERE,table,START,BATCH,BLOCKS
from math import fsum
from statistics import quantiles
from random import Random
from pathlib import Path
import argparse
import csv
import sys

p=argparse.ArgumentParser()
p.add_argument('--root',type=Path,default=HERE.parent)
p.add_argument('--input',type=Path,default=HERE)
a=p.parse_args()
timings=table(a.input/'paired.tsv')
checks=table(a.input/'checks.tsv')
patterns=(a.root/'sprint9/cover/custom.13800.367').read_text().splitlines()
assert len(timings)==48 and len(checks)==25 and len(patterns)==12
traces={int(r['row']):r for r in checks if r['sample']=='timing'}
assert len(traces)==12
assert sum(int(r['direct_events'])>0 for r in checks)==13
entries=[]
write=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
write('row windows selected tests skipped peak_jobs bytes_old bytes_paired cpu_old cpu_paired rate_ratio'.split())
for i,pattern in enumerate(patterns,1):
    t=[r for r in timings if int(r['row'])==i]
    assert len(t)==4
    for r in t:
        assert all(r[k]==t[0][k] for k in r if k not in ('method','pass','order','seconds'))
        assert r['method']==('compact' if (int(r['order'])+int(r['pass'])+i)%2 else 'paired')
    row=traces[i]
    assert row['first']==str(START) and int(row['windows'])==BLOCKS*BATCH
    assert row['windows']==t[0]['windows'] and row['tests']==t[0]['screens']
    assert row['skipped']==t[0]['skipped'] and row['selected']==t[0]['selected']
    offsets=int(pattern.split()[0])
    old=6900+(offsets+7)//8
    new=4*((offsets+15)//16)
    times=tuple(float(next(r['seconds'] for r in t if r['method']==method and r['pass']==rep))
                for method in ['compact','paired'] for rep in ['1','2'])
    v=tuple(int(row[k]) for k in ('windows','selected','tests','skipped','peak_jobs'))
    originals=fsum(times[:2])/2
    revised=fsum(times[2:])/2
    write([i,*v,old,new,f'{originals:.7f}',f'{revised:.7f}',f'{originals/revised:.7f}'])
    entries.append((*v,old,new,*times))
def ratio(use,rep=None):
    x=([0,1] if rep is None else [rep])
    return fsum(entries[k][7+s] for k in use for s in x)/fsum(entries[k][9+s] for k in use for s in x)
rows=list(range(len(entries)))
t0,t1=(fsum(fsum(r[c:c+2]) for r in entries)/2 for c in [7,9])
def printval(k,v):write([k,v])
printval('windows',sum(r[0] for r in entries))
printval('selected',sum(r[1] for r in entries))
printval('screens',sum(r[2] for r in entries))
printval('skips',sum(r[3] for r in entries))
printval('peak_bytes_old',max(r[4]*r[5] for r in entries))
printval('peak_bytes_paired',max(r[4]*r[6] for r in entries))
old,new=(sum(r[1]*r[k] for r in entries) for k in [5,6])
printval('total_bytes_old',old)
printval('total_bytes_paired',new)
printval('saved_percent',f'{100*(1-new/old):.5f}')
printval('CPU_old',f'{t0:.7f}')
printval('CPU_paired',f'{t1:.7f}')
printval('speedup',f'{ratio(rows):.7f}')
printval('pass1',f'{ratio(rows,0):.7f}')
printval('pass2',f'{ratio(rows,1):.7f}')
printval('rows_faster',sum(ratio([i])>1 for i in rows))
rng=Random(36756)
rates=[ratio(rng.choices(rows,k=len(rows))) for _ in range(10000)]
qs=quantiles(rates,n=40,method='inclusive')
printval('resample_low',f'{qs[0]:.7f}')
printval('resample_high',f'{qs[-1]:.7f}')
for key in ['windows','tests','skipped','direct_events']:
    printval('archive_'+key,sum(int(r[key]) for r in checks if r['sample']=='archive'))
best=max(timings,key=lambda r:float(r['best']))
for k in ['row','m','gap','best']:printval('timing_'+k,best[k])
