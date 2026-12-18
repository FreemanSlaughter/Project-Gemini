"""Five-part positive charge for (115,-127,24,-12) by Appendix B at N=D=40.
Run next to r28_c5.py. The Taylor denominator and integer scaling are
unchanged, except that the Taylor coefficient scale is increased to 10^48.
"""
import importlib.util,sys,json
from pathlib import Path
from fractions import Fraction as Q
from math import factorial
assert __debug__
base=Path(__file__).resolve()
spec=importlib.util.spec_from_file_location('cells',base.with_name('r28_c5.py'))
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
if '--original' not in sys.argv:m.c=[115,-127,24,-12]
m.S2=10**48
m.N=40
m.verify_cells()
err=sum(abs(co)*(Q(11,14)*(2*i+1))**(m.N+2) for i,co in enumerate(m.c))/(180*factorial(m.N-3))
# The --red control in the shared implementation halves the cell 3 majorant.
if '--red' in sys.argv:
    m.test(3)
    raise RuntimeError('control did not fire')
C=Q()
rows=[]
for j,w in enumerate(m.weights):
    row=m.test(j)
    a=Q(row['mean']['num'],row['mean']['den'])*w/96
    C+=a
    rows.append(dict(cell=j,weight=m.rat(Q(w,96)),**row))
    print(j,m.ceil(a*10**8),m.ceil(C*10**8),flush=True)
data=dict(c=m.c,degree=m.N,rows=rows,err=m.rat(err),upper=m.rat(C+err))
path=base.with_name('r29_detached_c5_original.json') if '--original' in sys.argv else base.with_suffix('.json')
if '--write' in sys.argv:path.write_text(json.dumps(data,indent=1)+'\n')
assert data==json.loads(path.read_text())
print('PASS',m.ceil((C+err)*10**8))
