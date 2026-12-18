"""Exact coefficient check at B=2 for the enlarged simplex adjoint."""
from fractions import Fraction as F
from math import factorial as fact
import sys, json

def rat(x):
    return dict(num=str(x.numerator), den=str(x.denominator))

# Symmetric Bernstein polynomial of total degree 5 on the triangle.
v=[467,247,201,161,137,114,78,89,88,46,53,52]
n=5
h=dict(zip([(i,j) for i in range(n+1) for j in range(i,n+1-i)],v,strict=True))
def H(i,j):
    return h.get((min(i,j),max(i,j)),0)
def row(i):
    return sum(H(i,j) for j in range(n+1))
assert min(v)>0
rows=[row(i) for i in range(n+2)]
assert rows == [1327,548,395,301,183,114,0]
c=F(19,20)
gates=[]
for i in range(7):
    for j in range(i,7-i):
        t=i*H(i-1,j)+j*H(i,j-1)
        d=t+(6-i-j)*H(i,j)
        charge=row(i)+row(j)-t
        margin=c*d-charge
        assert margin>0
        gates.append(dict(i=i,j=j,D=d,A=charge,margin_times_120=int(20*margin)))
assert min(z['margin_times_120'] for z in gates)==61

# Independent integral expansion in power basis of slack x=1-s.
def beta(m,k):
    return F(fact(k),fact(m+k))
def trial(a,b):
    squares=[a*a,2*a*b,b*b]
    norm=sum(v*beta(3,k) for k,v in enumerate(squares))
    r=sum(v*(beta(3,k)-beta(3,k+1)) for k,v in enumerate(squares))
    j=sum(v*beta(2,k+2) for k,v in enumerate([a*a,a*b,F(b*b,4)]))
    return norm,r,j,(3*j-r)/norm

norm,r,j,lower=trial(1,8)
assert (norm*120,r*120,j*120)==(228,127,122)
assert lower==F(239,228)
control=trial(0,8)[-1]
assert control==1
if "--red" in sys.argv:
    assert control>1, "untilted trial only touches 1"
print(json.dumps(dict(c=rat(c),coeffs=v,rows=rows,gates=gates,
                      d4={k:rat(val) for k,val in dict(I=norm,R=r,J_each=j,
                          lower=lower,red=control).items()}),indent=2))
