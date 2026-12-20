"""Check deterministic fields and aggregate the paired timings by interval."""
from pathlib import Path
from math import fsum
import csv,sys
path=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().with_name('benchmark.tsv')
with path.open() as f:
    data=list(csv.DictReader(f,delimiter='\t'))
assert len(data)==24
byblock={}
for i,row in enumerate(data):
    j=i%12
    assert int(row['block'])==j and int(row['pass'])==1+i//12
    assert row['first']==('original' if (i//12+j)%2==0 else 'paired')
    assert int(row['threshold'])==1854 and int(row['links'])>0 and int(row['tests'])>0 and row['excess']=='0'
    assert int(row['low'])==147000004000000000000+j*10**11
    assert int(row['high'])-int(row['low'])==500000000
    assert int(row['bytes'])>=int(row['links']) and len(bytes.fromhex(row['sha256']))==32
    assert float(row['original_cpu'])>0 and float(row['paired_cpu'])>0
    key=tuple(row[k] for k in ('links','tests','excess','bytes','sha256'))
    assert byblock.setdefault(j,key)==key

def totals(rows):
    return tuple(fsum(float(row[k]) for row in rows) for k in ('original_cpu','paired_cpu'))

def gain(rows):
    a,b=totals(rows)
    return 100*(a/b-1)

t,v=totals(data)
s=[gain([x for x in data if x['block']!=k]) for k in {row['block'] for row in data}]
print('Distinct width',sum(int(row['high'])-int(row['low']) for row in data[:12]))
print('Links and screens per pass',*(sum(int(row[k]) for row in data[:12]) for k in ('links','tests')))
print('CPU seconds mean across passes',f'{t/2:.6f}',f'{v/2:.6f}')
print('Throughput gains percent, pooled and individual passes',*(f'{gain(d):.5f}' for d in (data,data[:12],data[12:])))
print('Faster intervals',sum(gain([data[j],data[12+j]])>0 for j in range(12)),'of 12')
print('Omitting one interval at a time, min max percent',f'{min(s):.5f}',f'{max(s):.5f}')
