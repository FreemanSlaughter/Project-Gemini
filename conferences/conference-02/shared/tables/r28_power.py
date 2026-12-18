"""Finite checks for the two-count argument in r28_power.md."""
from fractions import Fraction as Q
from math import comb
from pathlib import Path
import json,sys
if not __debug__: raise RuntimeError("assertions required")

def rat(x):return dict(num=x.numerator,den=x.denominator)

# The coefficients of the monomial involving any particular j old positions
# and u powers of the average over distinct future positions in the limit.
def check(l,a,dmax):
    coeff={(0,0):Q(1)}
    rows=0
    for d in range(dmax+1):
        for u in range(d+1):
            for j in range(l+1):
                b=d-u
                onto=sum((-1)**(j-v)*comb(j,v)*v**b for v in range(j+1))
                c=comb(d,u)*(a/l)**b*onto
                assert c==coeff.get((j,u),0), 'Boolean power expansion'
                assert 0<=c<=comb(d,u)*(a*j/l)**b
                rows+=1
        assert sum(comb(l,j)*c for (j,u),c in coeff.items())==(1+a)**d
        nxt={}
        for (j,u),c in coeff.items():
            nxt[j,u+1]=nxt.get((j,u+1),0)+c
            nxt[j,u]=nxt.get((j,u),0)+c*a*j/l
            if j<l:
                n=j if '--red' in sys.argv else j+1
                nxt[j+1,u]=nxt.get((j+1,u),0)+c*a*n/l
        coeff=nxt
    return rows

rows=sum(check(l,Q(1,l+2),16) for l in (1,2,4,7,11))
# Contradict the bad branches at a finite degree for selected parameters.
bounds=[]
for l in (3,7,31,127):
    delta=Q(1,8)
    a=Q(1,32)
    h=Q(1,4)
    r=h-a*delta/4
    f=h-delta/4
    bound=max(h+a*delta,h-a+a)
    c=r+a*f
    if '--red-gap' in sys.argv:c=h+a*delta
    assert c>bound,'no strict gap'
    # (c/bound)^d >= 2^l by Bernoulli in blocks, with strictness.
    t=bound/(c-bound)
    block=t.numerator//t.denominator+1
    assert 1+block*(c/bound-1)>2
    bounds.append(dict(slots=l,degree=l*block,lower=rat(c),upper=rat(bound)))
doc=dict(scope='Boolean power coefficients and illustrative finite branch cutoffs',
         coefficient_checks=rows,bounds=bounds)
path=Path(__file__).with_suffix('.json')
if '--make' in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
assert json.loads(path.read_text())==doc
print('PASS',rows,bounds[-1])
