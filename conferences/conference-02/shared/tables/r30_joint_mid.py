"""Joint vectors with 300/300/300/244/244. See r30_mid.md."""
import json,sys,runpy
from pathlib import Path
from fractions import Fraction as F
assert __debug__
base=Path(__file__).resolve()
mid=runpy.run_path(str(base.with_name('r30_mid.py')))
vectors=runpy.run_path(str(base.with_name('r30_joint_low.py')))['vectors']
if '--red' in sys.argv:assert mid['far'](vectors['6'])[1]<F(69,100),'six-mode far exceeds .69'
doc=mid['table']({j:(c,[300]*3+[244]*2) for j,c in vectors.items()})
f=base.with_suffix('.json')
if '--write' in sys.argv:f.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(f.read_text())==doc
print('PASS')
