"""Joint charges in R26 I1, six-cell 4. Replay next to r24_middle.py, r26_chorus_reference.json, r26_chorus_net.json and companion C++."""
from r24_middle import *
import json,pathlib,subprocess,sys,tempfile
assert __debug__
p=pathlib.Path(__file__).resolve()
def load(name):
 js=json.loads(p.with_name('r26_chorus_'+name+'.json').read_text())
 return {k:Q(t['num'],t['den']) for k,t in js['rationals'].items()}
net=load('net')
ref=load('reference')
V,F,_=list(shapes(6,15))[4]
A=list(map(sum,zip(*V)))
assert len(V)==6 and dim(V)==6
for v in V:
 x=[Q(15*z,sum(v)) for z in v]
 assert 1<=x[0]<=x[2]<=Q(5,2) and Q(11,4)<=x[3]<=x[5]<=Q(19,5)
 assert x[4]+x[5]<=7 and x[1]+x[2]+x[5]<=7
 assert Q(9,2)<=sum(x[:3])<=6 and x[1]+x[2]<=4
def low(B):return 15*sum(A[i] for i in B)<7*sum(A)
def h(B):
 return -sum((-1)**l for l in range(7-len(B)) for R in combinations(sorted(set(range(6))-set(B)),l) if low(B+R))
for l in range(7):
 row={(sum(i<3 for i in B),h(B)) for B in combinations(range(6),l) if low(B)}
 assert row==[{(0,0)},{(1,-3),(0,1)},{(2,3),(1,1),(0,-1)},{(2,-1),(3,-1)},set(),set(),set()][l]
with tempfile.TemporaryDirectory() as d:
 exe=pathlib.Path(d)/'bounds'
 subprocess.run(['g++','-O2','-std=c++17',str(p.with_suffix('.cpp')),'-o',str(exe)],check=True)
 vals=list(map(int,subprocess.check_output([str(exe)]).split()))
tr,r,_,_,_,small,mix,t,w,_,pair,u=vals
unit=10**10
tr=Q(tr,20*unit)
mix=Q(mix,20*unit)
small=Q(small,unit)
pair=Q(pair,unit)
base=Q(37,20)
assert net['four']<Q(52,100) and net['dec']<Q(158,1000) and net['joint']<base
assert small<Q(19,1000) and tr<Q(1817,1000) and mix<Q(1838,1000)
rebate=base*8*Q(2,5)/21
assert pair<Q(4,100) and 4*pair<rebate
oldpair=Q(67,10)*Q(19,1000)
assert oldpair<2-base
single=2*Q(14,8)*oldpair/2+base*(Q(52,100)+Q(14,8)*Q(158,1000)*Q(14,10)**2/12)+4*3*Q(14,8)*Q(19,1000)/2
assert single<base
charged_lo=ref['combined_lo']-4*ref['six4_hi']
charged_hi=ref['combined_hi']-4*ref['six4_lo']
net_lo=ref['net_lo']-4*ref['six4_hi']
Rlo=Q(14,100)-charged_hi
Rhi=Q(14,100)-charged_lo
slack=ref['fee']-Rhi
assert 0<Rlo<Rhi<ref['fee'] and slack>Q(12,10**6)
assert 4*pair>2-base
if '--red' in sys.argv:assert 4*pair<=2-base,'unrebated enclosure fails even alone'
if '--red-R' in sys.argv:assert Rlo<=Q(4,100),'rough discrepancy of .04 is insufficient'
vals=dict(triple_small=tr,triple_mixed=mix,unit_small=small,unit_pair=pair,rebate=rebate,single=single,net_lo=net_lo,charged_lo=charged_lo,charged_hi=charged_hi,Rlo=Rlo,Rhi=Rhi,slack=slack)
for k,v in vals.items():print(k,v,float(v))
doc=dict(scope='Ideal limiting free-cell charge with +4 on six-cell 4. R is a required discrepancy, not an attained one.',ticks=[r,t,w,u],rationals={k:rat(v) for k,v in vals.items()})
dest=p.with_suffix('.json')
if '--generate' in sys.argv:dest.write_text(json.dumps(doc,indent=1)+'\n')
assert doc==json.loads(dest.read_text())
