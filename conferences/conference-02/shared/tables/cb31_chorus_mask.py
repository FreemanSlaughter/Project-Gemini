"""Exact triangular weights for the balanced arm of cb31_echo_reflect."""
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
import json,hashlib,sys
assert __debug__
src=Path(__file__).resolve()
base=src.parent
if not (base/'cb31_echo_reflect.json').exists():base=src.parents[3]/'shared/tables'
raw=(base/'cb31_echo_reflect.json').read_bytes()
assert hashlib.sha256(raw).hexdigest()=='7b0ae5bb62536157368a62b327f2afe4418a70ecdea4b4c276e13c10044bfbfc'
arm=json.loads(raw)['arms'][1]
assert arm['name']=='balanced'
def q(k):
    t=arm['values'][k]
    return F(t['num'],t['den'])
def rat(x):return dict(num=x.numerator,den=x.denominator)
weights=[(0,11,11,25),(1,10,11,15),(1,11,11,28),(5,7,10,10),(5,7,11,12),(5,8,9,30),(5,8,10,20),(5,9,9,16),(6,6,10,30),(6,7,9,10),(6,7,10,20),(6,8,9,20),(7,7,8,20),(7,7,9,8)]
n=24
marg=[F(0)]*24
mass=F(0)
assert F(5,24)<F(1,4)-q('d')
assert q('multiplier')==F(5,18) and q('bl')>0
for i,j,k,c in weights:
    e=23-i-j-k
    assert e in [0,1] and 0<=i<=j<=k<12 and c>0
    w=F(c,20)
    assert w*q('bh')<F(4,3)-q('slope')
    if '--red-cell' in sys.argv and (i,j,k)==(7,7,9):continue
    for a,b,z in set(permutations((i,j,k))):
        mass+=w/n**2
        marg[2*a+e]+=6*w/n
assert all(v>=1 for v in marg[10:]),marg[10:]
gain=F(1,2)-2*mass
assert gain>q('multiplier')
t=F(1155,1000)
lo=q('lower')+q('bl')*(gain-q('multiplier'))-q('slope')*(t-q('target'))
hi=q('upper')+q('bh')*(gain-q('multiplier'))-q('slope')*(t-q('target'))
print(marg,gain,lo*10**9//1,hi*10**9//1)
assert lo>F(48,1000000)
doc=dict(echo_sha256=hashlib.sha256(raw).hexdigest(),weights_times_20=weights,marginals=list(map(rat,marg)),rationals={k:rat(v) for k,v in dict(mass=mass,gain=gain,T=t,lower=lo,upper=hi).items()})
out=src.with_suffix('.json')
if '--write' in sys.argv:out.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(out.read_text())==json.loads(json.dumps(doc))
if '--red' in sys.argv:assert hi>F(1,20000),'same bound misses .00005'
print('PASS')
