"""Aggregate actual runs and compare their counts with model.py estimates."""
import csv
from decimal import Decimal as D
from review import HERE


def rows(name):
    with (HERE/name).open() as f:
        return list(csv.DictReader(f,delimiter='\t'))


def main():
    data = rows('counts.tsv')
    pairs = rows('results.tsv')
    model = {item['run']:item for item in rows('model.tsv')}
    if set(model) != {item['run'] for item in data}:
        raise ValueError('Different lists of runs')
    real = ['windows','selected','screens']
    projected = ['modeled_selected','modeled_gt_24','modeled_gt_30_18803','modeled_gt_42_54018']
    print('width', *real, 'cpu_seconds', 'best_merit', 'count_gt_24', *projected,
          'modeled_global_per_cpu_second',sep='\t')
    for width in ('3950','4450','5900','13900','all'):
        group = [row for row in data if width in ('all',row['window_length'])]
        tags = {row['run'] for row in group}
        for row in group:
            if model[row['run']]['width'] != row['window_length']:
                raise ValueError('Model input mismatch')
        hits = [h for h in pairs if h['run'] in tags]
        seconds = sum(D((HERE/'logs'/f'{t}.log').read_text().splitlines()[-1].split()[8][:-1])
                      for t in tags)
        counts = [sum(int(r[col]) for r in group) for col in real]
        pred = [sum(D(model[t][col]) for t in tags) for col in projected]
        print(width,*counts,seconds,max(D(h['merit']) for h in hits),sum(D(h['merit'])>24 for h in hits),
              *(f'{v:.8g}' for v in pred),f'{pred[-1]/seconds:.6e}',sep='\t')


if __name__=='__main__':
    main()
