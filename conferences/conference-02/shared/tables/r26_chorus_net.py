"""Uncapped net K test. Run with r26_chorus_six.py, .json, .cpp, r24_middle.py and cb25_centroid.json in shared/tables/."""
from r24_middle import *
import json,sys,pathlib,tempfile,subprocess
assert __debug__
path=pathlib.Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as d:
 exe=pathlib.Path(d)/'net'
 subprocess.run(['g++','-std=c++17','-O2',str(path/'r26_chorus_net.cpp'),'-o',str(exe)],check=True)
 joint,inc,dec,four=(Q(int(x),10**10) for x in subprocess.check_output([str(exe)]).split())
 joint/=20
print(joint,inc,dec,four)
assert four<Q(52,100) and inc<Q(272,1000) and dec<Q(158,1000)
assert joint<Q(182,100)<Q(185,100)
if '--red' in sys.argv:assert Q(67,10)*inc+Q(37,20)*dec<=Q(37,20),'independent worst frozen triples exhaust budget'
single=Q(67,10)*Q(1,10)+Q(37,20)*(Q(52,100)+Q(14,8)*Q(158,1000)*Q(14,10)**2/12)
assert single<Q(173,100)
remainder=0
for k in (4,6):
 for j,(V,F,_) in enumerate(shapes(k,15)):
  A=list(map(sum,zip(*V)))
  def low(I):return 2*sum(A[i] for i in I)<sum(A)
  def coeff(I):return -sum((-1)**d for d in range(k-len(I)+1) for J in combinations(set(range(k))-set(I),d) if low(I+J))
  K=[coeff((i,)) for i in range(k)]
  assert coeff(())==0
  if k==4:
   assert all(sum(a*b for a,b in zip(v,K))>=0 for v in V)
   assert all(coeff(I)==-1 for I in combinations(range(k),2) if low(I))
   continue
  if j==6:
   assert K==[1,1,1,1,1,-1]
   assert all(15*sum(v[1:5])<=7*sum(v) and 15*v[5]<=7*sum(v) for v in V)
   assert all(sum(a*b for a,b in zip(v,K))>=0 for v in V)
   for d in range(2,6):
    assert all(5 not in I and coeff(I)==(-1)**(d+1) for I in combinations(range(k),d) if low(I))
   continue
  if all(sum(a*b for a,b in zip(v,K))<=0 for v in V):continue
  for T in tri(V,F,k):
   for P in bisect(T,2):
    vol=Q(det(P),prod(sum(v) for v in P)*120)
    H=[Q(sum(v)**k,prod(v)) for v in P]
    X=[max(0,2*Q(sum(a*b for a,b in zip(v,K)),sum(v))) for v in P]
    remainder+=vol*(sum(H)*sum(X)+sum(x*y for x,y in zip(X,H)))/42
assert remainder<Q(3,10**6)
tail=Q(sum(row[3] for row in json.loads((path/'cb25_centroid.json').read_text())['rows'] if row[0]>=8),10**12)
assert tail<Q(1,10**7)
def read(a):return Q(a['num'],a['den'])
gross=read(json.loads((path/'r26_chorus_six.json').read_text())['rationals']['charge_lower'])
net=gross-Q(37,20)*(remainder+tail)
assert gross>Q(90075,10**8) and remainder<Q(285,10**8) and tail<Q(18,10**9)
assert net>Q(895,10**6)
print(float(net),float(single),float(remainder),float(tail))
data=dict(framework='Net free-cell charge before taper. See r26_chorus_net.md. Red separates frozen triple maxima.',rationals={k:rat(v) for k,v in dict(joint=joint,inc=inc,dec=dec,four=four,single=single,remaining_six=remainder,tail=tail,gross=gross,net=net).items()})
p=path/'r26_chorus_net.json'
if '--generate' in sys.argv:p.write_text(json.dumps(data,indent=1)+'\n')
assert data==json.loads(p.read_text())
