from fractions import Fraction as F
import json
def bounds(x):
 z=(x-1)/(x+1)
 assert 0<z<1
 lo=2*sum(z**i/i for i in range(1,41,2))
 return lo,lo+2*z**41/(41*(1-z*z))
b,c=F(5,24),F(9,7)
d=c*b*b+F(1,4)-c*b/2
t=d*d/(b*(1-c*b)**2)
assert 3*c*b<1 and F(1,4)<t<F(1,2)
T=(b-2*c*b*b+4*c*c*b**3/3+(F(1,4)-b)*(1-2*c*b)**2)/d**2
def clip(j):
 B=((1-c)**2*(bounds(1/(1-b))[j]-b)+(2*c-c*c)*b**2/2-c*c*b**3/3)/d**2
 return (4*(t*(B+bounds((1-t)/t)[j])+bounds((1-b)/(1-t))[j])-3*t*T/2)/bounds(F(2))[1-j]
lo,hi=clip(0),clip(1)
def bias(j):
 return 3-8*(F(20,27)+bounds(F(3))[j])/F(112,27)
print(float(lo),float(hi),float(bias(0)),float(T),float(t),file=__import__('sys').stderr)
assert F(43029,100000)<lo<hi<F(4303,10000)
assert F(-55,100)<bias(1)<bias(0)<F(-54,100)
vals=dict(b=b,c=c,d=d,t=t,T=T,cliplo=lo,cliphi=hi,thresholdlo=bias(1),thresholdhi=bias(0),green=F(43029,100000),red=F(4303,10000),greenBias=F(-54,100),redBias=F(-55,100))
print(json.dumps(dict(framework='I3 019,020,040 assumptions. Cap 4. Red controls fail fixed witnesses only.',rationals={k:dict(num=str(x.numerator),den=str(x.denominator)) for k,x in vals.items()}),indent=2))
