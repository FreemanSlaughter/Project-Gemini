"""First positive breakpoint for two C floors. Assumes the earlier base price region."""
from fractions import Fraction as Q
from collections import Counter
from pathlib import Path
import json,sys,importlib.util
assert __debug__
here=Path(__file__)
doc=json.loads(here.with_suffix('.json').read_text())
def read(k):
    a,b=doc[k]['num'],doc[k]['den']
    assert type(a)==type(b)==int and b>0
    return Q(a,b)
u=read('threshold')
E=read('endpoint')
a=read('intercept')
h=read('slope')
e=Q(4959006,19609729)
m=Q(14112,58829187)
assert u==Q(2716,21098593) and E==Q(5335518,21098593)
assert a==Q(9006854,35616405) and h==Q(8548,35616405)
assert E==e+m*u==a+h*u and h>m and a<e
if '--red' in sys.argv:
    t=Q(129,1000000)
    assert e+m*t>=a+h*t,'the old slope fails at .000129'
D=doc['scale']
assert type(D)==int and D>0
Y={}
for j,v in doc['dual']:
    assert type(j)==type(v)==int and j>=0 and j not in Y and v>0
    Y[j]=v
if '--red-dual' in sys.argv:Y[min(Y)]-=1
def verify(n,module):
    spec=importlib.util.spec_from_file_location('model',here.with_name(module+'.py'))
    w=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(w)
    L=doc[str(n)]['scale']
    x=doc[str(n)]['profile']
    assert type(L)==int and L>0 and len(x)==len(w.x) and all(type(v)==int for v in x)
    assert x[0]==L*E and L%u.denominator==0
    delta=int(L*u)
    if '--red-profile' in sys.argv:delta+=1
    total=charged=j=cost=constant=0
    residual=Counter()
    for terms,c,p,k in w.rows():
        total+=1
        hit=(k in (17*n//160,19*n//160) and [(-i-1)%2 for i in terms]==[1,0,1])
        if hit:
            assert c==2 and not p and [(-i-1)//2+(-i-1)%2 for i in terms]==[k,2*n//5,3*n//5-k]
            charged+=1
        v=c*L+w.value(x,terms)
        if p:
            assert abs(v)<=x[0],('pin',terms)
        else:
            assert L+v>=delta*hit,('floor',terms)
        if n==320:continue
        for sign in ((1,-1) if p else (-1,)):
            if j in Y:
                z=Y[j]
                assert sign*v==(x[0] if p else L-delta*hit)
                for i in terms:residual[abs(i)]+=z*sign*(1 if i>0 else -1)
                residual[0]-=z*p
                constant+=z*(sign*c-int(not p))
                cost+=z*hit
            j+=1
    assert total=={160:494441,320:3796361}[n] and charged==2
    if n==160:
        assert j==740381 and max(Y)<j and len(Y)==662
        assert residual.pop(0)==-D and not any(residual.values()),'dual fails to cancel'
        assert Q(constant,D)==a and Q(cost,D)==h
    print('grid',n,'tests',total,'two C floors tight or satisfied')
verify(160,'r31_chorus_prices')
verify(320,'r32_chorus_weights')
print('PASS breakpoint',u,'error',E,'next lower slope',h)
