"""Check every logged stage and recount all four survivor totals for proved pairs."""
from groups import GROUPS,HERE,ROOT,BASE,limits,previous,rows
from audit_runs import cover
from pathlib import Path
import math,sys
sys.path.insert(0,str(ROOT/'rank8'))
from check import primes,milestones

def independent(origin,n):
    alive=bytearray([1])*n
    counts=[]
    for q in primes:
        j=-origin%q
        alive[j::q]=bytes(len(range(j,n,q)))
        if q in milestones:counts.append(sum(alive))
    return counts

def main():
    detail=sys.argv[1:]==['--hits']
    if not detail and len(sys.argv)>1:sys.exit('Use checks or checks --hits')
    counts={r['run']:r for r in rows('counts.tsv')}
    model={r['run']:r for r in rows('estimates.tsv')}
    forecast={r['run']:r for r in rows('forecast.tsv')}
    results=rows('results.tsv')
    keys=[tag+str(i) for tag,*_,cuts in GROUPS for i in cuts]
    assert keys==list(counts)==list(model)==list(forecast)
    if detail:
        print(*'run multiplier gap merit n16 n32 n65 n196 coarse_pass prior_pass'.split(),sep='\t')
    else:
        print(*'run entered pass32 pass65 selected pairs new_pairs new_above24 gained_vs_prior gained_above24'.split(),sep='\t')
    for tag,p,n,start,blocks,k,cuts in GROUPS:
        for i in cuts:
            name=tag+str(i)
            coarse=BASE[tag][i]
            old,new=previous(tag,i),limits(tag,i)
            assert k==56 and max(coarse,old[0])<=new[0]==cuts[i]
            last=[0]*5
            for line in (HERE/'logs'/(name+'.log')).read_text().splitlines():
                v=line.split()
                assert v[13:19:2]==['entered','pass32','pass65']
                totals=[int(v[j]) for j in (0,14,16,18,2)]
                inc=[x-y for x,y in zip(totals,last,strict=True)]
                assert min(inc)>=0 and inc==sorted(inc,reverse=True)
                last=totals
            assert totals[0]==blocks*16384 and totals[4]==int(counts[name]['selected'])
            step,base=cover(p,n,i,HERE)
            hits=[r for r in results if r['run']==name]
            assert hits
            extra=[]
            gained=[]
            for row in hits:
                sizes=independent(step*int(row['multiplier'])+base,n)
                assert sizes[0]==int(row['survivors'])
                assert all(x<=y for x,y in zip(sizes,new,strict=True))
                passed=all(x<=y for x,y in zip(sizes,old,strict=True))
                if sizes[0]>coarse:extra.append(row)
                if not passed:gained.append(row)
                if detail:print(name,row['multiplier'],row['gap'],row['merit'],*sizes,int(sizes[0]<=coarse),int(passed),sep='\t')
            r,f=model[name],forecast[name]
            assert r['windows']==f['windows']=='524288' and r['staged']==f['selected']
            assert int(r['prior'])+int(r['gained'])-int(r['lost'])==int(r['staged'])
            assert math.isclose(float(r['prior_expected'])+float(r['gained_expected'])-float(r['lost_expected']),
                                float(r['staged_expected']),rel_tol=2e-10)
            assert math.isclose(float(f['42.540184521013998']),float(r['staged_expected']),rel_tol=2e-10)
            if not detail:
                print(name,*totals[1:],len(hits),len(extra),sum(float(x['merit'])>24 for x in extra),
                      len(gained),sum(float(x['merit'])>24 for x in gained),sep='\t')
