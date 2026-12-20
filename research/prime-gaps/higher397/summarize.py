"""Count holdout windows once per method. Compare orders before averaging costs."""
from pathlib import Path
from csv import DictReader
from math import fsum
with Path('paired.tsv').open() as src:table=list(DictReader(src,delimiter='\t'))
keys='windows entered pass32 pass65 selected added tests skipped stopped'.split()
print('choice',*keys,'cpu1','cpu2','avg_cpu','expected','rate','vs_base','ratio1','ratio2',
      'best_merit','gap','row','m',sep='\t')
assert len(table)==64
for choice in ('base','ratio','standardized','tuned'):
    rows=[[r for r in table if r['choice']==choice and int(r['pass'])==p] for p in [1,2]]
    first,second=rows
    assert [int(r['row']) for r in first]==list(range(1,9))
    for a,b in zip(first,second,strict=True):
        assert [k for k in a if a[k]!=b[k] and k not in ('order','pass','cpu')]==[]
        assert int(a['order'])+int(b['order'])==5
    cpu=[sum(float(r['cpu']) for r in part) for part in rows]
    mean=sum(cpu)/2
    count=[sum(int(r[k]) for r in first) for k in keys]
    mass=fsum(float(r['expected']) for r in first)
    rates=[mass/mean,*(mass/t for t in cpu)]
    if choice=='base':baseline=rates
    best=max(first,key=lambda r:float(r['best_merit']))
    print(choice,*count,*(f'{s:.7f}' for s in [*cpu,mean]),f'{mass:.10g}',f'{rates[0]:.10g}',
          *(f'{r/b:.7f}' for r,b in zip(rates,baseline)),
          *(best[k] for k in ('best_merit','best_gap','row','best_m')),sep='\t')
