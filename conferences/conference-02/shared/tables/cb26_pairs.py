"""Pair residual after fitting the singleton term. --red reverts to CB26 016."""
from pathlib import Path
import json,sys
from fractions import Fraction as Q
from itertools import combinations
from math import factorial,isqrt
assert __debug__
root=Path(__file__).resolve().parent
if not (root/'r26_defect.json').exists():root=Path('../../shared/tables').resolve()
D=dict(json.loads((root/'r26_defect.json').read_text())['rows']['6'])
tab=json.loads((root/'cb26_routes.json').read_text())
def rat(x):return dict(num=x.numerator,den=x.denominator)
def sqrtup(x):return Q(isqrt(x.numerator*10**24//x.denominator)+1,10**12)
def p(m):return Q(9,5)**(m-1)/factorial(m-1)
def check(revert):
 rows=[];o=m=Q(0)
 for row in tab['solved']:
  i=row['cell']; T=[set(t) for t in row['high_triples']]
  P=list(combinations(range(6),2))
  w={b:Q(a['num'],a['den']) for a,b in zip(row['weights'],P)}
  if i==10 and not revert:w={b:(Q(1,8) if b[1]<5 else Q(7,16)) for b in P}
  assert all(sum(w[b] for b in P if set(b)<=t)==1 for t in T)
  # In c-basis, the remaining original pair coefficient
  # is 1 minus total weight of disjoint merges.
  original=[1-sum(w[b] for b in P if not set(b)&set(a)) for a in P]
  fused=[-w[b] for b in P for j in range(6) if j not in b and set(b)|{j} not in T]
  u=sum(x*x for x in original)
  v=sum(x*x for x in fused)
  o+=D[i]*u/10**12;m+=D[i]*v/10**12
  slope=25-10*sum(w.values())
  assert slope<=-Q(25,3) and slope==sum(original)+sum(fused)
  rows.append(dict(cell=i,slope=rat(slope),original=rat(u),fused=rat(v)))
 c=sqrtup(o*p(4))+sqrtup(m*p(3)*2*Q(9,5))
 return dict(rows=rows,original=rat(o),fused=rat(m),cost=rat(c)),c
a,b=check(False)
c,d=check(True)
assert sum(Q(9,5)**j/factorial(j) for j in range(7))>6
assert b<Q(44614,10**6)<d
doc=dict(scope='Continuum pair error coefficient, five rank-three cells, free scalar intercept fitted in W-mean. Uses r26_defect stored W squared bounds.',bins=a,routes=c)
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(doc,indent=1)+'\n')
assert doc==json.loads(p.read_text())
print(b,d)
if '--red' in sys.argv:assert d<Q(44614,10**6),'016 misses the .044614 upper test'
