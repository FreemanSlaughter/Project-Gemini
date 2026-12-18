"""A symmetric test against Remark 39 of Polymath8b, journal pp.16,46."""
from fractions import Fraction as F
from math import factorial
import json, sys

def rat(x):
    return dict(num=str(x.numerator), den=str(x.denominator))

e, a, d = F(7,8), F(4), 2
u, v = 1-e, 1+e
assert 1/v < a < 1/u
# Two transposed rectangles, each [0,u] x [u,v-u].
length = v-2*u
assert length > 0
I = 2*u*length
J = u*length**2
ratio = 2*J/I
arg = d + (a*v-1)*(d-1)/(1-a*u)
mult = d/(a*(d-1))
# Red control truncates the exponential one term too early.
n = 3 if "--red" in sys.argv else 4
lower = sum(F(3**j, factorial(j)) for j in range(n+1))
assert lower > arg, "exp(3) lower certificate fails"
assert ratio > 3*mult
row = dict(e=e,a=a,short=u,long=length,I=I,J1=J,J2=J,ratio=ratio,
           log_arg=arg,log_coeff=mult,exp3_lower_4=lower,
           remark_upper_strict=3*mult,margin_lower_strict=ratio-3*mult,
           red_exp3_lower_3=lower-F(81,24))
assert row["red_exp3_lower_3"] < arg
print(json.dumps(dict(d=d,trial="union of two transposed rectangles",
                      values={k:rat(x) for k,x in row.items()}),indent=2))
