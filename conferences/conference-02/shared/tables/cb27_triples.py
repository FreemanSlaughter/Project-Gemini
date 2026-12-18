"""Cell 10. Upper price after adjoining the sixth position to triples or pairs."""
from r24_middle import Q,shapes
from math import comb
from itertools import combinations
from pathlib import Path
import json,sys
assert __debug__
def rat(x):return dict(num=x.numerator,den=x.denominator)
V=list(shapes(6,15))[10][0]
A=list(map(sum,zip(*V)))
L=[s for s in range(64) if 15*sum(x for i,x in enumerate(A) if s>>i&1)<7*sum(A)]
assert L==[s for s in range(64) if s.bit_count()<=(2 if s&32 else 3)]
maximal=[s for s in L if not any(t!=s and t&s==s for t in L)]
unions={s|t for s,t in combinations(maximal,2) if s|t!=63}
assert 31 in unions and all(s|32 in unions for s in maximal if s<32)
rows=[]
for j in range(6):
 p,q,r=[Q(comb(j,i),comb(5,i)) for i in (1,2,3)]
 base=1-10*p+40*q-80*r
 prices=[]
 for h in (1,2,3):
  touch=1-Q(comb(5-j,h),comb(5,h))
  price=base+20*p-2*touch
  # Attain with a uniform j-subset on the five. For each h-set, flag
  # the sixth position iff that h-set meets the j-subset.
  for i in range(1,6):
   assert sum(i in T for T in combinations(range(1,6),h))==comb(4,h-1)
  for hits in range(h+1):
   val=Q(20*hits,h)-2
   assert max(0,val)==val*(hits>0)
  prices.append(rat(price))
 rows.append(dict(j=j,base=rat(base),prices=prices))
def value(v):return Q(v['num'],v['den'])
maxima=[max(value(r['prices'][i]) for r in rows) for i in range(3)]
assert maxima==[Q(49,5),Q(46,5),9]
# All six: uniform three negatives among first five, sixth always negative.
witnesses=[s|32 for s in range(32) if s.bit_count()==3]
assert all(sum((-2)**t.bit_count() for t in L if t&s==t)==9 for s in witnesses)
if '--red' in sys.argv:assert maxima[1]<=9,'adjoining the sixth only to pairs leaves 46/5'
doc=dict(centroid=A,low_masks=L,proper_unions=sorted(unions),rows=rows,maxima=list(map(rat,maxima)),joint=witnesses)
path=Path(__file__).with_suffix('.json')
if '--make' in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
assert doc==json.loads(path.read_text())
print('PASS',A,len(unions),maxima)
