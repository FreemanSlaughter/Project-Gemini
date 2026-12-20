"""Aggregate the certified results, or compare modeled counts with observed events."""
from collections import Counter
import csv
from decimal import Decimal as D
from pathlib import Path
import math
import sys
from groups import HERE as here

def table(name):
    with (here/(name+'.tsv')).open() as f:
        return list(csv.DictReader(f,delimiter='\t'))

def byrun(name):
    rows=table(name)
    data={r['run']:r for r in rows}
    assert len(data)==len(rows)
    return data

def add(table,keys,field):
    return sum(int(table[i][field]) for i in keys)

def groups():
    for label in [*dict.fromkeys(key[0] for key in counts),'all']:
        yield label,[key for key in counts if label=='all' or key.startswith(label)]

def summary():
    proof={}
    for r in hits:
        path=here/'proofs'/(r['run']+'-'+r['multiplier']+'.tsv')
        with path.open() as f:
            assert next(f).split()==['gap-v1',r['first_prime'],r['gap']]
            parts=Counter(line.split()[1] for line in f)
        assert parts['D']+parts['M']==int(r['gap'])-1
        proof[r['first_prime']]=parts
    assert len(hits)==len(proof)==len(list((here/'proofs').glob('*.json')))==len(list((here/'proofs').glob('*.tsv')))
    print(*'group runs windows entered pass32 pass65 selected early_exits completed screens skipped seconds pairs above24 new_pairs new_above24 improved divisors witnesses leader multiplier gap merit previous_merit required'.split(),sep='\t')
    for label,keys in groups():
        pairs=[r for r in hits if r['run'] in keys]
        best=max(pairs,key=lambda r:D(r['merit']))
        seconds=sum(D(counts[i]['cpu_seconds']) for i in keys)
        parts=sum((proof[r['first_prime']] for r in pairs),Counter())
        print(label,len(keys),add(counts,keys,'windows'),*(add(stages,keys,k) for k in ('entered','pass32','pass65','selected')),
              add(counts,keys,'early_exits'),add(counts,keys,'selected')-add(counts,keys,'early_exits'),
              add(counts,keys,'screens'),add(counts,keys,'skipped'),seconds,len(pairs),sum(D(r['merit'])>24 for r in pairs),
              add(stages,keys,'new_pairs'),add(stages,keys,'new_above24'),
              sum(int(r['first_prime'])<int(r['previous_start']) for r in pairs),parts['D'],parts['M'],
              *(best[k] for k in ['run','multiplier','gap','merit','previous_merit','minimum_gap_for_overall_record']),sep='\t')

def compare():
    print(*'group sample base staged added base_expected staged_expected expected_per_cpu_second gain_percent extra_final extra_expected prefix_expected prefix_actual'.split(),sep='\t')
    for label,keys in groups():
        def project(field):
            return math.fsum(int(counts[i]['windows'])*float(est[i][field])/int(est[i]['windows']) for i in keys)
        orig,new=project('base_expected'),project('staged_expected')
        sec=math.fsum(float(counts[i]['cpu_seconds']) for i in keys)
        pref=math.fsum(int(counts[i]['selected'])*float(est[i]['pass_probability']) for i in keys)
        print(label,*(add(est,keys,k) for k in ('windows','baseline','staged','added')),f'{orig:.12g}',f'{new:.12g}',
              f'{new/sec:.12g}',f'{100*(new/orig-1):.5f}',add(est,keys,'extra_final'),f'{project("extra_expected"):.12g}',
              f'{pref:.4f}',add(counts,keys,'selected')-add(counts,keys,'early_exits'),sep='\t')

def calibration():
    print('group','merit_threshold','expected','observed',sep='\t')
    for label,keys in groups():
        for level in list(forecast[keys[0]])[3:]:
            value=math.fsum(int(counts[i]['windows'])*float(forecast[i][level])/int(forecast[i]['windows']) for i in keys)
            observed=sum(r['run'] in keys and D(r['merit'])>D(level) for r in hits)
            print(label,level,f'{value:.12g}',observed,sep='\t')

def main():
    global counts,stages,est,forecast,hits
    counts,stages,est,forecast=map(byrun,['counts','stages','estimates','forecast'])
    assert counts.keys()==stages.keys()==est.keys()==forecast.keys()
    hits=table('results')
    if len(sys.argv)!=2:sys.exit('Usage: summary.py summary|compare|calibration')
    {'summary':summary,'compare':compare,'calibration':calibration}[sys.argv[1]]()

if __name__=='__main__':main()
