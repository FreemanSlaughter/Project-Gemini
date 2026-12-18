"""One signed correction, using the 054 geometric bounds."""
from fractions import Fraction as Q
import json,sys
b=Q(1076,1000)
e=Q(19185,100000)
c=Q(5,4)
gap=c-(c-Q(44,75))*b-e
assert gap==Q(103321,300000)
floor=(gap-Q(8,25))/c
assert floor>Q(19,1000)
if '--red' in sys.argv:
    assert floor>=Q(1,50),'rounded inputs do not yield 1/50'
values=dict(odd_cap=b,even_loss=e,coefficient=c,gap=gap,allowed_deficit=Q(8,25),singleton_floor=floor)
print(json.dumps(dict(tier='Scalar implication',framework='Uses r24_separate and r24_middle outward bounds, one integrated Type I test, cap four off band',red='--red asks the rounded gate for 1/50',rationals={k:dict(num=v.numerator,den=v.denominator) for k,v in values.items()}),indent=1))
