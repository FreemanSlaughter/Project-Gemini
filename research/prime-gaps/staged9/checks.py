"""Check all staged counts and repeat the four sieves on every certified result."""
import csv
import math
import sys
from groups import GROUPS,BASE,limits
from scan import HERE,ROOT
from audit_runs import cover
sys.path.insert(0,str(ROOT/'rank8'))
from check import primes,milestones

def rows(name,root=HERE):
    with (root/(name+'.tsv')).open() as f:
        return list(csv.DictReader(f,delimiter='\t'))

def independent(origin,n):
    ok=bytearray([1])*n
    out=[]
    for q in primes:
        j=-origin%q
        ok[j::q]=bytes(len(range(j,n,q)))
        if q in milestones:out.append(sum(ok))
    return out

def main():
    counts={r['run']:r for r in rows('counts')}
    results=rows('results')
    model={r['run']:r for r in rows('estimates')}
    forecast={r['run']:r for r in rows('forecast')}
    ref={}
    for group,file in [('b','transfer379/limits'),('d','adapt401/rows')]:
        for row in rows(file,ROOT):
            ref[group+row['row']]=tuple(map(int,list(row.values())[1:6]))
    names=[tag+str(i) for tag,*_,cuts in GROUPS for i in cuts]
    assert list(counts)==list(model)==list(forecast)==names
    print('run','base','limit16','limit32','limit65','limit196','entered','pass32','pass65',
          'selected','pairs','new_pairs','new_above24','base_expected','staged_expected',sep='\t')
    for tag,p,n,first,blocks,k,cuts in GROUPS:
        for i in cuts:
            name=tag+str(i)
            threshold=limits(tag,i)
            old=BASE[tag][i]
            if name in ref:assert (old,*threshold)==ref[name]
            assert k==56 and old<=threshold[0]==cuts[i]
            previous=[0]*5
            for line in (HERE/'logs'/(name+'.log')).read_text().splitlines():
                words=line.split()
                assert words[13:19:2]==['entered','pass32','pass65']
                totals=[int(words[j]) for j in (0,14,16,18,2)]
                inc=[x-y for x,y in zip(totals,previous,strict=True)]
                assert min(inc)>=0 and inc==sorted(inc,reverse=True)
                previous=totals
            assert totals[0]==blocks*16384 and totals[-1]==int(counts[name]['selected'])
            step,base=cover(p,n,i,HERE)
            hits=[r for r in results if r['run']==name]
            assert hits
            extra=[]
            for row in hits:
                sizes=independent(step*int(row['multiplier'])+base,n)
                assert sizes[0]==int(row['survivors'])
                assert all(x<=c for x,c in zip(sizes,threshold,strict=True))
                if sizes[0]>old:extra.append(row)
            r=model[name]
            f=forecast[name]
            assert r['windows']==f['windows']=='524288' and r['staged']==f['selected']
            assert math.isclose(float(f['42.540184521013998']),float(r['staged_expected']),rel_tol=2e-8)
            scale=blocks*16384/int(r['windows'])
            print(name,old,*threshold,*totals[1:],len(hits),len(extra),sum(float(x['merit'])>24 for x in extra),
                  *(f'{scale*float(r[q]):.12g}' for q in ['base_expected','staged_expected']),sep='\t')

if __name__=='__main__':main()
