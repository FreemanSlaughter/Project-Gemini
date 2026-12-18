"""Rational upper rectangles for the cap four grid test, no dependencies."""
from fractions import Fraction as Q
from pathlib import Path
import sys,json
assert __debug__
def rat(x):return dict(num=str(x.numerator),den=str(x.denominator))
def ceil(a,b):return (a+b-1)//b
# mesh 1/H in u and 1/(5d) on [1,7/5], u=(6-x)*5/7
def calc(d):
    H=7*d
    U=10**12
    last=30*d
    B=[0]+[U]*last
    rows={}
    for j in range(2,5):
        A=[0]*(last+1)
        for l in range(j*H+1,last+1):
            A[l]=A[l-1]+ceil(B[l-H],l-H-1)
        rows['bare'+str(j)]=Q(A[last],U)
        if j<=3:
            M=5*d
            rows['one'+str(j+1)]=Q(sum(ceil(3*M*A[25*d-i],(M+i)*(5*M-i)) for i in range(2*d)),U)
        B=A
    del rows['bare2']
    return rows
def logs(a):
    z=(a-1)/(a+1)
    lo=sum(2*z**i/i for i in range(1,39,2))
    return lo,lo+2*z**39/(39*(1-z*z))
rows=calc(4096)
gain=4*logs(Q(2))[0]-2*logs(Q(7,4))[1]
cost=sum(rows.values())
print('gain',float(gain),'cost',float(cost),'remaining',float(gain-4*cost),file=sys.stderr)
print({k:float(v) for k,v in rows.items()},file=sys.stderr)
def up(x):return -down(-x)
def down(x):return Q(x*10**9//1,10**9)
gain=down(gain)
cost=up(cost)
ln2=up(logs(Q(2))[1])
assert gain-4*cost>6*ln2*Q(18,10000)
green,red=Q(4018,1000),Q(4019,1000)
assert gain-green*cost>0>gain-red*cost
assert down(logs(Q(2))[0])==Q(693147180,10**9)
assert up(logs(Q(7,4))[1])==Q(559615788,10**9)
obj=dict(mesh=7*4096,x_mesh=5*4096,terms={k:rat(v) for k,v in rows.items()},
         gain_lo=rat(gain),cost_hi=rat(cost),log2_hi=rat(ln2),margin4=rat(gain-4*cost),
         green=rat(green),red=rat(red),green_gap=rat(gain-green*cost),red_gap=rat(gain-red*cost))
s=json.dumps(obj,indent=2)+'\n'
if len(sys.argv)>1:assert Path(sys.argv[1]).read_text()==s
print(s,end='')
