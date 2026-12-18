"""Exact first-pass column signatures, with row visibility proved in r27_colours.md.
No LP assembly or solver. --red removes the objective
from the reconstruction, retaining bound and visible multiplicities.
"""
from collections import Counter
from pathlib import Path
from math import factorial,prod
import sys,json
assert __debug__
def parts(n,a):
    if n==0:yield ();return
    for i in range(min(a,n),0,-1):
        for p in parts(n-i,i):yield (i,)+p
def check(n):
    h=n//2; top=h-1
    labels=set()
    for b in range(top+1):
        for T in parts(b,b):
            labels.add((b,len(T),T[::-1][:2]))
    seen={}; ambiguous=0
    for L in parts(n,n):
        m=Counter(L)
        z=prod(i**k*factorial(k) for i,k in m.items())
        for j,k in m.items():
            rest=prod(i**v*factorial(v) for i,v in (m-Counter([j])).items())
            assert z == j*k*rest
        semiden=L[0] if len(L)==2 else 0
        small=tuple(m[x] for x in range(1,h))
        # M times c, normalized by M. Store nonzero unit fractions by denominator.
        sig=(len(L)==1,semiden if '--red' not in sys.argv else 0,small)
        if sig in seen:raise AssertionError((n,seen[sig],L,'collision'))
        seen[sig]=L
        if n==2*h+1 and n>=7 and L in [(2*h,1),(h,h,1)]:ambiguous+=1
    assert ambiguous==2*(n==2*h+1 and n>=7)
    return dict(n=n,rows=len(labels),columns=len(seen),distinct=len(seen))
D=[check(n) for n in range(5,36)]
assert D[-1]['columns']==14883 and D[-1]['rows']==389
doc=dict(scope='Sum refinement signatures, n=5..35, prefix totals through floor(n/2)-1. See r27_colours.md for general proof.',checks=D,
 example=[dict(parts=[4,1],weight=dict(num=1,den=4)),dict(parts=[2,2,1],weight=dict(num=1,den=8))])
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(doc,indent=1)+'\n')
assert json.loads(p.read_text())==doc
print('PASS',sum(x['columns'] for x in D),[x for x in D if x['n'] in (15,25,35)])
