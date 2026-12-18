from fractions import Fraction as F
import json
def bounds(x):
 z=(x-1)/(x+1)
 lo=2*sum(z**i/i for i in range(1,31,2))
 return lo,lo+2*z**31/(31*(1-z*z))
a,b=bounds(F(101,49))
c,d=bounds(F(125,101))
e,f=bounds(F(2))
l=F(49,150)
lo=(l*(2-F(24,7)+2*a)+2*c)/f
hi=(l*(2-F(24,7)+2*b)+2*d)/e
green=F(62364,100000);red=F(62365,100000)
assert green<lo<hi<red
print(json.dumps({'framework':'Conditional on I3 019-020, fixed clipped quadratic-linear witness only','rationals':{k:dict(num=str(v.numerator),den=str(v.denominator)) for k,v in dict(log101_49lo=a,log101_49hi=b,log125_101lo=c,log125_101hi=d,log2lo=e,log2hi=f,lower=lo,upper=hi,green=green,red=red).items()}},indent=2))
