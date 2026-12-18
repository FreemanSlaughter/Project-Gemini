"""CB26 032-034. Keep the last coordinate and every pair low. --red forgets them."""
from pathlib import Path
from fractions import Fraction as Q
from math import isqrt
import json,sys
assert __debug__
root=Path(__file__).resolve().parent
if not (root/'cb26_visible.json').exists():root=Path('../../shared/tables').resolve()
data=json.loads((root/'cb26_visible.json').read_text())
def read(k):return Q(data[k]['num'],data[k]['den'])
def rat(x):return dict(num=x.numerator,den=x.denominator)
def sq(x):return Q(isqrt(x.numerator*10**24//x.denominator)+1,10**12)
def upper(k):
 # After cancelling the last factor by symmetry, bins [i/m,(i+1)/m].
 # Group by sum and maximum of the retained lower endpoints.
 tab={(0,0):1}
 for j in range(k-1):
  tmp={}
  for (s,h),v in tab.items():
   for i in range(m,5*m):
    if h+i>=7*m:break
    p=s+i,max(h,i)
    tmp[p]=tmp.get(p,0)+v*((B+i-1)//i)
  tab=tmp
 costs=[]
 for g in range(8*m,13*m):
  total=0
  for (s,h),v in tab.items():
   if k==4 and s>=7*m and s+3<=8*m:continue
   if s+5*m+k-1<=g or s+m>=g+1:continue
   if g-s-(k-1)+h>=7*m:continue
   total+=v
  costs.append(total)
 return Q(max(costs),B**(k-1)*(2 if k==3 else 6))
B=10**10
m=40
u,v=upper(3),upper(4)
x=sq(read('D')*v)+sq(read('E')*read('b')*u)
print(float(u),float(v),float(x))
doc=dict(scope='Same D, E, split allowance and five cells as cb26_visible. Continuum reciprocal measure.',mesh=m,p3=rat(u),p4=rat(v),price=rat(x))
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(p.read_text())==doc
assert (read('cost') if '--red' in sys.argv else x)<Q(25259,10**6),'forgetting the leftover restrictions misses .025259'
