"""Scalar endpoints for reflected star bounds, with and without a balanced identity."""
import sys,hashlib,json
from pathlib import Path
from fractions import Fraction as Q
assert __debug__
src=Path(__file__).resolve()
data=src.with_name('r31_quarter.json')
if not data.exists():data=src.parents[4]/'shared/tables/r31_quarter.json'
raw=data.read_bytes()
sha=hashlib.sha256(raw).hexdigest()
assert sha=='eef7d866408756db24569e1d9a4e39746ccdbefd6f0108465ef75f7c223ad0a9'
def read(key):
    p=json.loads(raw)[key]
    return Q(p['num'],p['den'])
def rat(x):return dict(num=x.numerator,den=x.denominator)
arms=[]
for name,d,target,claimed in [
    ('star',Q(11,500),Q(1154075,10**6),Q(4,10**7)),
    ('balanced',Q(143,5000),Q(1154909,10**6),Q(8,10**7))]:
    x=Q(1,2)+d
    slope=Q(2,3)/x
    r=d/(1+d)
    assert 0<r<1
    ll=2*sum(r**j/j for j in range(1,16,2))
    lh=ll+2*r**17/(17*(1-r*r))
    bl,bh=[8*(l-d/x) for l in (ll,lh)]
    assert 0<bl<bh<4
    if name=='star':
        S,h=Q(17,100),Q(1,50)
        u=Q(2,3)*(1-S)-h
        assert S<Q(1,4)-d and (1-S)/3-h>S
        assert u==Q(8,15)>x and 16*h*(slope-Q(2,3)/u)>bh
        multiplier=S
    else:
        H=Q(1,6)
        assert Q(1,4)-d>H and Q(4,3)-slope>bh
        assert 6*H==1 and 8*H*H==Q(2,9)
        multiplier=Q(1,2)-8*H*H
    mass=1+9*d-9*d*d
    def bound(l,c):
        return Q(2,3)-4*(read('tail')+c)-12*l+12*d+slope*(mass-target)+multiplier*8*(l-d/x)
    lo=bound(lh,read('C3_hi'))
    hi=bound(ll,read('C3_lo'))
    assert claimed<lo<=hi<1
    if '--red' in sys.argv and name=='star':
        prev=hi+2*ll-4*d+slope*3*d*d
        assert prev>0,('old shell misses target, upper billionths',prev*10**9//1)
    if '--red-flat' in sys.argv and name=='balanced':
        prev=hi-(multiplier-H)*bl
        assert prev>0,('without balanced saving, upper billionths',prev*10**9//1)
    arms.append(dict(name=name,values={k:rat(z) for k,z in dict(d=d,slope=slope,loglo=ll,
        loghi=lh,bl=bl,bh=bh,mass=mass,multiplier=multiplier,target=target,
        lower=lo,upper=hi,claimed=claimed).items()}))
    print(name, 'T <=',target,'floor in billionths', lo*10**9//1,hi*10**9//1)
doc=dict(quarter_sha256=sha,arms=arms)
path=src.with_suffix('.json')
if '--write' in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(path.read_text())==doc
print('PASS')
