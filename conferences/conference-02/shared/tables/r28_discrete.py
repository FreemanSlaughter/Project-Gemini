"""Final gate. Run source replays named below before using this result."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
assert __debug__
def rat(x):return dict(num=x.numerator,den=x.denominator)
def q(d):return F(d['num'],d['den'])
base=Path(__file__).resolve()
def read(name):return json.loads(base.with_name('r28_'+name+'.json').read_text())
unit=10**8
a=read('band')
b=read('samples')
assert a['freq']==b['N']==180 and b['K']==71 and b['U']==3000
assert set(map(int,a['charges']))=={7,9,11,13}
assert set(map(int,b['prices']))==set(range(7,72,2))
assert sum(map(q,a['charges'].values()))==q(a['total'])==F(559163021,unit)
assert sum(map(q,b['prices'].values()))+q(b['omitted'])==q(b['total'])<F(175450632,unit)
x=q(read('laplace')['3000']['x'])
assert x>0 and x**500>=F(1,2400)**363
root=F(14142,10000)
assert root**2<2
far=F(421,20)/(4*root)*F(12001,12000)**3*F(96,10)*x*(F(500,363)+F(36,25))
assert far<F(35389779,unit)
B=F(559163021+175450632+35389779,unit)
assert B==F(770003432,unit)
c3=F(6906942,10**6)
c5=F(2078156,10**6)
assert q(read('third')['upper'])<c3 and q(read('c5')['upper'])<c5
s=read('signed')
e=F(27768018,10**6)
E=e+F(1,10**6)
r=F(1414213562373,10**12)
assert r*r<2<(r+F(1,10**12))**2
def atan(x):
    a=sum(F((-1)**i,(2*i+1)*x**(2*i+1)) for i in range(24))
    return a,a+F(1,49*x**49)
l1,h1=atan(5)
l2,h2=atan(239)
assert e<25*(16*l1-4*h2)/(2*(r+F(1,10**12)))<25*(16*h1-4*l2)/(2*r)<E
S=F(674578,10**6)
assert E-17*r-q(s['3'][0])-q(s['5'][0])<S
C=c3+c5+(B+S)/2
ratio=e/C
assert ratio==F(347100225,164655052)>F(21080447,10**7)
if '--red' in sys.argv:assert ratio>F(210805,100000),'2.10805 exceeds this certificate'
doc=dict(c=[19,-21,4,-2],u=3000,far=rat(far),absolute_tail=rat(B),
         signed_tail_upper=rat(S),positive_charge=rat(C),numerator=rat(e),ratio=rat(ratio),
         at_two=rat(e-2*C),prime_floor_at_two=rat((e-2*C)/(17*(r+F(1,10**12)))))
path=base.with_suffix('.json')
if '--write' in sys.argv:path.write_text(json.dumps(doc,indent=1)+'\n')
assert doc==json.loads(path.read_text())
print('PASS',B,C,ratio,doc['at_two'],doc['prime_floor_at_two'])
