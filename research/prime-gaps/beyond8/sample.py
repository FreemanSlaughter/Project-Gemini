"""Evaluate frozen cutoff choices on two interior batches per row."""
import csv
import subprocess
import sys
from pathlib import Path

here=Path(__file__).resolve().parent
exe=Path(sys.argv[1]).resolve()
blocks=32
print('row','first_m','offsets','robust','nominal','cut','selected','expected_tests','score42',sep='\t')
for row in csv.DictReader((here/'rows.tsv').read_text().splitlines(),delimiter='\t'):
    i,off,cut,nominal=[int(row[k]) for k in ['row','offsets','cutoff','nominal_cut']]
    for anchor in (1680,5040):
        first=1+(anchor-blocks//2)*16384
        result=subprocess.run(list(map(str,[exe,14400,i,first,blocks,max(cut,nominal)+2,0])),
                              capture_output=True,cwd=here,text=True,check=True)
        data={int(rec['cut']):rec for rec in csv.DictReader(result.stdout.splitlines(),delimiter=' ')
              if rec['prefix']=='56'}
        for c in range(min(cut,nominal)-2,max(cut,nominal)+3):
            rec=data[c]
            print(i,first,off,cut,nominal,c,rec['selected'],rec['tests_model'],rec['score42'],sep='\t',flush=True)
