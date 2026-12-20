"""Combine the two timing orders using only one copy of each window."""
from pathlib import Path
import csv
import sys
from statistics import mean
here=Path(__file__).resolve().parent
with (here/'bench.tsv').open() as f:data=list(csv.DictReader(f,delimiter='\t'))
assert len(data)==64
print('width','windows','selected','tests','skipped','expected','time1','time2','rate','rate_low','rate_high','best','gap','m',sep='\t')
for width in (12000,13200,13800,14400):
    a,b=([r for r in data if int(r['width'])==width and r['trial']==str(j)] for j in (1,2))
    for x,y in zip(a,b,strict=True):
        assert all(x[k]==y[k] for k in x if k not in ('seconds','trial','slot'))
        assert int(x['slot'])+int(y['slot'])==5
    assert len(a)==8
    def ratio(omit=None):
        w=sum(float(x['score42']) for x in a if x['row']!=omit)
        cost=sum(float(x['seconds']) for x in a+b if x['row']!=omit)/2
        return w/cost
    rates=[ratio(x['row']) for x in a]
    best=max(a,key=lambda x:float(x['merit']))
    print(width,8*12*16384,*(sum(int(x[k]) for x in a) for k in ['selected','tests','skipped']),
          f"{sum(float(x['score42']) for x in a):.12g}",*(f"{sum(float(x['seconds']) for x in rows):.7f}" for rows in (a,b)),
          *(f'{v:.11g}' for v in (ratio(),min(rates),max(rates))),best['merit'],best['gap'],best['multiplier'],sep='\t')
