"""Aggregate matched K=32 and K=56 replays across all 16 covers."""
from pathlib import Path
import csv
from decimal import Decimal as D

here=Path(__file__).resolve().parent
readings=list(csv.DictReader((here/'bench.tsv').read_text().splitlines(),delimiter='\t'))
for row in range(1,17):
    runs={int(v['K']):v for v in readings if int(v['row'])==row}
    assert set(runs)=={32,56}
    a,b=runs[32],runs[56]
    for key in ['first_m','cut','selected','windows']:
        assert a[key]==b[key]
    for key in ['logical_tests','physical_tests','score42','score30','merit']:
        assert D(a[key])>=D(b[key])
    assert int(a['stopped'])<=int(b['stopped'])
print('K windows selected stopped logical_tests physical_tests skipped best_merit row gap best_m cpu_s score42 score30 score42_per_s'.replace(' ','\t'))
for k in (32,56):
    data=[v for v in readings if int(v['K'])==k]
    assert len(data)==16
    best=max(data,key=lambda v:D(v['merit']))
    def total(key):
        return sum(D(v[key]) for v in data)
    print(k,*(total(key) for key in ['windows','selected','stopped','logical_tests','physical_tests','skipped']),
          *(best[key] for key in ['merit','row','gap','best_m']),total('cpu_s'),
          total('score42'),total('score30'),f"{total('score42')/total('cpu_s'):.9g}",sep='\t')
