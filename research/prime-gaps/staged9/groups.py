"""Stage limits for each fresh row. A row is kept if every count is at most its limit."""
from pathlib import Path
import csv
import os
HERE=Path(__file__).resolve().parent
ROOT=Path(os.environ.get('GAP_ROOT',HERE.parent))
def baseline(folder):
    with (folder/'rows.tsv').open() as f:
        return {int(r['row']):int(r['cutoff'] if 'cutoff' in r else r['baseline']) for r in csv.DictReader(f,delimiter='\t')}

with (ROOT/'higher397/limits.tsv').open() as f:
    tuned={int(r[0]):tuple(map(int,r[1:])) for r in list(csv.reader(f,delimiter='\t'))[1:]}

with (ROOT/'width9/rows.tsv').open() as f:
    wide={int(r[0]):tuple(map(int,r[4:])) for r in list(csv.reader(f,delimiter='\t'))[1:]}

CONFIG = [
    ('a',367,13800,1,2152,baseline(HERE)),
    ('b',379,14400,110100481,6400,baseline(ROOT/'beyond8')),
    ('c',397,15000,1,4096,baseline(ROOT/'higher397')),
    ('d',401,15200,33554433,843,baseline(ROOT/'covers8')),
    ('e',367,14400,1,2152,baseline(ROOT/'width9')),
]
def limits(tag,i):
    c=BASE[tag][i]
    if tag in ('a','b'):return (c+7,*(round(c*x/569) for x in (534,497,450)))
    if tag=='c':return tuned[i]
    if tag=='d':return c+8,c-37,c-77,c-131
    if tag=='e':return wide[i]
    raise KeyError(tag)

BASE={tag:cuts for tag,_,_,_,_,cuts in CONFIG}
GROUPS=[(tag,p,n,start,blocks,56,{i:limits(tag,i)[0] for i in cuts}) for tag,p,n,start,blocks,cuts in CONFIG]
PREVIOUS=('pursuit','aim','early359','expansion','frontier','cascade')
DESIGNS=(('13800.367','staged9'),('14400.379','beyond8'),('15000.397','higher397'),('15200.401','covers8'),('14400.367','width9'))
PACKED={tag:(196607,n//2) for tag,p,n,*_ in GROUPS}
