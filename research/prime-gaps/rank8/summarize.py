"""Recompute aggregate modeled rates from the two timing passes."""
import csv
import sys
from pathlib import Path
from pilot import gates
here=Path(__file__).resolve().parent
write=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
write('set gate windows entered pass32 pass65 selected replaced tests skipped stopped cpu1 cpu2 mean_cpu mass rate vs_base best_merit gap row best_m'.split())
for name in ['train','pilot']:
    with (here/(name+'.tsv')).open() as f:
        rows=list(csv.DictReader(f,delimiter='\t'))
    expected={16:569} if name=='train' else dict(enumerate([566,567,568,566,566,569],1))
    assert len(rows)==6*len(expected)
    for j,gate in enumerate(['base','slide','cascade']):
        one,two=([r for r in rows if r['gate']==gate and r['pass']==rep] for rep in ('1','2'))
        assert set(int(r['row']) for r in one)==set(expected)
        for a,b in zip(one,two,strict=True):
            assert [k for k in a if a[k]!=b[k] and k not in ('order','pass','cpu_s')]==[]
            assert int(a['order'])+int(b['order'])==4
            assert [a[k] for k in ('gate','coarse','max32','max65','final')]==list(map(str,gates(expected[int(a['row'])])[j]))
        secs=[sum(float(r['cpu_s']) for r in v) for v in (one,two)]
        mass=sum(float(r['probability']) for r in one)
        rate=2*mass/sum(secs)
        if j==0:baseline=rate
        best=max(one,key=lambda r:float(r['best_merit']))
        total=[sum(int(r[k]) for r in one) for k in 'windows entered pass32 pass65 selected replaced tests skipped stopped'.split()]
        write([name,gate,*total,*(f'{t:.7f}' for t in [*secs,sum(secs)/2]),f'{mass:.11g}',f'{rate:.11g}',f'{rate/baseline:.7f}',
               *[best[k] for k in ('best_merit','gap','row','best_m')]])
