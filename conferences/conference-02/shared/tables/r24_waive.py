"""R24 I2 034 on the four-bin certificate. Requires r24_fourbin.json.
Run r24_fourbin.py for the underlying directed reference integral.
"""
import sys,json,hashlib
from pathlib import Path
from math import comb,prod
from fractions import Fraction as Q
from itertools import combinations_with_replacement as words,product
assert __debug__
f=Path(__file__).with_name('r24_fourbin.json')
assert hashlib.sha256(f.read_bytes()).hexdigest()=='c7bb8a0af4ca3cb322db84861b1634e722bc4b6c2263da463efeac4efbe5af90'
d=json.loads(f.read_text())
c=d['coefficients']
j=list(c).index('AAD')+1
assert c['AAD']==-1 and d['terms_scaled'][j]==-d['bounds_scaled']['AAD'][1]
c['AAD']=0
lower=(2400,3495,3728,5592)
upper=lower[1:]+(11184,)
def dot(v,u):return sum(a*b for a,b in zip(v,u))
def label(v):return ''.join(a*i for a,i in zip('ABCD',v))
rows=[]
for k in range(2,10):
    scores=[]
    for z in [0,1]:
        for w in words('ABCD',k-z):
            v=[w.count(a) for a in 'ABCD']
            if dot(v,lower)>=(2-z)*11184 or (not z and dot(v,upper)<=22368):continue
            s=24 if k%2 else 8
            for x in product(*(range(a+1) for a in v)):
                if not sum(x) or dot(x,lower)>=11184:continue
                y=[a-b for a,b in zip(v,x)]
                m=prod(comb(a,b) for a,b in zip(v,x))
                if z or dot(x,upper)<=11184 or dot(y,lower)>=11184:s+=2*m*c[label(x)]
                elif dot(y,upper)>11184:s+=m*max(c[label(x)],c[label(y)])
            assert s%2==0
            if not z and label(v)=='AACDD':assert s==4
            else:assert s<=0
            scores.append(s//2)
    rows.append([k,len(scores),max(scores)])
assert max(x[-1] for x in rows)==2
a=Q(33,200)
def g(u):return 1/((1+u)*(1+2*u)**2)
# Secants at 0,a/2,a against v^2(1-v), v=u/a.
T=Q(8,3)*a**4*(7+50*g(a/2)+23*g(a))/960
raw=Q(sum(d['terms_scaled'])-d['terms_scaled'][j],12*d['scale'])
fee=Q(2,12)*Q(16,3)*Q(3,4)*T
net=raw-fee
def rat(x):return dict(num=x.numerator,den=x.denominator)
doc=dict(shapes=rows,unpaid='AACDD',raw=rat(raw),triangle=rat(T),fee=rat(fee),
         net=rat(net),with_allowance=rat(net-Q(1,1000)),red=rat(Q(10101,10**7)))
print(doc)
assert net>Q(101,10**5) and net<Q(10101,10**7)
if '--red' in sys.argv:assert net>Q(10101,10**7)
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(p.read_text())==doc
