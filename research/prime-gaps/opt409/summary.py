"""Aggregate paired trial measurements and bootstrap whole source families."""
from collections import Counter,defaultdict
import csv
from math import fsum
from pathlib import Path
import random
import sys
from design import table,here,ROWS,N
from trial import alternatives,base

def summarize():
    data=table(here/'paired.tsv')
    patterns={r['row']:r for r in table(here/'rows.tsv')}
    rows=defaultdict(dict)
    for r in data:
        i,kind=r['row'],r['method']
        assert i in patterns and kind not in rows[i]
        assert int(r['early'])<=int(r['selected'])<=int(r['pass65'])<=int(r['pass32'])<=int(r['entered'])<=N
        assert list(base(r))==list(alternatives(patterns[i])[kind])
        rows[i][kind]=r
    assert set(rows)==set(patterns) and len(rows)==ROWS
    for group in rows.values():
        assert {int(r['order']) for r in group.values()}=={1,2,3,4}
        assert all(group['compact'][k]==group['phase'][k] for k in group['compact'] if k not in ('order','method','cpu'))
    write=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    write('method windows entered pass32 pass65 selected early tests skipped mass cpu rate ratio q025 q975 balanced_ratio rows_faster best_row best_m best_gap best_merit'.split())
    for label in ('compact','phase','transfer','fit'):
        records=[group[label] for group in rows.values()]
        def total(field):return sum(int(r[field]) for r in records)
        best=max(records,key=lambda x:float(x['merit']))
        paired=[]
        clusters=defaultdict(list)
        for i,group in rows.items():
            r,t=group[label],group['compact']
            obs=tuple(float(x[k]) for x in (r,t) for k in ('mass','cpu'))
            clusters[patterns[i]['source']].append(obs)
            paired.append(obs)
        def aggregate(samples):
            return tuple(map(fsum,zip(*samples)))
        def ratio(v):
            m,t,n,s=aggregate(v)
            return m*s/(n*t)
        groups=[aggregate(obs) for obs in clusters.values()]
        rng=random.Random(40915200)
        dist=sorted(ratio(rng.choices(groups,k=len(groups))) for _ in range(5000))
        m,t,n,s=aggregate(paired)
        write([label,ROWS*N,*(total(k) for k in ('entered','pass32','pass65','selected','early','tests','skipped')),
               f'{m:.11g}',f'{t:.6f}',f'{m/t:.11g}',
               *(f'{v:.7f}' for v in (ratio(paired),dist[124],dist[4874],ratio(paired[:120]))),
               sum(a*d>b*c for a,b,c,d in paired),*(best[k] for k in ('row','m','gap','merit'))])
if __name__=='__main__':summarize()
