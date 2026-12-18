"""Two repetitions in the first prefix bin. Replay with --red to overspend."""
from fractions import Fraction as Q
from pathlib import Path
from math import comb
import json,sys
assert __debug__
def load(stem):
    p=Path(__file__).resolve().with_name(stem+'.json')
    return json.loads((p if p.exists() else p.parents[2]/'shared/tables'/p.name).read_text())
def read(v):return Q(v['num'],v['den'])
def rat(x):return dict(num=x.numerator,den=x.denominator)
def ceil(x):return -(-x//1)
def loglo(t):
    z=(t-1)/(t+1)
    return 2*z*(1+z**2/3+z**4/5)
rows=[(2,8,8,14),(4,9,4,24),(8,10,2,44),(12,7,2,63),(20,11,1,83),(31,8,1,114)]
out=[]
total=0
for k,(t,i,j,c) in enumerate(rows):
    I,J=2*i-1,2*j-1
    assert 2*I+t*J<Q(125,2)
    hi=Q(8,i*j)+Q(2,I*J)
    assert Q(4,i*j)+Q(4,I*J)<=hi<=Q(c,100)
    l=Q(61*t,62-t)
    n=0
    while l>=2:
        n+=1
        l/=2
    assert 1<=l<2
    gain=Q((rows[k+1][3] if k<5 else 155)-c,100)
    assert gain>0
    mass=(n*loglo(Q(2))+loglo(l))/62
    total+=gain*mass
    out.append(dict(t=t,i=i,j=j,c=c,n=n,upper=rat(hi),gain=rat(gain),mass=rat(mass)))
Z=Q(65,1000)
assert Z<total<Q(66,1000)
absorb,prev,p,cub,rr=map(load,['r28_absorb','r28_fraction','r27_pathcharge','r27_cubic','r26_reroute'])
R=list(map(read,cub['R']))
U=read(cub['U'])
k2=Q(409,100)*2/121
W=2*Z-Q(55,100)*k2
L=read(absorb['L'])-2*W
assert 0<L<read(absorb['L'])
tc=read(absorb['tc'])-2*W*(R[1]-R[2])
shift=Z*R[1]
first=read(p['alpha'][0])-shift
assert first>0 and first>(read(absorb['reduction'])-Z)*R[1]
unit=read(prev['unit'])
budget=read(prev['budget'])
S=10**11
A,B,T,eps=[read(rr[k]) for k in ('long','no_anchor','tail_upper','error')]
f,g=Q(45,100),Q(21,1000)
path=U*(f+g*(A+B+(A-B)*T))+eps
mean=read(absorb['mean'])-shift*(read(cub['m1'][0])-1)
def test(x):
    for m in range(60):
        assert m+2<=6-x+x*comb(m,4)
        assert comb(m+2,2)<=15-5*x+5*x*comb(m,4)
    sc=read(absorb['sc'])-(x-read(prev['green']['x']))*unit-shift*(5-x)
    price=read(prev['remain'])+U*x*(unit-shift)*read(prev['M4'])
    assert sc<f and tc<2*g
    print(x,'centers in millionths',ceil(sc*10**6),ceil(tc*10**6),'charge, path, mean in 1e-11',*(ceil(v*S) for v in (price,path+price,mean*U)))
    return dict(x=rat(x),sc=rat(sc),price=rat(price),path_total=rat(path+price))
green=test(Q(2,5))
red=test(Q(21,50))
assert read(red['price'])>budget
print('saving floor in millionths',total*10**6//1,'powers',[z['n'] for z in out])
assert read((red if '--red' in sys.argv else green)['price'])<budget,'path budget'
obj=dict(scope='R28 005 nonnegative nested signed cubic paths. First prefix bin only.',rows=out,green=green,red=red,
         **{k:rat(y) for k,y in dict(total=total,Z=Z,W=W,L=L,tc=tc,f=f,g=g,mean=mean,direct=U*mean,budget=budget).items()})
dest=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:dest.write_text(json.dumps(obj,indent=2)+'\n')
assert json.loads(dest.read_text())==obj
