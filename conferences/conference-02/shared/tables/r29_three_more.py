"""D2, odd lengths 9 to 15. Appendix B.2 with b_i for (1,-1)."""
from pathlib import Path
import json,sys,runpy
from fractions import Fraction as F
assert __debug__
base=Path(__file__).resolve()
def module(name):
    return runpy.run_path(str(base.with_name(name+'.py')))
m=module('r28_more')
N,D,R=m['N'],m['D'],m['R']
assert (N,D,R)==(244,48,32)
def weights(i):return F(-32*i,(4*i*i-1)*(4*i*i-9))
assert max(abs(weights(i)) for i in range(1,N+1))<99
m['poisson'].__globals__.update(weights=weights)
rat=m['rat']
acc=m['poisson']()
prices={str(k):m['price'](k,a) for k,a in acc.items()}
assert set(map(int,prices))=={9,11,13,15}
low=sum(prices.values())
if '--red' in sys.argv:assert low<F(9,100),'prefix exceeds 0.09'
doc=dict(N=N,D=D,R=R,prices={k:rat(v) for k,v in prices.items()},low=rat(low),acc={str(k):v for k,v in acc.items()})
path=base.with_suffix('.json')
if '--write' in sys.argv:path.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(path.read_text())==doc
print('PASS',low)
