"""Second-prime relaxation in R26 I2, lacuna-second.md. Exact rational scalar gates.
--red drops the last tenth of the strip. The threshold comparison must fail.
"""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import sys,json
assert __debug__
def rat(x):
    x=Q(x)
    return dict(num=x.numerator,den=x.denominator)
# Normalize f,F by e^(-gamma). On the old strip 19/6 <= s <= 21/5.
# f(3) >= 4/9 by log 2 >= 2/3, F(3)=2/3.
lo=Q(1,2)
hi=Q(568,1000)
cut=Q(21,10)
err=max(hi-Q(4,9),Q(2,3)-lo)
scale=err*cut/lo
assert 0<1-scale and (1+scale)*hi<1 and 1+scale<4
# Uniform mesh 1/10. u rho(u)=int_{u-1}^u rho; right sums include
# rho(u) itself, hence (i-1)*rho(i/10)>=sum_{j=i-9}^{i-1}rho(j/10).
S=10**7
a=[S]*11
for i in range(11,33):
    a.append(sum(a[i-9:i])//(i-1))
    assert a[i]*(i-1)<=sum(a[i-9:i]) and 0<a[i]<=a[i-1]
rad=[Q(a[32-j]*10,S*(42-j)) for j in range(10)]
density=(Q(1,5)-Q(2,125))/2
tiny=Q(1,10**12)
assert Q(2,factorial(29))<tiny
target=Q(16738492,10**10)
floor=density*sum(rad)/10-tiny
red=density*sum(rad[:-1])/10-tiny
assert red<target<Q(2,1000)<floor
# Collision near r=125.5, z=.9: d1 a single factor and d2 a pair.
r=Q(251,2)
v=7*r/15-Q(1,10)
s=r/30-Q(9,10)
parts=[1,v,28,v-28,r-1-2*v]
assert sum(parts)==r and min(parts[1:])>cut and 3<s<Q(33,10)
assert Q(2,1)/Q(33,10)>hi
assert sum(Q(9,10)**j/factorial(j) for j in range(5))>Q(23,10)
assert 2*Q(9,10)/Q(33,10)<Q(56,100)
data=dict(tier='Exact finite arithmetic',framework='Independent (p,d) completion laws with shared least-prime marginals per row. No joint integer witness.',scale=rat(scale),rho_lower_num=a,rho_lower_den=S,density=rat(density),tiny=rat(tiny),target=rat(target),floor=rat(floor),red_floor=rat(red),collision_parts=list(map(rat,parts)))
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(data,indent=1)+'\n')
assert json.loads(p.read_text())==data
print('lower floor, red floor x 10^9 (rounded down)',floor*10**9//1,red*10**9//1)
assert (red if '--red' in sys.argv else floor)>target,'last tenth missing'
