"""The coarse limit is followed by three tests on the same surviving offsets."""
import csv
from pathlib import Path

with (Path(__file__).parent/'rows.tsv').open() as f:
    BASE = {int(r['row']):int(r['cutoff']) for r in csv.DictReader(f,delimiter='\t')}
assert list(BASE)==list(range(1,19))
def limits(row):
    c = BASE[row]
    return (c+7,*(round(c*d/569) for d in (534,497,450)))

GROUPS = [('k',367,13800,1,2152,56,{i:limits(i)[0] for i in BASE})]
PREVIOUS = ('pursuit','aim','early359','expansion','frontier')
DESIGNS = (('13800.367','cascade'),)
# Shared log parser expects the extra skipped count for the packed sieve.
PACKED = {'k': (196607,6900)}
