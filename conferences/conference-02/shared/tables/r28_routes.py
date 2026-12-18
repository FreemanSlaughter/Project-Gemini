"""R26 029 routes in the original order or with the smaller child first."""
from fractions import Fraction as Q
from pathlib import Path
import sys,json
assert __debug__
def load(stem):
    p=Path(__file__).resolve().with_name(stem+'.json')
    return json.loads((p if p.exists() else p.parents[2]/'shared/tables'/p.name).read_text())
def read(v):return Q(v['num'],v['den'])
def rat(x):return dict(num=x.numerator,den=x.denominator)
def ceil(x):return -(-x//1)
m,p,cub,rr=map(load,['r28_move','r27_pathcharge','r27_cubic','r26_reroute'])
U,K1=[read(cub[k]) for k in ('U','K1')]
R=list(map(read,cub['R']))
L,J,H,tc=[read(m[k]) for k in ('L','J','H','tc')]
v=list(map(read,p['v']))
price=read(m['green']['price'])
budget=read(m['budget'])
A,B,T,eps=[read(rr[k]) for k in ('long','no_anchor','tail_upper','error')]
Y=Q(25,3)
# The second transfer really can have Q < 4 in the original fallback.
x,y,u=Q(3,2),Q(35,4),Q(7)
assert y>Y and (Y-1)/2<u<=Y-1 and x+u>Y and 1<=x<2 and 1<=y-u<2
assert x+y-u<4 and x+y-1-u>=1
raw=tc-L*(R[1]-R[2])/2-Q(67,10)*K1*(R[2]-R[4])
sorted_tc=raw-(J*(R[2]-R[3])+H*(R[3]-R[4]))/2-Q(67,10)*K1*R[4]-Q(437,1600)*(4*v[0]+6*v[1])
assert Q(19,1000)<raw<Q(2,100) and Q(17,1000)<sorted_tc<Q(174,10000)
assert 0<L<J<H and tc<Q(35,1000)
tail=T/(Y-3)
extra=U*A*Q(3,400)*tail
S=10**11
f=read(m['f'])
def row(g,surcharge):
    cost=price+surcharge
    upper=U*(f+g*(A+B+(A-B)*T))+eps+cost
    print('g',g,'charge, upper (1e-11)',ceil(cost*S),ceil(upper*S))
    return {k:rat(z) for k,z in dict(g=g,charge=cost,upper=upper).items()}
print('centers (millionths)',ceil(raw*10**6),ceil(sorted_tc*10**6))
original=row(Q(1,100),extra)
small=row(Q(87,10000),0)
red=row(Q(1,100),U*A*Q(3,400)*T/5)
assert read(red['charge'])>budget
assert read((red if '--red' in sys.argv else original)['charge'])<budget,'exceptional charge'
out=dict(scope='Nonnegative signed cubic family. Original fallback and smaller-child-first variant. Width charge on exceptional second transfer only.',
    original=original,small=small,red=red,**{k:rat(z) for k,z in dict(raw=raw,sorted_tc=sorted_tc,
    tail=tail,extra=extra,budget=budget,f=f,x=x,y=y,u=u).items()})
dest=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:dest.write_text(json.dumps(out,indent=2)+'\n')
assert json.loads(dest.read_text())==out
