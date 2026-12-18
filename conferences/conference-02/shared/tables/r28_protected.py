"""Protect N_2 with a two-unit intermediate part and price the residual tail."""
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
routes,move,rect,p,cub,rr=map(load,['r28_routes','r28_move','r28_rectangle','r27_pathcharge','r27_cubic','r26_reroute'])
x=read(move['green']['x'])
for m in range(60):
    assert m+1<=5-x+x*comb(m,4)
    assert comb(m+1,2)<=10-4*x+5*x*comb(m,4)
a=read(p['alpha'][0])-read(rect['Z'])*read(cub['R'][1])
d=read(p['beta'][0])
sc=read(move['green']['sc'])-a-(5-x)*d
tc=read(routes['sorted_tc'])
f,g=Q(413,1000),Q(87,10000)
A,U,eps=[read(rr[k]) for k in ('long','U','error')]
tail=read(routes['tail'])/(Q(25,3)-2)
extra=U*A*(read(move['f'])-f)*tail
price=read(move['green']['price'])+extra
upper=U*(f+2*g*A)+eps+price
print('centers per million',ceil(sc*10**6),ceil(tc*10**6),'price and total 1e-11',ceil(price*10**11),ceil(upper*10**11))
assert tc<2*g and price<read(move['budget']) and Q(412,1000)<sc<f
assert sc<(Q(412,1000) if '--red' in sys.argv else f),'protected center'
obj=dict(scope='Smaller child, intermediate b=min(2,Y-u), no reverse moves, two transfers charged on every large parent.',
  **{k:rat(v) for k,v in dict(sc=sc,tc=tc,f=f,g=g,a=a,d=d,tail=tail,extra=extra,price=price,upper=upper,red=Q(412,1000)).items()})
dest=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:dest.write_text(json.dumps(obj,indent=2)+'\n')
assert json.loads(dest.read_text())==obj
