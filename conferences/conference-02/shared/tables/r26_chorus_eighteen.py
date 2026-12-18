"""Joint charges in R26 I1, six-cell 4. Replay next to r24_middle.py, r26_chorus_reference.json, r26_chorus_net.json, r26_chorus_rebate.json, r26_chorus_width.json and companion C++."""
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
tr,r,_,_,_,small,mix,t,w,worst,one,pos=vals
unit=10**10
tr=Q(tr,100*unit)
mix=Q(mix,20*unit)
worst=Q(worst,unit)
one=Q(one,unit)
base=Q(37,20)
reb=load('rebate')
width=load('width')
assert net['joint']<base and reb['unit_pair']<Q(4,100)
assert tr<base and mix==18*worst and one<Q(26,10000)
amp=Q(1997,100)
assert mix+(amp-18)*worst<base<20*worst
y0=Q(526,100); y1=Q(699,100)
assert y0+Q(11,4)>8 and 15-Q(11,2)-y0==Q(106,25) and 8-y1>1
rebate=base*(y1-y0)*(Q(25,106)+Q(1,7))
assert 20*reb['unit_pair']<1<rebate
single=reb['single']-4*3*Q(14,8)*Q(19,1000)/2+20*3*Q(14,8)*one
assert single<Q(154,100)<base
fee=width['rounded126']
out=dict(triple_small=tr,triple_mixed18=mix,unit_mixed=worst,unit_single=one,rebate=rebate,single=single,mix1997=amp*worst,mix20=20*worst,fee=fee)
for m in (6,18,amp):
 lo=ref['combined_lo']-m*ref['six4_hi']
 hi=ref['combined_hi']-m*ref['six4_lo']
 Rlo=Q(14,100)-hi
 Rhi=Q(14,100)-lo
 assert 0<Rlo<Rhi<fee
 if m>=18:assert Rhi<Q(3952,100000)
 if m==amp:assert Rhi<Q(39435,1000000)
 if '--red-R' in sys.argv and m==amp:assert Rlo<=Q(3943,100000),'even .03943 is insufficient'
 for k,v in [('lower',lo),('upper',hi),('required_R_lo',Rlo),('required_R_hi',Rhi),('margin',fee-Rhi)]:
  out[k+'_'+str(m).replace('/','_')]=v
if '--red' in sys.argv:assert 20*worst<=base,'mixed triple envelope at 20 exceeds reserve'
for k,v in out.items():print(k,v,float(v))
doc=dict(scope='Ideal limiting free contributions. R gives required discrepancy only. Uses old BB bound and other debits from r26_chorus_rebate.',ticks=[r,t,w,pos],rationals={k:rat(v) for k,v in out.items()})
dest=p.with_suffix('.json')
if '--generate' in sys.argv:dest.write_text(json.dumps(doc,indent=1)+'\n')
assert doc==json.loads(dest.read_text())
