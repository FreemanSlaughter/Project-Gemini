"""Rational bounds for the seven-length test, Paper 06. Run with python3 -I."""
from fractions import Fraction as F
from math import factorial as fac
from pathlib import Path
import json
import sys

if not __debug__:
    raise RuntimeError("Run without -O")

def atan_bounds(q):
    a = sum(F((-1)**i, (2*i+1)*q**(2*i+1)) for i in range(12))
    return a, a+F(1,25*q**25)

def log_upper(x):
    t = (x-1)/(x+1)
    assert 0 <= t < 1
    return 2*(sum(t**j/j for j in range(1,48,2))+t**49/(49*(1-t*t)))

def exp_upper(x):
    assert 0 < x < 26
    return sum(x**j/fac(j) for j in range(25))+x**25/fac(25)/(1-x/26)

a,b = atan_bounds(5)
c,d = atan_bounds(239)
p,P = F(314159,100000),F(22,7)
assert p < 16*a-4*d < 16*b-4*c < P
L = (log_upper(2*P)+sum(log_upper(F(j+1,j))/(2*j+1) for j in range(1,65))
     +F(1,128)+1/(8*p*p))
assert L < F(234,100) and exp_upper(F(468,100)) < 108
assert 4*L/p < p and F(4,15)/p < F(1,10)
assert 1+4/p+F(4,15)/p+F(1,10) < p
assert F(1,10)*(1+11/p) < F(1,2)
W = (F(2,3)+F(3,2)+F(4,9))*P**11/fac(11)/(1-P/12)
M = 54*(2/p)**11/(1-(2/p)**2)
B,S = (M+2*W)/(2*p), W/p
assert B < F(110,1000) and S < F(84,10000)

def kernel_extra(x):
    v=F(1,16*x*x)
    return 1/((1-v)*(1-9*v))-1
assert kernel_extra(1) < F(3,2) and kernel_extra(3) < F(3,40)
def simplex(x):
    return (2*P*x)**11/(fac(11)*fac(10))/(1-2*P*x/132)
low = (F(8,12)+1/(9*p))*simplex(1)+F(3,2)*simplex(3)/(7*p*3**4)
assert low < F(8,10000)
extra = F(8,10000)+F(3,40)*F(110,1000)
absolute = F(110,1000)+extra
signed = F(84,10000)+extra
even = 2*(3*P/2)**10/(fac(10)*fac(9))/(1-3*P/220)
assert even < F(1,100000)
assert 2*p*p > 4*F(2221,1000)**2
free = F(258143,1000000)  # imported two-mode theorem, band [1/4,7/20]
omitted = 2*(absolute+signed)+F(1,100000)
remaining = F(2221,1000)-4*free-omitted-F(91,100)
assert remaining > F(1,200)
centered = 2*absolute+signed+F(1,100000)
assert centered < F(256,1000)
doc = {k:dict(num=v.numerator,den=v.denominator) for k,v in
       dict(W=W,M=M,B=B,S=S,low=low,even=even,absolute=absolute,signed=signed,
            omitted=omitted,free_input=free,remaining=remaining,centered=centered).items()}
path = Path(__file__).with_suffix(".json")
if "--write" in sys.argv:
    path.write_text(json.dumps(doc,indent=2)+"\n")
assert doc == json.loads(path.read_text())
if "--red" in sys.argv:
    assert remaining-F(1,100) > 0, "raising .91 to .92 exhausts this budget"
print("seven lengths, remaining", remaining, "centered cost", centered)
