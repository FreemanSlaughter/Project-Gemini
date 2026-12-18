"""Rational enclosure of twisted threshold. Usage: python3 -I r23_domains.py [r23_domains.json]"""
from fractions import Fraction as Q
from pathlib import Path
import json,sys
assert __debug__
def bounds(x):
    y=(1-x)/(1+x)
    a=sum(2*y**j/j for j in range(1,41,2))
    b=a+2*y**41/(41*(1-y*y))
    return [(1+3*x**4)*t-1+x**4 for t in [a,b]]
def price(x):return (1+3*x**4)/(2*x)
def rat(x):return {'num':str(x.numerator),'den':str(x.denominator)}
L,U=400000000000,420000000000
M=10**12
while U-L>1:
    m=(L+U)//2
    l,u=bounds(Q(m,M))
    if l>0:L=m
    else:
        assert u<0
        U=m
lo,hi=Q(L,M),Q(U,M)
assert bounds(lo)[0]>0>bounds(hi)[1]
c0,c1=Q(13291084248,10**10),Q(13291084249,10**10)
assert c0<price(hi)<price(lo)<c1
doc=dict(alpha_lo=rat(lo),alpha_hi=rat(hi),C_lo=rat(c0),C_hi=rat(c1),
         f_lo_floor=rat(Q(bounds(lo)[0]*10**16//1,10**16)),
         f_hi_ceiling=rat(-Q(-bounds(hi)[1]*10**16//1,10**16)),
         red='Swapping either pair of endpoints fails both inequalities for that pair.')
text=json.dumps(doc,indent=2)+'\n'
if len(sys.argv)>1:assert Path(sys.argv[1]).read_text()==text
print(text,end='')
