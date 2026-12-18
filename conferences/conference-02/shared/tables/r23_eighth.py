"""Signed grid score. Replay using python3 -I r23_eighth.py r23_eighth.json."""
import sys,json
from pathlib import Path
from fractions import Fraction as Q
assert __debug__
def rat(x):return {'num':str(x.numerator),'den':str(x.denominator)}
def ceil(a,b):return (a+b-1)//b
d=8192
h=12*d
m=5*d
U=10**13
# Upper bounds for log((k-h)/h), k>=2h, by integration of 1/v.
L=[0]*(40*d+1)
for k in range(2*h+1,40*d+1):
    L[k]=L[k-1]+ceil(U,k-1-h)
base=sum(ceil(L[k],k-1) for k in range(2*h+1,28*d+1))
mark=sum(ceil(4*m*L[35*d-j],(m+j)*(7*m-j)) for j in range(7*d))
C=Q(ceil((base+mark)*10**9,U),10**9)
x=Q(1,3)
b=sum(2*x**i/i for i in range(1,39,2))
lo,hi=Q(693147180,10**9),Q(693147181,10**9)
assert lo<b<b+2*x**39/(39*(1-x*x))<hi
g=2*lo
green=Q(4668,1000)
red=Q(4670,1000)
assert g-green*C>0>g-red*C
assert g-4*C>4*hi*Q(716,10000)
data=dict(d=d,scale=U,bare=rat(Q(base,U)),marked=rat(Q(mark,U)),cost_hi=rat(C),
    gain_lo=rat(g),log2_hi=rat(hi),green=rat(green),red=rat(red),
    green_gap=rat(g-green*C),red_gap=rat(g-red*C),cap4_gap=rat(g-4*C))
s=json.dumps(data,indent=2)+'\n'
if len(sys.argv)>1:assert s==Path(sys.argv[1]).read_text()
print(s,end='')
