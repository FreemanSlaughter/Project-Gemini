"""Confirm matched row counts and compare two timing orders."""
import csv,math,sys
from pathlib import Path
from paired import indices,blocks,here
with (Path(sys.argv[1]) if len(sys.argv)>1 else here/'paired.tsv').open() as f:
    rows=list(csv.DictReader(f,delimiter='\t'))
assert len(rows)==4*len(indices)
def trial(gate,t,omit=None):
    return [r for r in rows if r['gate']==gate and int(r['trial'])==t and int(r['row'])!=omit]
def sums(gate,omit=None):
    left=trial(gate,1,omit)
    right=trial(gate,2,omit)
    assert [int(r['row']) for r in left]==[i for i in indices if i!=omit]
    for x,y in zip(left,right,strict=True):
        assert all(x[k]==y[k] for k in x if k not in ('seconds','trial','order'))
        assert int(x['order'])+int(y['order'])==3
    return [math.fsum(float(r['expected']) for r in left),*(math.fsum(float(r['seconds']) for r in data) for data in (left,right))]
def rate(gate,omit=None):
    m,x,y=sums(gate,omit)
    return 2*m/(x+y)
for i in indices:
    for t in (1,2):
        a,b=([r for r in trial(gate,t) if int(r['row'])==i][0] for gate in ('cascade','border'))
        assert all(a[k]==b[k] for k in ('entered','pass32','pass65'))
        assert int(a['selected'])+int(b['added'])-int(b['dropped'])==int(b['selected'])
        assert int(a['order'])+int(b['order'])==3
print('gate windows pass65 scored selected added dropped screens skips early expected cpu1 cpu2 mean_cpu rate ratio ratio1 ratio2 min_omit max_omit best_merit gap row m'.replace(' ','\t'))
for gate in ('cascade','border'):
    data=trial(gate,1)
    m,x,y=sums(gate)
    p,q,s=sums('cascade')
    ratios=[rate(gate,i)/rate('cascade',i) for i in indices]
    best=max(data,key=lambda r:float(r['merit']))
    print(gate,len(indices)*blocks*16384,*(sum(int(r[k]) for r in data) for k in ('pass65','scored','selected','added','dropped','screens','skips','early')),
          *(f'{v:.11g}' for v in [m,x,y,(x+y)/2,rate(gate),rate(gate)/rate('cascade'),m*q/(p*x),m*s/(p*y),min(ratios),max(ratios)]),
          *(best[k] for k in ('merit','gap','row','m')),sep='\t')
