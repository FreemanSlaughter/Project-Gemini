"""Replay six-cell concentration. Requires r24_middle.py and a C++17 compiler."""
from r24_middle import *
def cells():
 k=6
 for V,F,_ in shapes(k,15):
  A=list(map(sum,zip(*V)))
  K=[0]*k
  for j in range(k+1):
   for J in combinations(range(k),j):
    if 15*sum(A[i] for i in J)<7*sum(A):
     for i in J:K[i]+=(-1)**j
  b=[2*Q(sum(x*y for x,y in zip(v,K)),sum(v)) for v in V]
  if min(b)>=0: continue
  yield V,F,K

def integrals(k=6):
 for j,(V,F,K) in enumerate(cells()):
  M=Q(0)
  if j==8:
   assert K==[-2]*5+[4]
   assert all(15*sum(v[2:5])<=7*sum(v) and 15*sum(v[:4])>=8*sum(v) for v in V)
   A=list(map(sum,zip(*V)))
   def low(I):return 2*sum(A[i] for i in I)<sum(A)
   for i in range(7):
    signs={(5 in I,-sum((-1)**h for h in range(7-i) for J in combinations(set(range(6))-set(I),h) if low(I+J))) for I in combinations(range(6),i) if low(I)}
    assert signs==[{(False,0)},{(False,-2),(True,4)},{(False,2),(True,-1)},{(False,-1)},set(),set(),set()][i]
  if any(sum(a*b for a,b in zip(v,K))>0 for v in V):
   V,F=clip(V,F,lambda v:-sum(a*b for a,b in zip(v,K)))
  for T in tri(V,F,6):
   for P in bisect(T,4):
    vol=Q(det(P),prod(sum(v) for v in P)*120)
    avg=[sum(Q(x,sum(v)) for x,v in zip(col,P)) for col in zip(*P)]
    for v in P:
     x=-2*Q(sum(a*b for a,b in zip(v,K)),sum(v))
     assert x>=0
     M+=x*vol*7**6/prod(z+Q(y,sum(v)) for y,z in zip(v,avg))/6
  yield M
import subprocess,sys,tempfile,json
from pathlib import Path
assert __debug__
base=Path(__file__).resolve().parent
def triple():
 for P in subdiv([(0,1,1),(1,0,1),(1,1,0)],2):
  if all(min(v)*8>=sum(v) for v in P):
   yield Q(1,8*6*16*prod(sum(Q(v[i],sum(v)) for v in P)/3 for i in range(3)))
tri_mass=sum(triple())
assert tri_mass>Q(52,100)
with tempfile.TemporaryDirectory() as d:
 exe=Path(d)/'six'
 subprocess.run(['g++','-std=c++17','-O2',str(base/'r26_chorus_six.cpp'),'-o',str(exe)],check=True)
 pair,three=(Q(int(a),10**10) for a in subprocess.check_output([str(exe)]).split())
one=2*Q(14,8)*three*Q(11,10)**2/12
assert pair<Q(19,1000) and three<Q(272,1000) and one<Q(1,10)
charge=list(integrals())
assert len(charge)==10
assert sum(charge)>Q(18735,10**8) and charge[8]>Q(8271,10**8)
amp=Q(69 if '--red' in sys.argv else 67,10)
even=Q(37,20)
assert even>amp*three,'triple completion bound fails'
assert 2-even>amp*pair and even>amp*one
total=even*sum(charge)+amp*charge[8]
print(float(total),float(even-amp*three))
assert total>Q(9,10000)
doc=dict(tier='Exact cell integration bounds',framework='Half-level Type I, unrestricted relative cap, negative part on six-factor free cells. Red increases the amplitude to 6.9.',rationals={k:rat(v) for k,v in dict(triple_mass_lower=tri_mass,one_upper=one,pair_upper=pair,three_upper=three,amplitude=amp,charge_lower=total,**{'cell'+str(i):x for i,x in enumerate(charge)}).items()})
p=base/'r26_chorus_six.json'
if '--generate' in sys.argv:p.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(p.read_text())==doc
