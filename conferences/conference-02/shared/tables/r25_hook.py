"""Exact finite checks of shortest-cycle majorization. --red drops the last size."""
import json, sys
from fractions import Fraction as F
from r24_mobius_linear_exact import gen_parts, part_weight

t=F(7,10)
def rat(x):
    return dict(num=x.numerator,den=x.denominator)

def check(n):
    h=n//2
    actual=upper=F()
    for parts in gen_parts(n):
        if 4*min(parts)>n:
            continue
        p=[1]+[0]*h
        for x in parts:
            for i in range(h,x-1,-1):
                p[i]-=p[i-x]
        actual+=abs(sum(p))*part_weight(parts)*t**len(parts)
    for j in range(1,n//4+1):
        b=[F(1)]
        for m in range(1,n+1):
            b.append(t*sum(b[r] for r in range(m-j+1))/m)
        upper+=t/j*sum(b[s]*b[n-j-s] for s in range(h-j+1,h+1-int('--red' in sys.argv)))
    if actual>upper:
        sys.exit(f'n={n}: {actual} exceeds {upper}')
    return dict(n=n,actual=rat(actual),majorant=rat(upper))
print(json.dumps(dict(t=rat(t),exponent=rat((2*t-2+1/t-1)/3),rows=[check(n) for n in (5,11,15,21,25,31,35)]),indent=2))
