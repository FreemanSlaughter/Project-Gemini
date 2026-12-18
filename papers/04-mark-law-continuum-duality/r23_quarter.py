"""Collatz bounds for the quarter-supported square. Use python3 -I r23_quarter.py [r23_quarter.json]."""
import sys,json
from fractions import Fraction as Q
from math import comb
from pathlib import Path
assert __debug__
def rat(x):return dict(num=str(x.numerator),den=str(x.denominator))
c=[4807684527149,664079907301,-157719560725,23103893387,-4455629000,759035171,-139270760,23743467,-3651453,338796]
q=[Q(x,10**12) for x in c]
assert q[0]-sum(map(abs,q[1:]))>3
a=Q(1,4)
P=1+sum(Q(2,j*2**j) for j in range(1,46,2))
U=P+Q(8,3*47*2**47)
# 1+log 3 between P and U
z=a*a*sum(y/(j+2) for j,y in enumerate(q))
def minimum(L,base,sign,n=8):
    # coefficients after division by x. Lower sign +1, upper -1.
    v=[base]+[Q(0)]*10
    for j,y in enumerate(q):
        v[j]+=(a-L)*y
        v[j+1]+=a*(L-1)*y
        for i in range(j+1):
            v[i+1]+=a*y*(-1)**i*comb(j,i)/((i+1)*(i+2))
    test=[sign*(a*base+z-L)]
    for k in range(n):
        # t=(k+u)/n
        d=[sum(v[j]*comb(j,i)*k**(j-i)/n**j for j in range(i,11)) for i in range(11)]
        for l in range(11):
            test.append(sign*sum(d[i]*Q(comb(l,i),comb(10,i)) for i in range(l+1)))
    return min(test)
lo=Q(686512062,10**9)
hi=lo+Q(1,10**9)
lower=minimum(lo,P,1)
upper=minimum(hi,U,-1)
assert min(lower,upper)>0,(float(lower),float(upper))
assert minimum(lo,U,-1)<0 and minimum(hi,P,1)<0
caplo=Q(318991539,10**8)
caphi=Q(318991541,10**8)
assert caplo<1/(1-lo)<1/(1-hi)<caphi
doc=dict(coefficients=list(map(rat,q)),lower=rat(lo),upper=rat(hi),cap_lo=rat(caplo),cap_hi=rat(caphi),
         lower_min=rat(Q(lower*10**14//1,10**14)),upper_min=rat(Q(upper*10**14//1,10**14)),
         subintervals=8,degree=10,red="Interchanging the two endpoints gives negative residuals on both sides.")
s=json.dumps(doc,indent=2)+'\n'
if len(sys.argv)>1:assert Path(sys.argv[1]).read_text()==s
print(s,end='')
