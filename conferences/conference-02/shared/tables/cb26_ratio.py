"""Cauchy by high pair count and ratio. Needs shared data from cb26_routes and r26_defect."""
import json,sys
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
assert __debug__
root=Path(__file__).resolve().parent
if not (root/'r24_middle.py').exists():root=Path('../../shared/tables').resolve()
sys.path.insert(0,str(root))
from r24_middle import shapes
def rat(x):return dict(num=x.numerator,den=x.denominator)
def val(x):return Q(x['num'],x['den'])
def logs(x):
 z=(x-1)/(x+1)
 assert 0<=z<1
 a=2*sum(z**k/k for k in range(1,32,2))
 return a,a+2*z**33/(33*(1-z*z))
R=json.loads((root/'cb26_routes.json').read_text())
W=dict(json.loads((root/'r26_defect.json').read_text())['rows']['6'])
V=[v for v,_,_ in shapes(6,15)]
rows=[]
for C in R['solved']:
 i=C['cell']
 H=C['high_triples']
 for p,a in zip(R['pairs'],C['weights']):
  w=val(a)
  if not w:continue
  d=sum(set(p)<=set(t) for t in H)
  assert 1<=d<=4 and w>0
  f=[Q(x[p[1]],x[p[0]]) for x in V[i]]
  rows.append((i,p,d,w,min(f),max(f)))
 for t in H:assert sum(val(a) for p,a in zip(R['pairs'],C['weights']) if set(p)<=set(t))==1
def get(d):
 e=[r for r in rows if r[2]==d]
 x=sorted(set(z for *_,l,u in e for z in (l,u)))
 bands=[]
 for a,b in zip(x,x[1:]):
  G=[j for j,(*_,l,u) in enumerate(e) if l<=a and b<=u]
  if G:bands.append((G,logs(b/a)))
 return e,bands
multipliers= [[296, 296, 296, 296, 296, 296, 48, 48, 5119, 5119, 5119, 5119, 6545, 6545, 6545, 6545, 6545, 6545], [5205, 5205, 5205, 9646, 9646, 9646, 9646, 9646, 9646, 9646, 9646, 9646, 5205, 5205, 5205], [6213, 6213, 252, 252, 542, 542, 542, 542, 13359, 13359, 13359, 13359, 14789, 14789, 14789, 14789, 14789, 14789], [7696, 7696, 7696, 8224, 8224, 8224, 8224, 4516, 7696, 7696, 7696, 7696]]
# The top multipliers in channel 1 can occur only on cell 10.
C10=next(C for C in R['solved'] if C['cell']==10)
assert C10['high_triples']==[[a,b,5] for a,b in combinations(range(5),2)]
for v in V[10]:
 assert list(v)==sorted(v)
 assert 15*(v[2]+v[3]+v[4])<=7*sum(v)
 assert 15*(v[4]+v[5])<=7*sum(v)
assert all(w['num']>=0 for C in R['solved'] for w in C['weights'])
def U(t):return (5+2*t)/3
edge=Q(11,7)
# 9(3t(7-2U)-U^2) is concave.
for t in [Q(1),edge]:
 assert 9*(3*t*(7-2*U(t))-U(t)**2)==-40*t**2+79*t-25>0
assert U(edge)**2<3*edge**2 and 2*(edge+U(edge))==7+edge
def ceiling(x):return -(-x//1)
base=net=Q(0)
doc=dict(scope='Five successful six-cells of cb26_routes. Ordinary L2, squared prices in trillionths. W^2 bounds from r26_defect.json. See cb26_ratio.md.',rows=[])
for d in range(1,5):
 e,bands=get(d)
 m=multipliers[d-1]
 assert len(e)==len(m) and min(m)>0
 out=sum(W[i]*w**2/a for (i,p,_,w,l,u),a in zip(e,m))
 rev=sum(hi*max(m[j] for j in G) for G,(lo,hi) in bands)*(1+(d==1))
 low=sum(lo*max(m[j] for j in G) for G,(lo,hi) in bands)*(1+(d==1))
 new=rev
 if d==1:
  assert max(m)==6545
  for (i,p,_,w,l,u),a in zip(e,m):
   assert 1<=l<=u<=Q(11,3)
   if i==10:assert u<=Q(7,3) and 5 not in p
   else:assert a<=296
  new=(6545-296)*logs(Q(3))[1]+2*296*logs(Q(11,3))[1]
  assert new<low
 base+=low*out
 net+=new*out
 doc['rows'].append(dict(d=d,terms=[dict(cell=i,pair=p,multiplier=rat(a)) for (i,p,_,w,l,u),a in zip(e,m)],out=rat(out),separate=rat(rev),joint=rat(new),square_upper=rat(ceiling(new*out))))
 print(d,'old',ceiling(out*rev),'new',ceiling(out*new))
assert base>160000
total=sum(row['square_upper']['num'] for row in doc['rows'])
print('total',total)
assert 160000 < net <= total < 12520**2
if "--red" in sys.argv:assert net<400**2,".0004 squared is only 160000 trillionths"
if "--red-independent" in sys.argv:assert base<12520**2,"separate envelope misses .01252"
doc['total_upper']=rat(total)
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:path.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(path.read_text())==doc
