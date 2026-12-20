"""Twelve fresh rows using the new 367# strike kernel and fitted limits."""
from pathlib import Path
import csv
import os
HERE=Path(__file__).resolve().parent
ROOT=Path(os.environ.get('GAP_ROOT',HERE.parent))
with (HERE/'rows.tsv').open() as f:
    BASE={'f':{int(r['row']):int(r['cutoff']) for r in csv.DictReader(f,delimiter='\t')}}
changes=tuple(map(int,(ROOT/'compact9/fit.txt').read_text().splitlines()[-1].split()[:4]))
assert changes==(2,3,3,-4)
def limits(tag,i):
    c=BASE[tag][i]
    prev=(c+7,*(round(c*x/569) for x in (534,497,450)))
    return tuple(x+d for x,d in zip(prev,changes,strict=True))

GROUPS=[('f',367,13800,1,2152,56,{i:limits('f',i)[0] for i in BASE['f']})]
PREVIOUS=('pursuit','aim','early359','expansion','frontier','cascade','staged9')
DESIGNS=()
PACKED={'f':(196607,6900)}
