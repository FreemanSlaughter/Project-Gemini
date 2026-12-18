"""Finite two-size primal/dual replay using integer and Fraction arithmetic."""
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path
import sys,json

if not __debug__:
    raise RuntimeError('Assertions required')

def rat(q):
    return dict(num=q.numerator,den=q.denominator)

def test(g,s,x):
    assert x>=5 and x%2 and s>=1
    n=x*(x-1)//2
    C=x+2*n
    assert C==x*x
    # A triple fills a slot. The light-only slots leave one unit unused.
    t=s*(C-1)//2
    u=g-3*t
    assert u>=0
    blocks=[(t,3,n-x),(u,1,n),(s*C,0,(C-1)//2)]
    assert all(0<h*x+2*l<=C and l>=0 for _,h,l in blocks)
    assert sum(m*h for m,h,l in blocks)==g
    assert sum(m*l for m,h,l in blocks)==g*n
    assert sum(m for m,h,l in blocks)==g+s
    L=sum(m*(x if h else 2) for m,h,l in blocks)
    # Every bin satisfies peak >= x - a * unused. For a>=0 only
    # the largest admissible light count at each heavy count needs testing.
    a=x-2-int('--red-price' in sys.argv)
    assert a>=0 and a*C>=x
    for h in range(C//x+1):
        l=(C-h*x)//2
        assert (x if h else 2)+a*(C-h*x-2*l)>=x, ("dual row",h,l)
    assert L==(g+s)*x-s*C*a
    def p(y):
        return min(y,Q(y*y,C+1-y))
    B=x+g*p(x)+g*n*p(2)
    assert B<=3*g
    assert 64*s*L*L>=g*B*B
    if '--red' in sys.argv and s==1:
        assert L<=B, "one extra slot still misses the local charge"
    if '--red-scale' in sys.argv:
        assert g*B*B>=100*s*L*L, "coefficient 1/10 fails"
    return dict(g=g,s=s,x=rat(x),n=n,strict_capacity=rat(C+1),loss=rat(L),
                free_charge=rat(B),ratio=rat(L/B),blocks=blocks,dual=rat(a),
                dual_rows=C//x+1)

def odd(g,s):
    # Smallest odd integer at least sqrt(g/s)/2.
    x=isqrt(g//(4*s))
    if 4*s*x*x<g:
        x+=1
    if not x%2:
        x+=1
    assert 4*s*(x-2)**2 < g <= 4*s*x*x and g>=2*s*(x*x-1)
    return x

rows=[test(48,1,5)]
for s in (1,2,7,100):
    for z in (64,65,100,101,196,197,324,325,1024,10000,1000000):
        g=z*s
        rows.append(test(g,s,odd(g,s)))
data=dict(witnesses=rows,dual_rows=sum(r['dual_rows'] for r in rows))
p=Path(__file__).with_suffix('.json')
raw=json.dumps(data,indent=2,sort_keys=True)+'\n'
if '--write' in sys.argv:
    p.write_text(raw)
assert raw==p.read_text()
print("PASS",len(rows),data["dual_rows"],rows[0])
