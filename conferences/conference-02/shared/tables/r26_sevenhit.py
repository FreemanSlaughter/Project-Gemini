"""Round 26, Island 2, length seven together with every mixed short hit.
--red drops the singleton restriction on the unused residue in the near
quadruple case. The sufficient bound then exceeds 5/7.
"""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import sys,json
assert __debug__
def rat(q):return dict(num=q.numerator,den=q.denominator)
def exp_lower(q):return sum(q**i/factorial(i) for i in range(16))
lo,hi=Q(56,100),Q(568,1000)
r0,r1=Q(125),Q(126)
s0,s1=r0/30-1,r1/30
a0,a1=7*r0/15-1,7*r1/15-1
b0,b1=s0/2,s1/2
assert a0>57 and a1<58 and r0/2+s0>65
assert r0/15-1>7 and 2*b1<7
assert 59/b0-1<exp_lower(Q(37,10))
assert 1+1/b0<exp_lower(Q(49,100)) and Q(3,2)<exp_lower(Q(41,100))
assert (a1+1)/2+1<31 and (a0-1)/2>28
assert a0-11>46 and a1-10+1<49
assert (a1+1)-2<57 and 65-12==53 and 65-49==16
R=hi/lo
assert hi/(2*b0)<Q(18,100)
shortdirect=Q(47,570)
short={
 '3near': R*(shortdirect+Q(49,100)+Q(2,46)),
 '3far': R*(shortdirect+Q(1,10)+Q(2,28)),
 '4near': R*(shortdirect+Q(41,100)+Q(3,46)),
 '4far': R*(shortdirect+Q(1,10)+Q(3,28))}
# Triple hit replaces one with a pair of sum y leaving one unused part.
# Quadruple hit replaces two with a singleton leaving one unused part.
extra={
 '3near': b1/lo*(Q(37,10)/46/7+2*Q(18,100)/53),
 '3far':  b1/lo*3*Q(18,100)/16,
 '4near': 3*b1/lo/46/7+3/lo/53}
# Sharpen 4far: use the mass of ALL two-part residual lists.
assert (r1/2+s1)/b0-1<exp_lower(Q(38,10))
extra['4far']=b1/lo*Q(38,10)/65
rows={k:dict(short=rat(short[k]),extra=rat(extra[k]),total=rat(short[k]+extra[k])) for k in short}
worst=max(short[k]+extra[k] for k in short)
assert worst==Q(170636159,243190500)<Q(702,1000)<Q(5,7)
# If the unused part has arbitrary length, the small-y singleton
# additions in 4near alone can cost up to 3*(71/70)/b0 by this argument.
red=short['4near']+3*R/b0
assert red>Q(5,7)
doc=dict(framework='Second-prime relaxation. Ordinary multiplier on all mixed lists with a short hit OR total length <=7 including the least prime.',rows=rows,worst=rat(worst),limit=rat(Q(5,7)),red=rat(red))
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(p.read_text())==doc
print('Worst bound',worst)
if '--red' in sys.argv:assert red<Q(5,7),'unrestricted unused residue loses the reserve estimate'
