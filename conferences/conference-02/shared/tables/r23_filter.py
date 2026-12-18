from fractions import Fraction as F
from math import factorial as fac,comb
import json
d=24
def shift(a,l):
 return [sum(a[j]*comb(j,i)*l**(j-i) for j in range(i,d+1)) for i in range(d+1)]
def diff(p):
 a=[F(25,11)**i/fac(i) for i in range(d+1)]
 for i,b in enumerate(p): a[2*i]-=b
 return a
A=diff([F(1),3-F(1,14),3-F(3,14),1-F(3,14),-F(1,14)])
B=diff([F(196,10),0,F(28,10),0,F(1,10)])
assert (225**2*27*100<16**2*14**5)
s=F(19,10)**2
assert 3*(14-s)**2>=14*(1+s)**2
rows={}
for j in range(40):
 a=shift(A if j<19 else B,F(j,10))
 if j==0:
  assert a[0]==0
  a=a[1:]+[0]
 rows['cell%d'%j]=min(sum(a[k]*F(comb(i,k),10**k*comb(d,k)) for k in range(i+1)) for i in range(d+1))
rows['infty']=min(shift(B,F(4)))
# at z=7i/4, compare to exp(300r/133)
r=F(7,4);x=300*r/133
rows['red']=(1+r*r)**3*(1-r*r/14)-sum(x**i/fac(i) for i in range(d+1))-x**(d+1)/fac(d+1)/(1-x/(d+2))
assert min(rows.values())>0,[(k,float(x)) for k,x in rows.items() if x<=0]
print(json.dumps(dict(note='positive Bernstein minima; cell0 divides by radius; tail Taylor shifts; red positive violation at 7i/4 for slope 300/133',rationals={k:dict(num=str(v.numerator),den=str(v.denominator)) for k,v in rows.items()}),indent=2))
