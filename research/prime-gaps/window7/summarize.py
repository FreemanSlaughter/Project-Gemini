"""Summarize the two execution orders per set of holdout windows."""
import csv
from pathlib import Path
from collections import defaultdict
data=defaultdict(list)
with Path('holdout.tsv').open() as f:
    for line in csv.DictReader(f,delimiter='\t'):
        data[int(line['row']),int(line['depth'])].append(line)
for key,runs in data.items():
    assert len(runs)==2
    for k in runs[0]:
        if k not in ('cpu_s','rate'):assert runs[0][k]==runs[1][k],(key,k)
depths=sorted(set(depth for _,depth in data))
assert len(depths)==2
fields='windows count_base shortlist selected swapped tests skipped stopped mass_base mass_equal mass_selected'.split()
out=csv.writer(__import__('sys').stdout,delimiter='\t',lineterminator='\n')
out.writerow(['depth',*fields,'cpu_s_first','cpu_s_second','modeled_per_cpu_s','best_merit','best_gap','best_m'])
for depth in depths:
    runs=[data[i,depth] for i in [5,6,7,8]]
    def total(name,num=0):
        return sum(float(pair[num][name]) for pair in runs)
    top=max((r[0] for r in runs),key=lambda r:float(r['best_merit']))
    seconds=[total('cpu_s',j) for j in [0,1]]
    output=[depth,*[int(total(j)) if not j.startswith('mass_') else f'{total(j):.10g}' for j in fields],
            *(f'{s:.6f}' for s in seconds),f"{2*total('mass_selected')/sum(seconds):.8g}",
            top['best_merit'],top['best_gap'],top['best_m']]
    out.writerow(output)
