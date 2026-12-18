"""Exact rate arithmetic for r28_dilation.md. No asymptotic constants inferred."""
import sys,json
from pathlib import Path
from fractions import Fraction as Q
from math import comb
def rat(x):return dict(num=x.numerator,den=x.denominator)
def rate(b,c):
    first=c*b*b
    second=2/c-1
    delta=1-(first+second)/2
    return {k:rat(z) for k,z in [('b',b),('c',c),('first',first),('second',second),('delta',delta),('N',Q(35,36)*delta)]}
bounded=rate(Q(1),Q(7,5))
growth=rate(Q(21,20),Q(4,3))
red=rate(Q(17,16),Q(4,3))
assert bounded['N']==rat(Q(1,12)) and growth['N']==rat(Q(7,480))
assert 8*Q(17,16)**2>9 and red['N']['num']<0
tail=76-78*Q(35,36)
assert tail==Q(1,6)
# n! times coefficient of w^n in 1-exp(-w) sum_{j=0}^40 w^j/j!
jet=[int(n==0)-sum((-1)**(n-j)*comb(n,j) for j in range(min(n,40)+1)) for n in range(42)]
assert jet==[0]*41+[1]
record=dict(scope='Exponent and center jet checks only. Big O constants unspecified.',
            bounded=bounded,growth=growth,red=red,tail=rat(tail),jet=jet)
print(record)
assert (red if '--red' in sys.argv else growth)['N']['num']>0,'nonpositive growth exponent'
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:path.write_text(json.dumps(record,indent=2)+'\n')
assert json.loads(path.read_text())==record
