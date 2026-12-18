"""Exact bounds for the deleted-unit transfer. No LP."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import sys,json
def rat(x):
 x=Q(x)
 return dict(num=x.numerator,den=x.denominator)
assert __debug__
loglo=sum(Q(1,4**i*(2*i+1)) for i in range(3))
assert loglo==Q(263,240)>Q(109,100)
u=Q(651,1000)
c=Q(1,100)
loss=(1+u*c)**2/(1-2*u*c*c-4*c)
gain=Q(39,40)*Q(109,100)
assert loss<gain and Q(3,2)*u<Q(1999,1000)*(Q(1,2)-c)
def disc(c):
 e=Q(122,10000)
 rate=Q(193,10000)
 B=2*(c-e)+rate
 C=2*e*c-rate*(Q(1,2)-e-c)
 assert 0<B/4<c
 return B**2+8*C
good=disc(Q(1,10))
bad=disc(Q(11,100))
assert good<0<bad
assert Q(3,2)*Q(12,1000)*Q(109,100)>Q(193,10000)
assert Q(3,2)*Q(122,10000)<Q(45,1000)*Q(412,1000)
ref=json.loads(Path(__file__).with_name('r26_giant.json').read_text())
xi=Q(8119258550,10**12);margin=Q(737206463,10**12)
assert ref['Xi']==rat(xi) and ref['margin']==rat(margin)
gap=margin-Q(9,100)*xi
assert gap>0
# Beta reciprocal weights and coefficient bound on finite loss and gain examples.
rows=[]
for n,t,h in [(120,4,16),(120,10,20),(120,18,7),(120,0,12)]:
 m=n-t
 def w(j):return Q(comb(n,j),comb(m,j))
 def H(q):return sum((-1)**h*(-2)**j*comb(q,j)*w(j) for j in range(h+1))
 assert all(H(q)>=-w(2*h) for q in range(h+1))
 assert all(H(q)*q>=2**h*comb(q,h)*(q-h) for q in range(h+1,m+1))
 rows.append(dict(n=n,t=t,h=h,loss=rat(w(2*h)),gain=rat(H(3*h//2))))
if '--red' in sys.argv:assert bad<0,'89% fails this envelope'
if '--red-price' in sys.argv:assert margin>Q(91,1000)*xi,'singleton deficit .091 spends the margin'
doc=dict(loglo=rat(loglo),small_loss=rat(loss),small_gain=rat(gain),discriminant=rat(good),
 red_discriminant=rat(bad),Xi=rat(xi),margin=rat(margin),gap=rat(gap),rows=rows)
path=Path(__file__).with_suffix('.json')
if '--make' in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
assert doc==json.loads(path.read_text())
print('PASS',loss,gain,good,bad,gap)
