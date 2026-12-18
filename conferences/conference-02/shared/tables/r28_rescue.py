"""Conditional tail gate. This does not verify the U76 high-length bound."""
from fractions import Fraction as F
import json,sys
from pathlib import Path
from math import isqrt
assert __debug__
here=Path(__file__).resolve()
def read(name):return json.loads(here.with_name('r28_'+name+'.json').read_text())
def rat(x):return dict(num=x.numerator,den=x.denominator)
def load(q):return F(q['num'],q['den'])
u=10**6
def atan(x):
    l=sum(F((-1)**i,(2*i+1)*x**(2*i+1)) for i in range(16))
    return l,l+F(1,33*x**33)
a,b=atan(5)
d,e=atan(239)
s=F(isqrt(2*10**40),10**20)
t=s+F(1,10**20)
assert F(27768018,u)<25*(16*a-4*e)/(2*t)<25*(16*b-4*d)/(2*s)<F(27768019,u)
assert 17*s>F(24041630,u)
signed=read('signed')
assert load(signed['3'][0])>F(6422300,u) and load(signed['5'][0])>-F(3370489,u)
assert load(read('third')['upper'])<F(6906942,u)
assert load(read('c5')['upper'])<F(2078156,u)
tail=[3940506,2082409,944731,778766,1,408026]
B=sum(tail)
S=27768019-24041630-6422300+3370489
bar=27768018-2*(6906942+2078156)-S
C=F(2*(6906942+2078156)+B+S,2*u)
M=F(27768018,u)/C
assert bar==9123244 and M>F(20723,10000)
if '--red' in sys.argv:assert M>F(20724,10000),'2.0724 exceeds conditional ratio'
doc=dict(external='U76 absolute contribution at odd lengths 7 up. Numerical hypothesis only.',
    tail_rows=[rat(F(x,u)) for x in tail],B=rat(F(B,u)),signed_tail_upper=rat(F(S,u)),
    threshold=rat(F(bar,u)),C=rat(C),conditional_M=rat(M))
path=here.with_suffix('.json')
if '--write' in sys.argv:path.write_text(json.dumps(doc,indent=1)+'\n')
assert doc==json.loads(path.read_text())
print('PASS conditional on tail',F(B,u),'ratio',M)
