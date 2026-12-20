"""All production classes, inclusive multiplier ranges and cutoff policies."""
from pathlib import Path
import csv
import os
HERE=Path(__file__).resolve().parent
ROOT=Path(os.environ.get('GAP_ROOT',HERE.parent))
PREVIOUS=('pursuit','aim','early359','expansion','frontier','cascade','staged9','sprint9')
def rows(name):
    with (HERE/name).open() as file:
        return list(csv.DictReader(file,delimiter='\t'))
PLAN=rows('plan.tsv')
BASE={}
STAGED={}
CONFIG={}
for r in PLAN:
    tag=r['group']
    i=int(r['row'])
    conf=tuple(int(r[k]) for k in ('wheel','width','first','blocks'))
    assert CONFIG.setdefault(tag,conf)==conf
    assert i not in BASE.setdefault(tag,{})
    BASE[tag][i]=int(r['base'])
    STAGED[tag,i]=tuple(int(r[k]) for k in ('max16','max32','max65','max196'))
def limits(tag,i):return STAGED[tag,i]
GROUPS=[(t,p,n,first,blocks,56,{i:limits(t,i)[0] for i in BASE[t]}) for t,(p,n,first,blocks) in CONFIG.items()]
PACKED={t:(196607,n//2) for t,p,n,*_ in GROUPS}

def previous(tag,i):
    """Comparison limits for the four-count rule before compact tuning."""
    c=BASE[tag][i]
    if tag=='a':return c+7,*(round(c*x/569) for x in (534,497,450))
    if tag=='b':return c+8,c-37,c-77,c-131
    return tuple(t-d for t,d in zip(limits(tag,i),(4,3,3,-2),strict=True))

DESIGNS=tuple((f'{n}.{p}',('fresh401' if p==401 else 'opt409' if p==409 else 'beyond10'))
              for _,p,n,*_ in GROUPS if p!=367)
