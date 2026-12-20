"""Aggregate complete-window CPU counters and compare both processing orders."""
import csv,sys,math
from pathlib import Path
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('pairs.tsv')
with p.open() as f:rows=list(csv.DictReader(f,delimiter='\t'))
if len(rows)!=32:raise ValueError('incomplete paired benchmark')
for i in range(16):
    first,second=rows[2*i:2*i+2]
    assert first['row']==second['row']==str(i+1)
    assert {first['first'],second['first']}=={'lazy','baseline'}
    assert first['pass']=='1' and second['pass']=='2'
    assert int(first['high'])-int(first['low'])==500000000
    assert first['threshold']=='1854' and first['excess']=='0'
    for k in ('low','high','threshold','first_anchor','last_anchor','links','tests','excess','bytes','sha256'):
        if first[k]!=second[k]:raise ValueError(k+' differs between repeats')
def totals(group):
    return tuple(math.fsum(float(r[key+'_cpu']) for r in group) for key in ('baseline','lazy'))
def gain(group):
    a,b=totals(group)
    return 100*(a/b-1)
emit=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
emit('first comparisons baseline_cpu lazy_cpu gain_pct faster'.split())
for name in ('baseline','lazy','all'):
    part=[r for r in rows if name=='all' or r['first']==name]
    emit([name,len(part),*(f'{x:.6f}' for x in totals(part)),f'{gain(part):.5f}',
          sum(float(r['lazy_cpu'])<float(r['baseline_cpu']) for r in part)])
emit(['unique','integers','links','tests','bytes'])
emit([16,8000000000,*(sum(int(r[k]) for r in rows[::2]) for k in ('links','tests','bytes'))])
