"""Zero-node extrapolation and third-rate residual. Exact arithmetic only."""
from fractions import Fraction as Q
from math import comb,prod
import json,sys
from pathlib import Path
d=6
N=130 if '--red' in sys.argv else 136
K=comb(2*d,d)
q=Q(3,2)
nodes=range(1,d+1)
L=[Q(2*(-1)**(j+1)*comb(2*d,d-j),K) for j in nodes]
assert L==[prod(Q(i*i,i*i-j*j) for i in nodes if i!=j) for j in nodes]
assert sum(L)==1 and all(sum(w*j**(2*i) for j,w in zip(nodes,L))==0 for i in range(1,d))
A=[w*(q**j-q**(-j))/(2*j) for j,w in zip(nodes,L)]
assert 0<sum(A)<Q(41,100)
W=[a/sum(A) for a in A]
assert sum(W)==1
C=sum(w*(q**j+q**(-j))/2 for j,w in zip(nodes,L))
assert C==1-Q(1,K*6**d)
tail=1170*10**12*Q(N,106)**2*q**(-N)
margin=C-tail-(1-Q(3,10**8))
if margin<=0:raise SystemExit('FAIL residual margin')
assert 2*q**(-2)*(1+Q(2,N))**2<1
def rat(x):return dict(num=x.numerator,den=x.denominator)
data=dict(N=N,d=d,weights=list(map(rat,W)),normalizer_times_a=rat(sum(A)),mean_lower=rat(C),tail=rat(tail),margin=rat(margin),variation=rat(sum(map(abs,W))))
p=Path(__file__).with_suffix('.json')
if '--write' in sys.argv:p.write_text(json.dumps(data,indent=2)+'\n')
if data!=json.loads(p.read_text()):raise SystemExit('mismatch')
print('PASS',W,sum(map(abs,W)),C)
