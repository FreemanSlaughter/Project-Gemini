"""Finite pieces of the unmarked four-part sign proof. --red increases 24/19 to 13/10 in the endpoint comparison."""
from fractions import Fraction as Q
from pathlib import Path
import json,sys
assert __debug__
def rat(v):return {'num':v.numerator,'den':v.denominator}
# v=u^8. Verify 133*(h-(1-v)^3)=(1-v)^3*P.
coeff=[0,231,294,322,315,273,234,198,165,135,108,84,63,45,30,18,9,3]
arr=[0]*21
for i,z in enumerate(coeff):
    for j,w in enumerate([1,-3,3,-1]):arr[i+j]+=z*w
assert min(coeff)>=0
assert arr==[0,231,-399,133,0,0,38]+[0]*13+[-3]
assert sum([133,-168,38,-3])==0
for j in [1,2]:
    assert sum(x*(e if j==1 else e*(e-1)) for x,e in [(-168,8),(38,48),(-3,160)])==0
cap=Q(13,10) if '--red' in sys.argv else Q(24,19)
low=(1-Q(4,5)**8)**3/2
small=cap*Q(4,5)**8
large=cap*Q(2,9)
assert low>small and low>large
data=dict(P=coeff,small=rat(small),large=rat(large),lower=rat(low),slack=rat(low-max(small,large)),red='13/10 fails against the 2/9 bound')
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(data,indent=1)+'\n')
assert json.loads(p.read_text())==data
print(data)
