"""Interior census, no density cap. Scalar consequences of R26 I2 017 and 029."""
import json, sys
from pathlib import Path
from fractions import Fraction as Q
assert __debug__
here=Path(__file__).resolve().parent
base=here if (here/'r26_split.json').exists() else here.parents[1]/'shared/tables'
def load(name):
    return json.loads((base/(name+'.json')).read_text())
def get(r):
    return Q(r['num'],r['den'])
def rat(x):
    return dict(num=x.numerator,den=x.denominator)
s=load('r26_split')
r=load('r26_reroute')
L=Q(s['full_lower'],s['den'])
U=Q(s['full_upper'],s['den'])
err=get(s['error'])
D=get(r['long'])
last=r['rows'][-1]
assert U==get(r['U']) and err==get(r['error']) and get(r['Y'])==Q(25,3)
assert last['moves']==2 and get(last['g'])==Q(38,1000)
f=get(last['f'])
budget=get(r['target'])-Q(last['upper'],r['unit'])
assert f==Q(1,2) and budget==Q(38170,10**11)
short=L-err-U*D
assert short>Q(194,100000)
theta=Q(1,2) if '--red' in sys.argv else Q(501,1000)
full=(1-f)*short
mixed=(theta-f)*short
assert full>2540*budget
assert mixed>5*budget, 'half-width control has zero excess'
out={'scope':'Common padded parity law, prefix total < h, no density cap. Continuum strip only.',
     **{k:rat(v) for k,v in dict(L=L,U=U,error=err,long_ratio=D,short_lower=short,
          budget=budget,theta=theta,full_excess_lower=full,mixed_excess_lower=mixed).items()}}
dest=here/'r27_padstrip.json'
if '--generate' in sys.argv:
    dest.write_text(json.dumps(out,indent=2)+'\n')
assert out==json.loads(dest.read_text())
print(out)
