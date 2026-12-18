"""Paper 06. Rational bounds for removing a factor-share strip on lengths 2..5."""
from fractions import Fraction as F
from math import factorial
import json
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Assertions required")

def exp_lower(y):
    return sum(y**i/factorial(i) for i in range(11))

def atan_inv(n):
    a = sum(F((-1)**j, (2*j+1)*n**(2*j+1)) for j in range(10))
    return a,a+F(1,21*n**21)

a,b=atan_inv(5)
c,d=atan_inv(239)
p,P=F(314,100),F(22,7)
assert p < 16*a-4*d < 16*b-4*c < P
delta=F(1,180)
assert F(14142,10000)**2 < 2
assert P/F(14142,10000)+2*P**2*delta < F(234,100)
assert p/2*(3*F(14142,20000)-P/12) > F(234,100)
assert 2*P**2 < 20 and 2*P**2*F(7,10)<14
assert exp_lower(F(7,10))>2
assert exp_lower(F(72,100)*(1-delta))>2/(1-3*delta)
pos2=F(234,100)/(1-delta)
pos3=F(234,100)*F(72,100)
pos5=(2*(P/2)**4/24+F(3,2)*(3*P/2)**4*(3*P/4)/(12*81))/12
assert pos2 < F(24,10) and pos3 < F(17,10) and pos5 < F(1,5)
neg3=2*P**2*F(7,10)
neg4=(3*P/2)**4/24
smooth=16*82*(P/4)**4/36
corner=4*P**2*(1-(1-2*delta)/3)/(2*(1-delta))
assert neg3 < 14 and neg4 < 21 and smooth < 14 and corner < 14
assert pos2+pos3+pos5 < F(9,2)
assert neg3+neg4+smooth+corner < 63
ref=F(70604,100000)+63*delta
assert ref < F(106,100)
test=F(108,100)
cost=test+4*F(9,2)*delta
assert cost==F(118,100)
values=dict(delta=delta,pos2=pos2,pos3=pos3,pos5=pos5,neg3=neg3,neg4=neg4,
            smooth=smooth,corner=corner,reference_bound=ref,test=test,total=cost)
doc={k:dict(num=v.numerator,den=v.denominator) for k,v in values.items()}
path=Path(__file__).with_suffix(".json")
if '--write' in sys.argv:
    path.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(path.read_text())==doc
if '--red' in sys.argv:
    assert test+F(18,179)<=F(118,100), "1/179 exceeds this rounded budget"
print("PASS",ref,test,cost)
