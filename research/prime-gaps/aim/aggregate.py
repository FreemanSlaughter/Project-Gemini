"""Compare the observed outcomes with the sample model, weighted by search volume."""
import csv
from decimal import Decimal as D
from groups import GROUPS
from scan import HERE


def read(name):
    with (HERE/name).open() as f:
        return list(csv.DictReader(f,delimiter='\t'))


def main():
    runs = read('counts.tsv')
    results = read('results.tsv')
    model = {r['run']:r for r in read('estimates.tsv')}
    if len(model)!=len(runs) or set(model)!={r['run'] for r in runs}:
        raise ValueError('Inconsistent runs')
    print('group','windows','selected','early_exits','screens','cpu_seconds',
          'best_merit','above24','predicted24','predicted30','predicted42',
          'retention24','retention30','retention42','predicted42_per_cpu_second',sep='\t')
    for name in [r[0] for r in GROUPS]+['all']:
        current = [r for r in runs if name=='all' or r['run'].startswith(name)]
        tags = {r['run'] for r in current}
        hits = [r for r in results if r['run'] in tags]
        observed = [sum(int(r[field]) for r in current)
                    for field in ['windows','selected','early_exits','screens']]
        sec = sum(D(r['cpu_seconds']) for r in current)
        def predict(field):
            return sum(D(row['windows'])*D(model[row['run']][field])
                       /D(model[row['run']]['sample_windows']) for row in current)
        pred = [predict(f'gt{m}_kept') for m in (24,30,42)]
        ratios = [predict(f'gt{m}_kept') / predict(f'gt{m}_full') for m in (24,30,42)]
        print(name,*observed,sec,max(D(r['merit']) for r in hits),
              sum(D(r['merit'])>24 for r in hits),
              *(f'{v:.7g}' for v in pred+ratios+[pred[-1]/sec]),sep='\t')


if __name__=='__main__':
    main()
