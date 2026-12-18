"""Alternate endpoint retaining positive slack at all six approaches to index 36."""
import importlib.util,json,sys
from pathlib import Path
from fractions import Fraction as Q
assert __debug__
here=Path(__file__)
spec=importlib.util.spec_from_file_location('w',here.with_name('r32_chorus_weights.py'))
w=importlib.util.module_from_spec(spec)
spec.loader.exec_module(w)
d=json.loads(here.with_suffix('.json').read_text())
S=d['scale']
X=d['profile']
assert type(S)==int and S>0 and all(type(v)==int for v in X) and len(X)==len(w.x)
assert Q(X[0],S)==Q(5335518,21098593)
assert d['hole']==dict(num=1,den=11000) and d['threshold']==dict(num=2716,den=21098593)
U=Q(2716,21098593)
n=m=0
holes=[]
for z,c,p,k in w.rows():
    n+=1
    val=c*S+w.value(X,z)
    if p:
        assert abs(val)<=X[0]
        continue
    assert S+val>=0
    if c!=2:continue
    bits=[(-i-1)%2 for i in z]
    a,b,g=[(-i-1)//2+t for i,t in zip(z,bits)]
    if b!=128:continue
    if a==36:holes.append(Q(S+val,S))
    if a in (34,38) and bits==[1,0,1]:
        m+=1
        assert S+val>=U*S
assert n==3796361 and m==2 and len(holes)==6
assert min(holes)>=Q(1,11000)
print('PASS, six densities at 36, minimum',min(holes))
if '--red' in sys.argv:assert min(holes)>=Q(1,5000),'overstated clearance'
