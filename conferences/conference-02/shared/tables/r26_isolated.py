"""Isolated odd rows in the linear strip. --red retains only the singleton lift."""
import sys,json
from fractions import Fraction as Q
from pathlib import Path
assert __debug__
def rat(a):return dict(num=a.numerator,den=a.denominator)
def val(r):return Q(r['num'],r['den'])
def read(name):
 p=Path(__file__).with_name(name)
 return json.loads((p if p.exists() else Path('../../shared/tables')/name).read_text())
bias=read('r26_bias.json')
lev=read('r26_levels.json')
Y=Q(25,3)
assert bias['rows'][0]['Y']==rat(Y) and bias['zgate']<0
A=val(bias['ordinary_lower'])
C=Q(561458,10**6)
err=val(bias['error'])
goal=val(bias['target'])
unit=lev['unit']
single=Q(lev['single_lower'],unit)-err
frozen=A*val(bias['rows'][0]['c'])/C-err
# Ordinary all-large reciprocal density at total q is omega(q/Y)/Y.
# Bound omega below for q/Y>=5 by right denominator and lower-integral cells.
H=12000
S=10**14
w=[0]*H
a=H*S
for i in range(H,6*H):
 w.append(a//(i+1))
 a+=w[i-H]
om=Q(5613,10000)
assert min(w[5*H:])>=S*om
assert Q(7*125,15)-1>=5*Y
# On all-large odd rows the mark is at least 1-2v/r.
# Odd mass >= half total by the signed Dickman identity.
# Average z <= .68 in the B measure from 025. The ratio below
# decreases with z and decreases in r.
z=val(bias['zmean_upper'])
ratio=(Q(1,15)+2*(1-z)/126)/(Q(1,5)-2*z/126)
pure=A*om*ratio/(C*Y)-err
assert 0<single<pure<frozen<A
# Compact downward-rounded prices for the final scalar checks.
def cut(x):return Q((x*unit)//1,unit)
full,frozen,pure,single=map(cut,(A-err,frozen,pure,single))
def bound(a,b):
 f=Q(a,1000);g=Q(b,1000)
 assert 0<=g<=1-f
 h=min(g,1-f-g)
 base=f*full+g*frozen+(1-f-g)*single
 result=base+h*(pure-single)
 return dict(f=rat(f),g=rat(g),lift=rat(h),upper_height=rat(f+g+h),lower=(result*unit)//1,only_single=(base*unit)//1)
rows=[]
for a in [450,475,500,510,515]:
 for b in range(1,1001-a):
  row=bound(a,b)
  if row['lower']>unit*goal:
   row['previous']=bound(a,b-1)['lower']
   rows.append(row)
   break
assert len(rows)==5 and rows[0]['only_single']<goal*unit
doc=dict(scope='Independent rows, Y=25/3, pointwise local splits and unrestricted two-part transfers. Isolated odd lift only.',H=H,S=S,omega_grid_min=min(w[5*H:]),omega=rat(om),Y=rat(Y),C=rat(C),ratio=rat(ratio),full=rat(full),frozen=rat(frozen),pure=rat(pure),single=rat(single),unit=unit,target=rat(goal),rows=rows)
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(doc,indent=2)+'\n')
assert doc==json.loads(p.read_text())
print(doc)
if '--red' in sys.argv:assert rows[0]['only_single']>goal*unit,'singleton-only certificate falls short'
