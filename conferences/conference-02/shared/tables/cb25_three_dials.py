"""Bound the 3-test correction to cb25_dials, by tensor cubic Bernstein boxes."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import sys,json
if not __debug__:raise RuntimeError('enable assertions')
def rat(x):return dict(num=x.numerator,den=x.denominator)
here=Path(__file__).resolve().parent
if not (here/'cb25_dials.json').exists():here=here/'../../shared/tables'
lo,hi=[Q(x['num'],x['den']) for x in json.loads((here/'cb25_dials.json').read_text())['drift']]
D=Q(221,50)
assert 9+Q(41,20)==5*D/2 and lo*5/2>10
# P=9u-26u^2+18u^3+v(41/20-3v-5u)-D h (1-u-h)^2.
# u=x, v=(1-x)y, h=(1-x)(1-y)z, cubic separately in x,y,z.
N=16
m=3*N
def val(i,j,k):
    t=m**3
    u=i*m*m
    v=(m-i)*j*m
    h=(m-i)*(m-j)*k
    return 100*u*(9*t*t-26*u*t+18*u*u)+v*t*(205*t-300*v-500*u)-442*h*(t-u-h)**2
def step(X):
    # Move fastest axis to slowest. Transform equally spaced cubic samples
    # to Bernstein coefficients scaled by 18.
    Y=[[],[],[],[]]
    for i in range(0,64,4):
        a,b,c,d=X[i:i+4]
        Y[0].append(18*a)
        Y[1].append(54*b-27*c-15*a+6*d)
        Y[2].append(54*c-27*b-15*d+6*a)
        Y[3].append(18*d)
    return Y[0]+Y[1]+Y[2]+Y[3]
abc=list(product(range(4),repeat=3))
peak=0
for i,j,k in product(range(0,m,3),repeat=3):
    row=[val(i+a,j+b,k+c) for a,b,c in abc]
    for _ in range(3):row=step(row)
    peak=max(peak,max(row),-min(row))
norm=Q(peak,100*m**9*18**3)
print(norm,float(norm),float(norm*hi/D),file=sys.stderr)
assert norm*hi/D<1
if '--red' in sys.argv: assert lo*5/2<=10, "degree eight cannot meet the slope"
out=dict(tier='exact integers',framework='cb25_dials rough ninth background. Three signed tests, limiting grid polynomial. No arithmetic transfer.',cells=N**3,coefficients=(4*N)**3,rationals=dict(drift_lower=rat(lo),drift_upper=rat(hi),degree_eight_ceiling=rat(Q(10)),needed_lower=rat(lo*5/2),bernstein_abs_upper=rat(norm),scaled_norm_upper=rat(norm*hi/D)))
print(json.dumps(out,indent=1))
