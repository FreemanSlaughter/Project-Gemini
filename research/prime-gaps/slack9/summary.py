"""Check both timing directions and aggregate matched 379# results."""
import csv
from pathlib import Path
data=list(csv.DictReader((Path(__file__).parent/'paired.tsv').open(),delimiter='\t'))
assert len(data)==54
print('method','windows','pass65','selected','additional','tests','mass','cpu1','cpu2','rate','best','gap','m',sep='\t')
for mode in ['cascade','loose','rescue']:
    a,b=([r for r in data if int(r['blocks'])==16 and r['method']==mode and r['trial']==str(t)] for t in [1,2])
    assert len(a)==8
    for x,y in zip(a,b,strict=True):
        assert all(x[k]==y[k] for k in x if k not in ['seconds','slot','trial'])
        assert int(x['slot'])+int(y['slot'])==4
    best=max(a,key=lambda r:float(r['best_merit']))
    mass=sum(float(r['modeled_above42']) for r in a)
    cpu=[sum(float(r['seconds']) for r in z) for z in (a,b)]
    print(mode,8*16*16384,*(sum(int(r[c]) for r in a) for c in ('passed_third','selected','added','tests')),
          f'{mass:.12g}',*(f'{t:.7f}' for t in cpu),f'{2*mass/sum(cpu):.11g}',best['best_merit'],best['best_gap'],best['best_m'],sep='\t')
