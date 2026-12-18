"""Necessary cost of deleting a length from Paper 06 C.9.
This tests only independent cap-four positive-part pricing at the reference mean.
"""
from pathlib import Path
from fractions import Fraction as Q
from math import factorial
import sys,json
assert __debug__
base=Path(__file__).resolve()
def rat(x):return dict(num=x.numerator,den=x.denominator)
def val(d):return Q(d['num'],d['den'])
d=json.loads(base.with_name('r29_four_lengths.json').read_text())['signed_lengths']
lo={i:val(d[str(i)][0]) for i in (2,3,4)}
def atan(n):
    a=sum(Q((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(14))
    return a,a+Q(1,29*n**29)
p,q=atan(5)
r,s=atan(239)
a=Q(31415926535,10**10)
b=Q(31415926536,10**10)
assert a<16*p-4*s<16*q-4*r<b
root=Q(141421356,10**8)
E=Q(2221442,10**6)
assert root**2<2 and b/root<E
N=512
S=10**12
def H(i):
    # h(x) = sgn(1-2x) * (cos u - cos 3u). Bound from above.
    z=abs(Q(N-2*i,4*N))
    sign=1 if 2*i<=N else -1
    v=Q(0)
    for j in range(2,22,2):
        w=sign*(-1)**(j//2)*(1-3**j)*z**j/factorial(j)
        v+=w*(b if w>0 else a)**j
    v+=(1+3**22)*(z*b)**22/factorial(22)
    return -((-v*S)//1)
h=list(map(H,range(N+1)))
tot=boxes=0
for i in range(N//3+1):
    for j in range(i+1,(N-i-1)//2):
        assert i+1<=j and j+1<=N-i-j-2
        price=int(root*S)-h[i]-h[j]-h[N-i-j-2]
        if price>0:
            tot+=price*N//((i+1)*(j+1)*(N-i-j))
            boxes+=1
C=Q(tot,S)
print('boxes',boxes,'C3 lower',C)
assert C>Q(3,10)
paid={2:4*lo[2],3:4*C,4:Q(0)}
if '--red' in sys.argv:paid[3]=4*lo[3]
gaps={str(k):sum(lo[i] for i in lo if i!=k)+paid[k]-E for k in lo}
print(gaps)
assert min(gaps.values())>Q(4,100),'signed mean alone loses the comparison'
doc=dict(N=N,boxes=boxes,C3=rat(C),E=rat(E),gap={k:rat(v) for k,v in gaps.items()})
path=base.with_suffix('.json')
if '--write' in sys.argv:path.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(path.read_text())==doc
