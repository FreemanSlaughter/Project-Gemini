"""R26 I2. Local splits with one short transfer, or at most two arbitrary transfers.
--red increases the short-transfer tolerance by one thousandth.
"""
from fractions import Fraction as Q
from pathlib import Path
import sys, json
assert __debug__
def rat(q): return dict(num=q.numerator,den=q.denominator)
def ceil(q): return -((-q)//1)
def up(n,d): return -(-n//d)
def read(file):
    p=Path(__file__).with_name(file)
    return json.loads((p if p.exists() else Path('../../shared/tables')/file).read_text())
split=read('r26_split.json')
unit=10**11
U=Q(split['full_upper'],split['den'])
assert U==Q(316530149,unit)
target=Q(167384920,unit)
err=Q(1,10**12)
H=6000
S=10**14
# Omega on cells from 1 to 6, the bound on [5,6] propagates.
b=[0]*H
acc=H*S
for i in range(H,6*H):
    acc+=b[i-H]
    b.append(up(acc,i))
om=Q(562,1000)
assert max(b[5*H:])<=om*S
# Upper left rectangles for Dickman at nodes.
rho=[S]*(H+1)
acc=H*S
for i in range(H+1,8*H+1):
    rho.append(up(acc,i))
    acc+=rho[i]-rho[i-H]
Y=Q(25,3)
L=(Y-1)/2
assert L*H==int(L*H)
tail=Q(11015,10**6)
remote=Q(1,10**6)
assert (Y-1)*H==int((Y-1)*H) and rho[int((Y-1)*H)]<=remote*S
assert rho[int(L*H)]<=tail*S
C=Q(561461,10**6)
R=(1+1/(2*Y*(Y+1)))/(Y+1)
assert 1/Y-1/(Y*(Y+1))<=R
vmin=Q(7*125,15)-1
assert vmin-Q(126,15)>=5*Y>=Y+2
# Integrated upper bounds as fractions of U, counting each pair once.
long=2*R/C
no_anchor=2*(1-Q(10,121)*(Y-1))*om/(C*Y)
single=2*(1-Q(10,121)*(Y-1))/(C*vmin)
assert 0<single<no_anchor<long<1
def check(f,g,two):
    assert 0<=g and f+2*g<=1
    missed1=no_anchor+(long-no_anchor)*tail
    missed2=single+(long-single)*remote
    val=f+g*long
    if two: val+=g*missed1+(1-f-2*g)*missed2
    else: val+=(1-f-g)*missed1
    return ceil((val*U+err)*unit)
def row(a,two):
    f=Q(a,1000)
    k=next(i for i in range(1,250) if check(f,Q(i,1000),two)>=target*unit)
    g=Q(k-1,1000)
    green=check(f,g,two)
    red=check(f,g+Q(1,1000),two)
    assert 0<g and green<target*unit<red
    return dict(f=rat(f),moves=1+int(two),g=rat(g),upper=green,next_g=rat(Q(k,1000)),red=red)
rows=[row(450,False),row(450,True),row(500,True)]
data=dict(scope='R26 I2 linear marked continuum strip. Pointwise variation conditions only. No arithmetic transfer.',Y=rat(Y),L=rat(L),H=H,S=S,omega_upper=rat(om),omega_cell_max=max(b[5*H:]),remote=rat(remote),remote_grid_upper=rho[int((Y-1)*H)],tail_upper=rat(tail),tail_grid_upper=rho[int(L*H)],C=rat(C),R=rat(R),long=rat(long),no_anchor=rat(no_anchor),single=rat(single),U=rat(U),error=rat(err),unit=unit,target=rat(target),rows=rows)
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv: p.write_text(json.dumps(data,indent=2)+'\n')
assert json.loads(p.read_text())==data
print(data)
if '--red' in sys.argv: assert rows[0]['red']<unit*target, 'next transfer tolerance misses the one-move upper test'
