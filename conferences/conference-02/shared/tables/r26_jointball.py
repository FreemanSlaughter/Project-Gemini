"""Two sampled Walsh balls. Exact moment gates and scalar thresholds."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import json, sys
assert __debug__
def rat(x):
    return dict(num=x.numerator,den=x.denominator)

def test(n,h):
    # Kill order h-1 even with a linear factor, so take degree h.
    m=(n-h-1+int('--red-moment' in sys.argv))//2
    H=sum(comb(n,i) for i in range(m+1))
    def w(t):
        z=sum((-1)**j*comb(t,j)*comb(n-t,i-j) for i in range(m+1) for j in range(i+1))
        return Q(comb(n,t)*z*z,2**n*H)
    p=list(map(w,range(n+1)))
    assert sum(p)==1 and p[0]==Q(H,2**n)
    mean=sum(t*x for t,x in enumerate(p))
    assert mean==Q((n-m)*comb(n,m),2*H)
    for i in range(h):
        for f in [lambda t:1,lambda t:t]:
            val=sum((-1)**t*comb(t,i)*f(t)*x for t,x in enumerate(p))
            assert val==0,(n,h,i,val,'lost signed moment')
    return dict(n=n,h=h,origin=rat(p[0]),mean=rat(mean))

a=Q(1,5)
b=Q(1,4) if '--red' in sys.argv else Q(6,25)
atom=(1-Q(4,5)*a)*(1-Q(4,5)*b)/4
surplus=atom*Q(591,100)-1
assert surplus>0,('product atom insufficient',atom,surplus)
assert a*a/60==Q(1,1500)
power=(6*b)**4/3840
assert Q(18,100)**4<power<Q(19,100)**4
assert atom==Q(2121,12500)
cases=[test(n,h) for n in range(2,19) for h in range(1,n)]
data=dict(model='Odd permutation parity kernel, joint multiplicity plus distinct short marks',origin=rat(atom),surplus=rat(surplus),rate_fourth=rat(power),examples=cases)
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:path.write_text(json.dumps(data,indent=1)+'\n')
assert json.loads(path.read_text())==data
print('PASS',len(cases),'atom',atom,'margin',surplus,'rate fourth',power)
