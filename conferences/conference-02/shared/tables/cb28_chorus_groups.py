"""Exact rational gates for fixed signs. Analytic estimates are in the companion note."""
from fractions import Fraction as Q
from pathlib import Path
import json,sys
if not __debug__:raise RuntimeError("assertions required")
def frac(t):
 t=Q(t)
 return dict(num=t.numerator,den=t.denominator)
# 3 < pi < 4, sqrt(2)>7/5. d carries the factor 16/pi^2.
assert Q(7,5)**2<2 and 16*7<14*9
# Worst case L>=256, positive odd f<=L/8. Triangle bound on centering.
assert (1-Q(1,64))**16>=Q(3,4)
center=14*(16+2)*24*Q(4,3)
raw=14+center
assert center==8064 and raw==8078
D=256
# 4 cos(t+h)-2 cos(t+2h)-2 cos t bounded by 2h^2.
good=(Q(2,5)-Q(2+center,D*D))*(1-Q(16,D*D))
assert good>Q(1,4)
K=32000 if '--red' in sys.argv else 32768
assert Q(K,4)>raw,'lost compensation for the last bad scale'
H=2**(21 if '--red-bump' in sys.argv else 22)
wmin=Q(15,16)**16
assert wmin>Q(1,4)
outer=Q(H*7,10*64)
inner=outer/4
assert min(inner,outer)>raw,'dyadic endpoint bump too small for the stated bound'
# For D=2^(m+8), dyadic intervals [T/8,T/4] meet consecutively.
intervals=[]
for m in [1,3,8,13]:
 k=m+8
 top=2**k
 I=[(Q(top,8*2**l),Q(top,4*2**l)) for l in range(k+1)]
 assert I[0][0]==Q(top,8) and I[-1][0]<=1
 assert all(a[0]==b[1] for a,b in zip(I,I[1:]))
 intervals.append(dict(m=m,D=top,count=len(I),lowest=frac(I[-1][0])))
# The dyadic endpoint tail after marking has ratio 2^(-11) beyond A.
doc=dict(center=frac(center),raw=frac(raw),good=frac(good),K=K,H=H,
         wmin=frac(wmin),inner=frac(inner),outer=frac(outer),
         margin=frac(Q(K,4)-raw),intervals=intervals,
         prefix_geometric=frac(Q(8,7)),tail_geometric=frac(1/(1-Q(1,2**11))))
p=Path(__file__).with_suffix('.json')
if '--emit' in sys.argv:p.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(p.read_text())==doc
print('PASS good',good,'K margin',Q(K,4)-raw,'inner margin',inner-raw)
