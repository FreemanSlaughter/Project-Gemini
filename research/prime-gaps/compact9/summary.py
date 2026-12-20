"""Compare total rates across rows, timing orders, and leave-one-row-out samples."""
from pathlib import Path
import csv,math
with Path(__file__).with_name('paired.tsv').open() as file:
    rows=list(csv.DictReader(file,delimiter='\t'))
assert len(rows)==36
def pick(arm,trial,exclude=None):
    return sorted([r for r in rows if r['variant']==arm and int(r['trial'])==trial and int(r['row'])!=exclude],key=lambda r:int(r['row']))
def sums(arm,exclude=None):
    first,second=pick(arm,1,exclude),pick(arm,2,exclude)
    assert len(first)==6-(exclude is not None)
    for u,v in zip(first,second,strict=True):
        assert all(u[k]==v[k] for k in u if k not in ('seconds','trial','slot'))
        assert int(u['slot'])+int(v['slot'])==4
    return [math.fsum(float(r['expected']) for r in first),*(math.fsum(float(r['seconds']) for r in seq) for seq in (first,second))]
def rate(arm,exclude=None):
    x,y,z=sums(arm,exclude)
    return 2*x/(y+z)
print(*'engine windows selected screens expected cpu1 cpu2 rate ratio ratio1 ratio2 low high merit gap row m'.split(),sep='\t')
for label in ['old','compact','retuned']:
    pairs=pick(label,1)
    if label=='compact':
        for u,v in zip(pairs,pick('old',1),strict=True):
            assert all(u[k]==v[k] for k in u if k not in ('variant','seconds','slot'))
    m,y,z=sums(label)
    a,b,c=sums('old')
    ratios=[rate(label,i)/rate('old',i) for i in range(7,13)]
    best=max(pairs,key=lambda r:float(r['merit']))
    print(label,len(pairs)*16*16384,*(sum(int(r[k]) for r in pairs) for k in ('selected','tests')),
          *(f'{v:.10g}' for v in (m,y,z,rate(label),rate(label)/rate('old'),m*b/(a*y),m*c/(a*z),min(ratios),max(ratios))),
          *(best[k] for k in ('merit','gap','row','m')),sep='\t')
