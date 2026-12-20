"""Combine the five original groups and the separate faster 367# group."""
import csv
from decimal import Decimal as D
from pathlib import Path

root=Path(__file__).resolve().parent.parent
folders=('staged9','sprint9')
def read(folder,name):
    with (root/folder/(name+'.tsv')).open() as f:
        return list(csv.DictReader(f,delimiter='\t'))

def both(name):
    return [r for folder in folders for r in read(folder,name)]

def main():
    hits=both('results')
    assert len(set(r['first_prime'] for r in hits))==len(hits)
    rows=[r for r in both('summary') if r['group']!='all']
    assert [r['group'] for r in rows]==list('abcdef')
    def show(metric,observed,estimated=''):
        print(metric,observed,estimated if estimated!='' else '-',sep='\t')
    print('metric','observed','estimated',sep='\t')
    for key in ('runs','windows','entered','pass32','pass65','selected','early_exits','completed','screens',
                'skipped','seconds','pairs','new_pairs','new_above24','improved','divisors','witnesses'):
        val=sum(D(r[key]) for r in rows)
        if key=='pairs':assert val==len(hits)
        if key=='windows':assert val==4472635392
        if key=='improved':assert val==sum(int(r['first_prime'])<int(r['previous_start']) for r in hits)
        if key=='completed':
            estimate=sum(D(r['prefix_expected']) for r in both('compare') if r['group']=='all')
            show(key,val,estimate)
        else:show(key,val)
    for key in ['windows','baseline','staged','added']:
        show('sample_'+key,sum(int(r[key]) for r in both('estimates')))
    thresholds=[r for r in both('calibration') if r['group']=='all']
    for t in dict.fromkeys(r['merit_threshold'] for r in thresholds):
        data=[r for r in thresholds if r['merit_threshold']==t]
        assert len(data)==2
        observed=sum(int(r['observed']) for r in data)
        assert observed==sum(D(r['merit'])>D(t) for r in hits)
        show('above_'+t,observed,sum(D(r['expected']) for r in data))
    for order in ['base_expected','staged_expected']:
        show(order,'',sum(D(r[order]) for r in both('compare') if r['group']=='all'))
    best=max(hits,key=lambda r:D(r['merit']))
    for k in ('run','multiplier','gap','merit','previous_merit','minimum_gap_for_overall_record','shortfall'):
        show('best_'+k,best[k])
if __name__=='__main__':main()
