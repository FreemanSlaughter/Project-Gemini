"""Visible size plus split incompatibility. Replay cb26_separate first."""
from pathlib import Path
from fractions import Fraction as Q
from math import isqrt
import sys,json
assert __debug__
root=Path(__file__).resolve().parent
if not (root/'cb26_ybins.json').exists():root=Path('../../shared/tables').resolve()
def rat(x):return dict(num=x.numerator,den=x.denominator)
def sq(x):return Q(1+isqrt(x.numerator*10**30//x.denominator),10**15) if x else Q(0)
def logup(r):
 z=(r-1)/(r+1)
 assert 0<z<1
 return 2*sum(z**i/i for i in range(1,16,2))+2*z**17/(17*(1-z*z))
D=json.loads((root/'cb26_ybins.json').read_text())
assert D['grid']==128 and D['scale']==2
total=Q(0)
rows=[]
for row in D['rows']:
 d,u=row['d'],row['u']
 if d not in (2,4):
  total+=Q(row['squared']['num'],row['squared']['den'])
  continue
 h=256//(u+1)-1
 assert (h+1)*(u+1)<=256 and h>=17
 a=[Q(0)]*64
 for key,v in row['mass_atto'].items():
  j=int(key)
  a[j]=sq(Q(v,10**18)*logup(Q((j+1)*(128-j),j*(127-j))))
 assert a[55]==0
 blocks=[]
 for j in range(55):
  A=a[j]; B=a[j+h] if 56<=j+h<64 else Q(0)
  if not A+B:continue
  blocks.append((j,j,A,B))
  while len(blocks)>1 and '--red' not in sys.argv:
   i,_,x,y=blocks[-2]; _,k,p,q=blocks[-1]
   if x*q>y*p:break
   blocks[-2:]=[(i,k,x+p,y+q)]
 assert sum(x for i,k,x,y in blocks)==sum(a[:55])
 assert sum(y for i,k,x,y in blocks)==sum(a[56:])
 for i,k,x,y in blocks:
  for j in range(i,k+1):
   assert sum(a[i:j+1])*y<=sum(a[max(56,i+h):j+h+1])*x
 cost=sum(sq(x*x+y*y) for i,k,x,y in blocks)**2
 rows.append(dict(d=d,u=u,h=h,blocks=[[i,k] for i,k,x,y in blocks],price=rat(cost)))
 total+=cost
print(float(total),float(total)**.5)
assert total<Q(7558,10**6)**2, "without pooling the .007558 bound fails"
doc=dict(scope='cb26_ybins, d=1,3 unchanged. Split bins as in cb26_separate.',groups=rows,total=rat(total))
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:path.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(path.read_text())==doc
