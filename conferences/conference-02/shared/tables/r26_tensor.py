"""Paired short-cycle interpolation. --red takes spacing 15 in the same coarse bound."""
from fractions import Fraction as Q
from math import comb,factorial,prod
from pathlib import Path
import sys,json
if not __debug__:raise RuntimeError
def rat(x):return dict(num=x.numerator,den=x.denominator)
def law(m,L):
    X=[0]+[1+L*i*i for i in range(m+1)]
    # Lagrange interpolation at zero from all positive nodes, residual normalized by w0=1.
    w=[Q(1)]+[-prod(Q(y,y-x) for y in X[1:] if y!=x) for x in X[1:]]
    assert all(((-1)**x)*a>0 for x,a in zip(X,w))
    for k in range(m+1):
        assert sum(a*comb(x,k) for x,a in zip(X,w))==0
    for i in range(1,m+1):
        assert abs(w[i+1])==abs(w[1])*Q(2*factorial(m)**2,(1+L*i*i)*factorial(m+i)*factorial(m-i))
    mass=sum(map(abs,w))
    assert abs(w[1])<=Q(L,L-2) and mass<=1+Q(L+4,L-2)
    return dict(m=m,nodes=X,mass=rat(mass),weights=list(map(rat,w)))
L=15 if '--red' in sys.argv else 17
rows=[law(i,L) for i in (0,1,2,4,8,16,32)]
A=1+Q(L+4,L-2)
root=Path(__file__).parent
if not (root/'r26_labels.json').exists():root=Path('../../shared/tables')
D=json.loads((root/'r26_labels.json').read_text())
def get(x):return Q(D[x]['num'],D[x]['den'])
margin=Q(14,100)-get('W')-get('P')-(A*A-1)*get('N')
assert margin>0 and A*A<Q(5919,1000),'squared interpolation mass ceiling fails'
print(json.dumps(dict(scope='bounded parity kernels, paired short sizes j,k with j(1+17m^2)+k(1+17r^2)=o(n)',
    L=L,one_axis=rat(A),two_axes=rat(A*A),margin=rat(margin),examples=rows),indent=2))
