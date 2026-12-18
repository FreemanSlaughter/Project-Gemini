"""Cell 10. Affine certificates for arbitrary nonnegative deficit budgets."""
from fractions import Fraction as Q
import json,sys
from pathlib import Path
from math import comb
if not __debug__: raise RuntimeError
def rat(x):return dict(num=x.numerator,den=x.denominator)
def counts(h,U,V):
    return [(30*h+24*U-33*V)/100,(60*h-12*U+24*V)/100,(10*h-12*U+9*V)/100]
def gap(h,U,V):return (20*h+6*U-7*V)/50
rows=[]
for k in range(4):
    A,B,D=5*Q(k,3),10*Q(comb(k,2),3),10*Q(comb(k,3))
    U,V,h=-A+2*B-3*D,-2*A+3*B-3*D,Q(k>0)
    assert counts(h,U,V)==[int(k==i) for i in range(1,4)]
    assert gap(h,U,V)==h-A/5
    assert 1+2*A+4*B-8*D==1+10*h+2*U+V
    rows.append(list(map(rat,[A,B,D,U,V,h])))
a,b,c,d=Q(5,6),Q(3,4),Q(10,11),Q(8,11)
M=Q(10,3)
assert a+b*M==c+d*M==M and 0<b*d<1
assert 60-12*M>0
assert 2+2*gap(0,Q(1),0)>0 and 1+2*gap(0,0,Q(1))>0
gates=[]
for U,V in [(Q(0),Q(0)),(a,Q(0)),(Q(0),c),(M,M)]:
    p=counts(Q(1),U,V)
    assert sum(p)==1 and min(p)>=0
    g=gap(Q(1),U,V)
    assert 0<=g<=1
    gates.append(list(map(rat,[U,V,*p,g,9+2*U+V+2*g])))
assert gates[-1][-1]==rat(Q(59,3))
if '--red' in sys.argv:assert min(counts(Q(1),M,Q(0)))>=0,'independent unclipped deficits force negative triple mass'
doc=dict(basis_ABDUVh=rows,vertices_UV123gapPrice=gates)
path=Path(__file__).with_suffix('.json')
if '--make' in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(path.read_text())==doc
print('PASS',gates[-1][-1])
