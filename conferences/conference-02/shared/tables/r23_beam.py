"""Exact sign at the old tuple/profile. No lower estimate for the relative mass of the box."""
from pathlib import Path
from fractions import Fraction as Q
import json,sys
assert __debug__
here=Path(__file__).resolve().parent
src=here/'r22_rime_p8a_r2_records.json'
if not src.exists():src=here/'../../../shared/tables'/src.name
row=json.loads(src.read_text())['records']['p8a_r2_h2']
k=row['k']
profile=row['trial']
c=Q(profile['c'])
psi=[Q(a,b) for a,b in zip(profile['h_num'],profile['h_den'])]
rho=Q(row['rho_num'],row['rho_den'])
delta=Q(row['delta_num'],row['delta_den'])
assert k==2680 and row['m']==2 and len(psi)==32 and min(psi)>Q(33,100) and max(psi)<=1
assert 280*(rho-Q(1,4))+80*delta<3
a,b,e,l=map(Q,['.285','.295','.02','.06'])
s=3*b+e
K=(Q(1,4)+delta/2)/rho
assert Q(profile['T'])>b>a>l>e>0
assert a>delta/rho and 4*a>K
assert max(3*b,2*b+e+2*l)<K and 2*b+e+l<1
assert s<1 and rho*(1+s)<Q(1,2) and 2*rho*s<Q(1,2)
assert 1+l*(k-1)/c>2**10 and 2*(Q(1,3)+Q(1,81))>Q(69,100)
p=2*rho*3*a*Q(69,10)*Q(33,100)
gain=lambda z:z*(p-2*z)
g,r=Q(1,2),Q(13,25)
assert gain(g)>0>gain(r)
d=dict(rho=rho,cap=K,box_lo=a,box_hi=b,rest=e,slider=l,mixed=rho*(1+s),self=2*rho*s,linear=p,amplitude=g,margin=gain(g),red_amplitude=r,red_margin=gain(r))
out=dict(tier="Exact rational arithmetic",framework="Paper 02 D2 k=2680 fixed step trial, local m=2 surplus per unit tail squared norm",note="Red amplitude fails the same conservative lower bound only.",rationals={k:dict(num=v.numerator,den=v.denominator) for k,v in d.items()})
target=here/'r23_beam.json'
if '--write' in sys.argv:target.write_text(json.dumps(out,indent=2)+'\n')
assert json.loads(target.read_text())==out
print(d)
