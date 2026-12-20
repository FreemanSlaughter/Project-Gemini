"""Check stage-by-stage counts in logs and independently sieve every retained pair."""
from pathlib import Path
import math
import csv
import sys
from groups import GROUPS,BASE,limits
from scan import HERE,ROOT
from audit_runs import cover
sys.path.insert(0,str(ROOT/'rank8'))
from check import direct
from pilot import gates

def rows(name):
    with (HERE/(name+'.tsv')).open() as f:
        return list(csv.DictReader(f,delimiter='\t'))

def main():
    tag,p,n,first,blocks,k,cuts=GROUPS[0]
    counts={r['run']:r for r in rows('counts')}
    results=rows('results')
    model={r['run']:r for r in rows('estimates')}
    print('run','base','limit16','limit32','limit65','limit196','entered','pass32','pass65',
          'selected','pairs','new_pairs','new_above24','base_expected','cascade_expected',sep='\t')
    for i in BASE:
        name=tag+str(i)
        threshold=limits(i)
        assert threshold==gates(BASE[i])[2][1:]
        previous=[0]*5
        for line in (HERE/'logs'/(name+'.log')).read_text().splitlines():
            words=line.split()
            assert words[13:19:2]==['entered','pass32','pass65']
            totals=[int(words[j]) for j in (0,14,16,18,2)]
            increments=[x-y for x,y in zip(totals,previous)]
            assert min(increments)>=0 and increments==sorted(increments,reverse=True)
            previous=totals
        assert totals[0]==blocks*16384 and totals[-1]==int(counts[name]['selected'])
        step,base=cover(p,n,i,HERE)
        hits=[r for r in results if r['run']==name]
        extra=[]
        for row in hits:
            origin=step*int(row['multiplier'])+base
            sizes,_=direct(origin,math.log(origin))
            assert sizes[0]==int(row['survivors'])
            assert all(x<=c for x,c in zip(sizes,threshold,strict=True))
            if sizes[0]>BASE[i]:extra.append(row)
        r=model[name]
        scale=blocks*16384/int(r['windows'])
        print(name,BASE[i],*threshold,*totals[1:],len(hits),len(extra),sum(float(x['merit'])>24 for x in extra),
              *(f'{scale*float(r[q]):.10g}' for q in ['base_expected','cascade_expected']),sep='\t')
