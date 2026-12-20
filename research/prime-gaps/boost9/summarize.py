"""Summarize rates, use both orders and test sensitivity by dropping each row."""
from decimal import Decimal as D
import csv
import sys
from pathlib import Path
from common import HERE,WINDOWS,load_rows
from measure import FIRST,TEST,METHODS,new_rows,orders

def summaries(root):
    with (HERE/'pilot.tsv').open() as f:
        rows=list(csv.DictReader(f,delimiter='\t'))
    data={(int(r['row']),r['method'],int(r['pass'])):r for r in rows}
    assert len(data)==len(rows)==len(TEST)*len(METHODS)*2
    old=load_rows(root)
    new=new_rows()
    for i in TEST:
        for j,plan in enumerate(orders(i),1):
            for method in plan:
                r=data[(i,method,j)]
                assert int(r['order'])==1+plan.index(method)
                assert int(r['windows'])==WINDOWS and int(r['first'])==FIRST
                assert int(r['stopped'])<=int(r['selected'])<=int(r['pass65'])<=int(r['pass32'])<=int(r['entered'])
                expected=new[i] if method=='retuned' else old[i][1:]
                assert expected==[int(r[k]) for k in ('c16','c32','c65','c196')]
                assert D(r['cpu_s'])>0
                ref=data[(i,'normal' if method=='compact' else method,1)]
                assert all(ref[k]==r[k] for k in r if k not in ('order','pass','cpu_s','method'))
    def rate(method,rows=TEST,passes=(1,2)):
        total=sum(D(data[i,method,1]['expected']) for i in rows)
        cost=sum(D(data[i,method,j]['cpu_s']) for i in rows for j in passes)/len(passes)
        return total/cost
    def ratio(method,ref,rows=TEST,passes=(1,2)):
        return rate(method,rows,passes)/rate(ref,rows,passes)
    w=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    keys='windows entered pass32 pass65 selected new stopped tests skipped'.split()
    labels=[f'{ref}_{what}' for ref in ('normal','compact') for what in ('ratio','pass1','pass2','min_omit1','max_omit1')]
    w(['method',*keys,'seconds_1','seconds_2','seconds_mean','expected','rate',*labels,'merit','gap','row','m'])
    for method in METHODS:
        records=[data[i,method,1] for i in TEST]
        times=[sum(D(data[i,method,j]['cpu_s']) for i in TEST) for j in [1,2]]
        mass=sum(D(r['expected']) for r in records)
        best=max(records,key=lambda r:D(r['merit']))
        ratios=[]
        for ref in ('normal','compact'):
            omit=[ratio(method,ref,[j for j in TEST if j!=i]) for i in TEST]
            ratios.extend([ratio(method,ref),ratio(method,ref,passes=(1,)),ratio(method,ref,passes=(2,)),min(omit),max(omit)])
        w([method,*(sum(int(r[k]) for r in records) for k in keys),*times,sum(times)/2,
           f'{mass:.11g}',f'{rate(method):.11g}',*(f'{val:.8f}' for val in ratios),*(best[k] for k in ('merit','gap','row','m'))])

if __name__=='__main__':summaries(Path(sys.argv[1]) if len(sys.argv)>1 else HERE.parent)
