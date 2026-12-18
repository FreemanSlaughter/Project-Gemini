"""Ordered graph certificate for span 82. Standard library, no floating point."""
import json, sys
from fractions import Fraction as F
if not __debug__: raise RuntimeError("enable assertions")
def rat(x):return dict(num=str(x.numerator),den=str(x.denominator))
def upper(x):
    assert x>=1
    if x>2:return upper(F(2))+upper(x/2)
    z=(x-1)/(x+1)
    return sum(2*z**j/j for j in range(1,26,2))+2*z**27/(27*(1-z*z))
a,b=F(1,5000),F(74,100)
d=19
M,C=F(3109,1000),F(242,100)
assert 19*upper(F(19))/18<M
assert 18*upper(F(25))/24<C and 7*upper(F(25))/24<1
A=1+d*a+b
assert A<2
h=[0,38,54,64,73,80,87,94,104]
rows=[]
T=0
for j in range(1,9):
    r=F(j,10)
    I=b*upper((a+b*(1-r))/(a*r))/(a+b)**2+(1/r-1)/(a+b)
    assert h[j]>h[j-1] and I*h[j]<1000
    rows.append(dict(r=rat(r),I_upper=rat(I),rebate=rat(F(h[j],1000))))
    T+=r*F(h[j]-h[j-1],1000)
B=A*M-b-F(h[-1],1000)*(M-1)+C*T
peak=A+B*B/(4*b*M)
assert peak<F(399,100)
primes=[2,3,5,7,11,13,17,19,23,29,31,37,41]
def visit(t,i=0):
    if len(t)<21:return 0
    if i==len(primes) or primes[i]>len(t):return 1
    p=primes[i]
    if len({x%p for x in t})<p:return visit(t,i+1)
    return sum(visit([x for x in t if x%p!=r],i+1) for r in range(1,p))
assert visit(list(range(83)))==0
red=[0,2,8,12,14,18,24,30,32,38,42,44,50,54,60,68,72,74,78,80,84]
assert len(set(red))==21 and all(len({x%p for x in red})<p for p in primes)
if '--red' in sys.argv: assert len(red)-1<=d, '20 later neighbors at 84'
print(json.dumps(dict(rows=rows,red84=red,rationals={k:rat(x) for k,x in
      dict(a=a,b=b,M=M,C=C,A=A,T=T,B=B,peak=peak,pair=4*A).items()}),indent=2))
