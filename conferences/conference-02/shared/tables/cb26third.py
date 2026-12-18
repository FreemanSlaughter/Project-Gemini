"""Three times the six-part projection less every pair merge once."""
import sys
red="--red" in sys.argv
if red:sys.argv.remove("--red")
from cb26_merges import A,L,projection,combinations,merge,rank
from collections import Counter
from pathlib import Path
import sys,json
pairs=list(combinations(range(6),2))
c=Counter({t:3*v for t,v in projection(A,L).items()})
for p in pairs:
 if red and p==(4,5): continue
 c.subtract(projection(A,merge(p)))
c={t:v for t,v in c.items() if v}
assert rank(c)==2,'lost a merge'
doc=dict(weight=dict(num=1,den=3),norm=dict(num=sum(abs(v) for t,v in c.items() if t),den=3),scaled=[[t,v] for t,v in sorted(c.items())])
print(doc['norm'])
path=Path(__file__).with_suffix('.json')
if '--write' in sys.argv:path.write_text(json.dumps(doc)+'\n')
assert json.loads(path.read_text())==json.loads(json.dumps(doc))
