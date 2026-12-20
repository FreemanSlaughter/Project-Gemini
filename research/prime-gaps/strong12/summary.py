"""Check the balanced controls and summarize scanner throughput."""
import csv,sys
from collections import Counter
from pathlib import Path
from decimal import Decimal

here=Path(__file__).resolve().parent
with open(sys.argv[1] if len(sys.argv)>1 else here/'trial.tsv') as f:
    records=list(csv.DictReader(f,delimiter='\t'))
if len(records)!=36:raise ValueError('expected 36 runs')
labels=['original','subtract','parallel']
d={key:{} for key in labels}
for r in records:
    i=int(r['row'])
    if i in d[r['kernel']]:raise ValueError('duplicate')
    d[r['kernel']][i]=r
for k in labels:
    assert set(d[k])==set(range(1,13))
    assert Counter(r['order'] for r in d[k].values())==dict.fromkeys('123',4)
    for i,r in d[k].items():
        a=d['original'][i]
        assert all(a[t]==r[t] for t in 'start stop links tests excess sha256'.split())
        assert int(r['stop'])-int(r['start'])==400000000
        assert int(r['start'])==147*10**18+2*10**12+(i-1)*10**11
        assert int(r['excess'])==0 and int(r['links'])>0 and int(r['tests'])>0
def timing(k,i):return Decimal(d[k][i]['cpu_seconds'])
def total(k,skip):return sum(timing(k,i) for i in d[k] if i!=skip)
def change(k,skip=None):return 100*(total('original',skip)/total(k,skip)-1)
writer=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n')
writer.writerow('kernel windows links tests seconds gain_pct faster_rows omit_low_pct omit_high_pct'.split())
for k in labels:
    drop=[change(k,i) for i in d[k]]
    sums=[sum(int(r[c]) for r in d[k].values()) for c in ('links','tests')]
    writer.writerow([k,len(d[k])*400000000,*sums,str(total(k,None)),f'{change(k):.5f}',sum(timing(k,i)<timing('original',i) for i in d[k]),f'{min(drop):.5f}',f'{max(drop):.5f}'])
