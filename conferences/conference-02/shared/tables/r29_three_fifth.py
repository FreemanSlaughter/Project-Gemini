"""Two-mode fifth positive charge, Appendix B.2 seven cells, degree 24."""
import sys,json,runpy
from pathlib import Path
from fractions import Fraction as F
from math import factorial
assert __debug__
base=Path(__file__).resolve()
m=runpy.run_path(str(base.with_name('r28_c5.py')))
N=m['N']
rat=m['rat']
m['c'][:]=[1,-1,0,0]
m['verify_cells']()
assert N==24
total=F(0)
rows=[]
for j,w in enumerate(m['weights']):
    row=m['test'](j)
    total+=F(row['mean']['num'],row['mean']['den'])*w/96
    rows.append(dict(cell=j,weight=rat(F(w,96)),**row))
    assert j==6 or row['count']==0
err=sum((F(11,14)*f)**(N+2) for f in [1,3])/(180*factorial(N-3))
assert total+err<F(2849,10**6)
doc=dict(degree=N,c=m['c'],rows=rows,err=rat(err),upper=rat(total+err))
path=base.with_suffix('.json')
if '--write' in sys.argv:path.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(path.read_text())==doc
if '--red' in sys.argv:assert total+err<F(2848,10**6),'fifth cost misses 0.002848'
print('PASS',m['ceil']((total+err)*10**8))
