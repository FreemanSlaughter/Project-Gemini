"""Compare frozen policies and perturbations of their chosen cutoffs."""
from pathlib import Path
from csv import DictReader

here=Path(__file__).resolve().parent
data=list(DictReader((here/'holdout.tsv').read_text().splitlines(),delimiter='\t'))
windows=32*16384
print('mode','delta','windows','selected','expected_tests','score42','rate6.5','rate8.5','rate10.5',sep='\t')
for mode in ('nominal','robust'):
    for delta in range(-2,3):
        rows=[row for row in data if int(row['cut'])==int(row[mode])+delta]
        assert len(rows)==len({(r['row'],r['first_m']) for r in rows})==16
        hits,tests,selected,offsets=(sum(float(r[k]) for r in rows)
                                      for k in ('score42','expected_tests','selected','offsets'))
        rates=[hits*1e6/(.555*windows*offsets/1098+u*tests) for u in (6.5,8.5,10.5)]
        print(mode,delta,len(rows)*windows,int(selected),f'{tests:.3f}',f'{hits:.10g}',
              *(f'{r:.10g}' for r in rates),sep='\t')
