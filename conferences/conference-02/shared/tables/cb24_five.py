"""Exact coefficients for the smoothed linear mark and a pair of signed boundary examples."""
from fractions import Fraction as F
from math import comb,factorial
from itertools import product
from pathlib import Path
import json,sys
def rat(v):return dict(num=v.numerator,den=v.denominator)
a=F(7,15)
h=F(1,160)
eta=F(3,320)
assert a+5*h==F(239,480)<F(1,2)
def bump(x):
    u=(x-a)/h
    return 1-sum((-1)**j*comb(5,j)*max(u-j,0)**5 for j in range(6))/120
def diff(x,v):
    return sum((-1)**sum(b)*bump(x+sum(i*y for i,y in zip(b,v))) for b in product([0,1],repeat=len(v)))
def D(j):return 2**(j-1)/h**j
for j in range(1,6):
    for v in product([h/4,h*2],repeat=j):
        for i in range(-12,21):
            z=diff(a+i*h/4,v)
            b=D(j)
            for r in v:b*=r
            assert abs(z)<=b
assert bump(a)==1 and bump(a+5*h)==0
v=[h/4,h/2]
test=[diff(a+i*h,v) for i in (1,3)]
assert test[0]<0<test[1]
# Cost, including signed cap three, using measure <= 2/(mass * r^2) for the remaining factors.
cost=[6*D(j)*eta**(j-1)/((1-j*eta)*factorial(j-1)*eta**2) for j in range(1,5)]
cost.append(6*D(5)*eta**2/(12*(1-5*eta)))
total=sum(cost)
print(total,float(total),test)
assert 220000000<total<230000000
delta=F(1,10**11)
left=F(88181,100000)-F(86,100)-total*delta
assert left>F(19,1000)
assert F(88181,100000)-F(86,100)-total*10*delta<0
data=dict(eta=rat(eta),h=rat(h),cost=list(map(rat,cost)),total=rat(total),delta=rat(delta),left=rat(left),two_differences=list(map(rat,test)))
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:path.write_text(json.dumps(data,indent=2)+'\n')
assert json.loads(path.read_text())==data
