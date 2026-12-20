"""Summarize matched trials, including uncertainty from paired row-level resampling."""
import csv
from pathlib import Path
import sys
import numpy as np
home=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent
def read(name):
    with (home/(name+'.tsv')).open() as f:return list(csv.DictReader(f,delimiter='\t'))
def stats(rows):
    pairs={int(r['row']):r for r in rows if r['pass']=='1'}
    assert sorted(pairs)==list(range(1,9))
    secs=np.empty((8,2))
    for i in range(1,9):
        x=pairs[i]
        y,=[r for r in rows if int(r['row'])==i and r['pass']=='2']
        assert int(x['order'])+int(y['order'])==5
        assert all(x[key]==y[key] for key in x if key not in ('order','pass','cpu_s'))
        secs[i-1]=[float(x['cpu_s']),float(y['cpu_s'])]
    values=[pairs[i] for i in range(1,9)]
    counts=[sum(int(v[k]) for v in values) for k in ['windows','entered','pass32','pass65','chosen','fresh','tests','skipped','stopped']]
    strongest=max(values,key=lambda v:float(v['high']))
    expected=np.array([float(v['expected']) for v in values])
    return secs,counts,strongest,expected
measurements=read('measurements')
assert len(measurements)==64
for i in range(1,9):
    for rep in ('1','2'):
        current=[int(r['order']) for r in measurements if r['row']==str(i) and r['pass']==rep]
        assert sorted(current)==[1,2,3,4]
assert all(r['first']=='91750401' and r['windows']=='262144' for r in measurements)
retained=read('retained')
assert len(retained)==15
write=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
write('rule windows entered pass32 pass65 chosen fresh tests skipped stopped cpu1 cpu2 mean_cpu expected rate vs_base lower upper improved_rows best gap row multiplier old_above24 vs_counts lower_counts upper_counts'.split())
ct,_,_,ce=stats([r for r in measurements if r['rule']=='cascade'])
count_rate=ce.sum()/ct.mean(axis=1).sum()
draw=np.random.default_rng(379).integers(0,8,size=(4000,8))
ref_counts=ce[draw].sum(axis=1)/ct.mean(axis=1)[draw].sum(axis=1)
for name in ['base','cascade','position','margin']:
    secs,counts,best,expected=stats([r for r in measurements if r['rule']==name])
    byrow=secs.mean(axis=1)
    rate=expected.sum()/byrow.sum()
    sampled=expected[draw].sum(axis=1)/byrow[draw].sum(axis=1)
    if name=='base':
        ref=rate
        orig=sampled
        rowrates=expected/byrow
    interval=np.quantile(sampled/orig,[.025,.975])
    vs_counts=np.quantile(sampled/ref_counts,[.025,.975])
    old=sum(int(r[name]) for r in retained if float(r['merit'])>24)
    write([name,*counts,*(f'{v:.7f}' for v in [*secs.sum(axis=0),byrow.sum()]),
           f'{expected.sum():.11g}',f'{rate:.11g}',*(f'{v:.6f}' for v in [rate/ref,*interval]),sum(expected/byrow>rowrates),
           *(best[k] for k in ['high','gap','row','multiplier']),old,*(f'{x:.6f}' for x in [rate/count_rate,*vs_counts])])
