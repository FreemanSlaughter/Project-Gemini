from itertools import *
from fractions import Fraction as Q
from math import comb
def sets(s):
 for j in range(len(s)+1):yield from combinations(s,j)
def parts(n):
 if not n:yield ();return
 for s in parts(n-1):
  yield s+(1<<(n-1),)
  for i,x in enumerate(s):yield s[:i]+(x|(1<<(n-1)),)+s[i+1:]
def kind(s):
 return ''.join(sorted('v' if x==32 else 'w' if x>32 else 'abc'[x.bit_count()-1] for x in s))
types=['','a','aa','aaa','v','av','b','ab','w','c']
def row(s):
 return tuple(sum((-2)**len(u) for u in sets(s) if sum(u).bit_count()<=(2 if sum(u)&32 else 3) and kind(u)==k) for k in types)
ls=sorted(set((len(p),row(p)) for p in parts(6)))
orig=ls[-1][1]
def signrows():
 for s in ['aaa','av','ab','w','c']:
  for t in sorted(set(sets(s))):
   rem=list(s)
   for a in t:rem.remove(a)
   yield (s,''.join(t)),tuple(-sum((-1)**len(w) for w in sets(rem) if ''.join(sorted(t+w))==k) for k in types)
from pathlib import Path
import json,sys
if not __debug__:raise RuntimeError('assertions required')
assert len(set(parts(6)))==203 and orig==(1,-10,40,-80,-2,20,0,0,0,0)
def rat(x):return dict(num=x.numerator,den=x.denominator)
def dot(a,b):return sum(x*y for x,y in zip(a,b,strict=True))
# All dual coefficients scaled by 824. Sign rows are negatives of atom masses.
dual=[{},{}]
dual[0]={('aaa',''):3416,('aaa','a'):9064,('aaa','aaa'):40376,('av',''):296,('ab','ab'):12468}
dual[1]={('aaa',''):2592,('aaa','aa'):17304,('av',''):1944,('av','av'):14832,('ab','ab'):12468}
mergers=[(4,(1,-4,4,0,0,0,-2,8,-2,0),333),(4,(1,-2,0,0,-2,4,-4,8,0,0),696),
         (5,(1,-8,24,-32,0,0,0,0,-2,0),333),(5,(1,-6,12,-8,-2,12,-2,12,0,0),1725)]
assert all((l,h) in ls and k>0 for l,h,k in mergers)
assert 3564+sum(k for _,_,k in mergers)==6651
for i,d in enumerate(dual):
    assert min(d.values())>=0
    for j in range(10):
        v=3564*(j==0)+sum((-1)**(l+1)*k*h[j] for l,h,k in mergers)
        v+=sum(d.get(s,0)*r[j] for s,r in signrows())
        assert v==(881 if i==0 else 57)*orig[j]
def U(z,y):return (824+6651*(y-z))/(824*y+57*(y-z))
def V(z,y):return 1/z+(1+z**3)/(z*y*(y*y+y*z+z*z))
def wit(t):
    v=[945-75*t,630-50*t,315-25*t,0,t+317,26*t+2,13*t+1,0,378-30*t,0,
       75*t-121,8*t+64,(313-51*t)/2,(313-51*t)/2,67*t-185,0,0,0,0,0]
    return [Q(q)/824 for q in v]
def certify(z):
    assert 6651*z>881
    a,b=z,Q(1)
    assert U(z,a)<V(z,a) and U(z,b)>V(z,b)
    for _ in range(52):
        y=(a+b)/2
        if U(z,y)<V(z,y):a=y
        else:b=y
    lo,hi=U(z,a),U(z,b)
    assert lo<V(z,a) and hi>=V(z,b) and hi-lo<Q(1,10**13)
    # Any number of frequencies. Quartic tangent at the upper atom.
    assert 4*a**3>1+z+z*z+z**3
    C=z**4-4*a**3*z+3*a**4
    assert C==(z-a)**2*(z*z+2*a*z+3*a*a)
    cap=(824*(4*a**3+1)+6651*C)/(2472*a**4+57*C)
    assert lo<=cap and cap-lo<Q(1,10**13)
    # Independent interval bounds for t, y^j except for the two defining rows.
    for t in (lo,hi):
        x=wit(t)
        assert x[0]+x[10]==1 and min(x)>=0
        assert dot(orig*2,x)==t and 824*dot(orig,x[:10])+57*t==6651
        for d in (x[:10],x[10:]):
            assert all(dot(d,r)<=0 for _,r in signrows())
        for l,h in ls:
            X,Y=dot(x[:10],h),dot(x[10:],h)
            for j in range(24):
                if l==6 and j in (1,4):continue
                for y in (a,b):
                    assert 1+(-1)**(l+j)*(X*z**j+Y*y**j)>=0,(l,h,j)
            assert (abs(X)+abs(Y))*b**24<1
    x=wit(lo)
    X,Y=dot(x[:10],orig),dot(x[10:],orig)
    assert X*z+Y*a==1 and X*z**4+Y*a**4>=-1
    assert lo+1>2/z
    print(z,'density x10^12 floor',int((1+lo)*10**12),'y x10^12 floor',int(a*10**12))
    return dict(z=rat(z),upper_mean=list(map(rat,[a,b])),density=list(map(rat,[lo+1,cap+1])),
                witness_at_left=list(map(rat,x)))
data=[certify(z) for z in (Q(1,2),Q(5201,10000),Q(71,125),Q(3,5))]
q=data[1]['density'][0]
assert 2*q['num']>9*q['den']
if '--red' in sys.argv:assert q['num']*5201<=20000*q['den'],'upper mean one is suboptimal'
if '--red-dual' in sys.argv:
    t=Q(q['num'],q['den'])-1
    assert 824*dot(orig,wit(t)[:10])+57*t<=6650,'positive mass facet is tight'
doc=dict(scope='cell 10, all stable mergers, arbitrary sign means in [z,1]',types=types,
    mergers=[[l,list(h),k] for l,h,k in mergers],dual=[{a+':'+b:k for (a,b),k in d.items()} for d in dual],tests=data)
path=Path(__file__).with_suffix('.json')
if '--make' in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(path.read_text())==doc
