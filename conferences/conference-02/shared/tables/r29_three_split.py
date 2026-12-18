"""Two-mode Volterra tail, following Appendix B.2. Run beside r28_samples.py."""
from pathlib import Path
from fractions import Fraction as F
import json,sys,runpy
from math import factorial
assert __debug__
base=Path(__file__).resolve()
m=runpy.run_path(str(base.with_name('r28_samples.py')))
S=m['S']
rat=m['rat']
M,U,K,N=24,3000,71,244
def weight(i):return abs(F(32*i,(4*i*i-1)*(4*i*i-9)))/m['P']
w=[m['upper'](weight(i)*i/2) for i in range(1,2*U+1)]
prices={}
for k,v in m['generate'](M,U,K):
    ix=180 if k==7 else N if k<=15 else 0
    prices[str(k)]=F(sum(a*b for a,b in zip(v[ix:],w[ix:],strict=True)),S*S)
    if k<=19:print(k,m['ceil'](sum(prices.values())*10**8),flush=True)
assert sum(F(801,100)**i/factorial(i) for i in range(40))>U
assert 2*m['Q']+4/m['P']*F(901,100)<18
omitted=2*F(18**K,factorial(K))/(1-F(18,K+1))*sum(m['upper'](weight(n)) for n in range(1,2*U+1))/S
mid=F(m['ceil']((sum(prices.values())+omitted)*10**8),10**8)
assert (1-F(1,16*U**2))*(1-F(9,16*U**2))*F(1001,1000)>1
x=F(352,100000)
assert x**500>F(5,4*U)**363 and F(14142,10000)**2<2
far=F(1001,1000)/(4*F(14142,10000))*(1+F(1,4*U))**3*F(96,10)*x*(F(500,363)+F(36,25))
far=F(m['ceil'](far*10**8),10**8)
print('mid,far',mid,far)
if '--red' in sys.argv:assert mid<F(5,100),'samples exceed 0.05'
doc=dict(N=N,M=M,U=U,K=K,prices={k:rat(v) for k,v in prices.items()},omitted=rat(omitted),mid=rat(mid),far=rat(far))
path=base.with_suffix('.json')
if '--write' in sys.argv:path.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(path.read_text())==doc
print('PASS')
