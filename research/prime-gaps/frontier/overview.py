"""Summarize both campaigns and check each result against the best pre-campaign start."""
from pathlib import Path
from decimal import Decimal as D
from collections import Counter
import csv
import sys
import groups  # Pin this campaign before loading the shared tools.
root=Path(__file__).resolve().parent.parent
sys.path.insert(0,str(root/'aim'))
from audit_runs import prior_starts,expand

def table(folder,name):
    with (root/folder/(name+'.tsv')).open() as f:
        return list(csv.DictReader(f,delimiter='\t'))

def main():
    previous=prior_starts()
    totals=[]
    lower=set()
    for folder in ['frontier','cascade']:
        rows=table(folder,'counts')
        ranked=table(folder,'results')
        if folder=='frontier':
            est={r['run']:int(r['windows'])*D(s['gt42_kept'])/int(s['sample_windows'])
                 for r,s in zip(rows,table(folder,'estimates'),strict=True) if r['run']==s['run']}
            designs={'a':'next8','b':'next8','c':'beyond8','d':'covers8','e':'divisors8','f':'divisors8'}
            cutoffs={src:{int(r['row']):int(r['cutoff']) for r in table(src,'rows')}
                     for src in set(designs.values())}
        else:
            est={r['run']:D(r['cascade_expected']) for r in table(folder,'stages')}
        for row in rows:
            run=row['run']
            if folder=='frontier':
                assert int(row['cutoff'])==cutoffs[designs[run[0]]][int(run[1:])]
            best=[a for a in ranked if a['run']==run]
            assert best
            assert int(row['windows'])==int(row['last_m'])-int(row['first_m'])+1
            for a in best:
                lo=int(a['first_prime'])
                assert lo not in lower
                lower.add(lo)
                g=int(a['gap'])
                assert int(a['second_prime'])==lo+g
                # A positive delta means a shorter starting integer for this length.
                assert (D(a['delta'])>0)==(lo<int(a['previous_start']))
                assert int(a['previous_start'])<=expand(previous[g])
            totals.append((folder,row,best,est[run]))
    print('primorial','method','runs','windows','selected','early_exits','screens','skipped',
          'cpu_seconds','pairs','above24','best_run','best_m','gap','merit','target','shortfall',
          'divisors','witnesses','earlier_starts','expected42','per_cpu_second',sep='\t')
    for p,name in [(367,'frontier'),(367,'cascade'),(379,'frontier'),(401,'frontier'),(367,'all'),(0,'all')]:
        sample=[t for t in totals if (p==0 or int(t[1]['primorial_bound'])==p) and (name=='all' or t[0]==name)]
        hits=[a for folder,r,h,exp in sample for a in h]
        def summed(key):return sum(D(t[1][key]) for t in sample)
        kinds=Counter()
        for folder,r,h,exp in sample:
            for a in h:
                proof=root/folder/'proofs'/(a['run']+'-'+a['multiplier']+'.tsv')
                with proof.open() as f:
                    next(f)
                    kinds.update(line.split()[1] for line in f)
        assert kinds['D']+kinds['M']==sum(int(a['gap'])-1 for a in hits)
        m=max(hits,key=lambda a:D(a['merit']))
        n=sum(D(a['merit'])>24 for a in hits)
        improvements=sum(int(a['first_prime'])<expand(previous[int(a['gap'])]) for a in hits)
        expected=sum(t[3] for t in sample)
        print(p or 'all',name,len(sample),*(summed(k) for k in
              ['windows','selected','early_exits','screens','skipped','cpu_seconds']),len(hits),n,
              *(m[k] for k in ['run','multiplier','gap','merit','minimum_gap_for_overall_record','shortfall']),
              kinds['D'],kinds['M'],improvements,f'{expected:.9g}',f'{expected/summed("cpu_seconds"):.9g}',sep='\t')
if __name__=='__main__':main()
