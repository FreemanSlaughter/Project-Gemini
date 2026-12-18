"""Replace C5 alone, under the balanced sign hypothesis."""
import json, sys
from fractions import Fraction as Q
from pathlib import Path
from hashlib import sha256
assert __debug__
path=Path(__file__).resolve().with_suffix('.json')
base=path.parent if (path.parent/'r26_beta02_zero_float_cert.json').exists() else path.parent/'../../shared/tables'
def frac(q):return dict(num=q.numerator,den=q.denominator)
def read(x):return Q(x['num'],x['den'])
hashes={}
def load(name):
    b=(base/name).read_bytes()
    hashes[name]=sha256(b).hexdigest()
    return json.loads(b)
a=load('r26_beta02_zero_float_cert.json')['beta_0_2_exact_summands']
b=load('r27_crossing.json')['beta02']
r=load('r26radau.json')
assert read(r['low'])<read(b['lo'])<read(b['hi'])<read(r['high'])
terms={k:read(a[k]) for k in ['C3_ub','C4_exact','C5_ub','C6_exact','odd_lo_ub','rem_lo_ub','hi_tail_ub']}
assert sum(terms.values())==read(a['C_comp_ub'])==Q(1547,5000)
assert sum(terms.values())-terms['C5_ub']+read(r['high'])==Q(309048709,10**9)
terms['C5_ub']=read(b['hi'])
c=sum(terms.values())
assert c==Q(193154193,625000000)
assert Q(32357569 if '--red' in sys.argv else 32357568,10**7)<1/c<Q(32357569,10**7),1/c
doc=dict(scope='Conditional on the R26 tail bounds and nonpositive balanced Q5 in the smooth Beta(0,2) model.',sources=hashes,terms={k:frac(v) for k,v in terms.items()},upper=frac(c),reciprocal=frac(1/c))
if '--generate' in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(path.read_text())==doc
print('PASS',c,1/c)
