"""Coupled intercepts and a fourth-moment transfer. --red restores the .40 split adjustment."""
from fractions import Fraction as Q
from pathlib import Path
from math import comb
import sys,json
assert __debug__
def load(stem):
    p=Path(__file__).resolve().with_name(stem+'.json')
    return json.loads((p if p.exists() else p.parents[2]/'shared/tables'/p.name).read_text())
def read(v):return Q(v['num'],v['den'])
def rat(x):return dict(num=x.numerator,den=x.denominator)
def ceil(x):return -(-x//1)
rect,strip,prev,p,cub,rr,ex=map(load,['r28_rectangle','r28_strips','r28_fraction','r27_pathcharge','r27_cubic','r26_reroute','r27_excess'])
U,K1,K2=[read(cub[k]) for k in ('U','K1','K2')]
R=list(map(read,cub['R']))
costs=[15,26,48,68,92,127,255]
first=0
for v,c,d in zip(rect['rows'],costs[:-1],costs[1:],strict=True):
    i,j=v['i'],v['j']
    assert Q(8,i*j)+Q(4,(2*i-1)*(2*j-1))<Q(c,100)<Q(d,100)
    first+=Q(d-c,100)*read(v['mass'])
gain=Q(1277,10000)
assert gain<first<Q(1278,10000)
assert Q(8,5)+Q(4,9)<Q(205,100) and 3*9+31<Q(125,2)
assert 3*20<Q(125,2)
assert any(t['nodes']==[0,5,15,20] and read(t['upper'])==Q(79,100) for t in ex['stencils'])
assert 6*9<Q(125,2) and Q(8,25)+Q(4,81)<Q(37,100) and Q(8,25)+Q(2,81)<Q(35,100)
L=read(rect['L'])-2*(gain-read(rect['W']))
H=16*K2+8*K1
J=Q(121,10)*K2+Q(558,100)*K1
assert 0<L<J<H
V=list(map(read,p['v']))
ks=p['ks']
adj=sum(v*k for v,k in zip(V,ks,strict=True))
M4=read(prev['M4'])
frac=Q(437,800)
tc=read(strip['tc'])-2*(gain-read(rect['W']))*(R[1]-R[2])-(H-J)*(R[2]-R[3])-Q(73,10)*K1*R[2]-(1-frac)*adj-frac*V[0]
mv=U*frac*(M4*V[0]+sum(map(read,p['move'][1:])))
unit=read(prev['unit'])-read(rect['Z'])*R[1]
f,g=Q(43,100),Q(7,400)
A,B,T,eps=[read(rr[k]) for k in ('long','no_anchor','tail_upper','error')]
base=U*(f+g*(A+B+(A-B)*T))+eps
budget=read(prev['budget'])
S=10**11
def test(x):
    for m in range(60):
        assert m+2<=6-x+x*comb(m,4)
        assert comb(m+2,2)<=15-5*x+5*x*comb(m,4)
        assert m+1<=4+comb(m,4)
    sc=read(strip['sc'])+(Q(2,5)-x)*unit
    sp=U*(x*unit*M4+sum(map(read,p['split'][1:])))
    price=sp+mv
    assert sc<f and Q(34,1000)<tc<2*g
    print(x,'centers 1e-6',ceil(sc*10**6),ceil(tc*10**6),'charges 1e-11',*(ceil(v*S) for v in (sp,mv,price,price+base)))
    return {k:rat(v) for k,v in dict(x=x,sc=sc,split=sp,move=mv,price=price,total=price+base).items()}
green,red=test(Q(37,100)),test(Q(2,5))
assert read(red['price'])>budget
assert read((red if '--red' in sys.argv else green)['price'])<budget,'three positive charges'
out=dict(scope='R28 009 nested signed cubic strip. Shared prefix count and both fourth moments.',green=green,red=red,costs=costs,
         **{k:rat(v) for k,v in dict(first=first,gain=gain,L=L,J=J,H=H,adj=adj,tc=tc,f=f,g=g,budget=budget).items()})
dest=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:dest.write_text(json.dumps(out,indent=2)+'\n')
assert json.loads(dest.read_text())==out
