"""Finite charge implications for the packing with a gap. Geometry on paper."""
from fractions import Fraction as F
from itertools import combinations_with_replacement as multisets
from pathlib import Path
import json,sys
assert __debug__
def q(p):
    assert type(p["num"]) is type(p["den"]) is int and p["den"]>0
    return F(p["num"],p["den"])
t=json.loads(Path(__file__).with_suffix('.json').read_text())
lo,hi,large=[q(t[k]) for k in ('tiny','ordinary','giant')]
assert 7*lo==1 and 4*hi==1 and 2*large==1 and large+2*hi==1
L,M,H=[q(p) for p in t['fees']]
assert (L,M,H)==(1,2,3)
bound=7
ordinary=[a for n in range(4) for a in multisets((L,M,H),n)]
def p_ok(a):
    return len(a)<3 or a[1]<H or a[0]==L
def r_ok(a):
    if a[0]!=L:return True
    if '--red' in sys.argv and a[-1]==H:return True
    return a[1]!=L and a[-1]==H
reference=[a for a in ordinary if p_ok(a)]
triples=[a for a in ordinary if len(a)==3 and r_ok(a)]
marked=[a for a in reference if M in a and ('--red-mark' in sys.argv or a!=(M,M,H))]
for a in reference:assert sum(a)<=bound,('reference',a)
for a in triples:assert sum(a)>=6,('triple',a,sum(a))
for a in marked:assert sum(a)<=bound-1,('special partner',a,sum(a))
# No pairs with a singleton, or at most one pair without a singleton.
assert 6-2*M<=4 and 6-M<=4 and 3*M==6
# With a singleton, a medium partner costs one but saves one in P.
for singleton in (M,H):
    for partner in (M,H):
        assert 6-singleton+6-H-partner-int(partner==M)<=4
# No singleton. Only the first pair and one partner of the second may be medium.
assert 3*(H-M)<=4 and 2*H==6
# Strict capacity 12: 6m copies of 5, 12m of 3.
f,g=[q(p) for p in t['lower_fees']]
for i in range(3):
    for j in range(4):
        if 0<5*i+3*j<12:assert i*f+j*g<=(5 if i else 3)
assert 5+2*3<12 and 2*5<12 and 3*3<12
assert 6*f+12*g==3*5+4*3 and 3+4==7
assert F(3+4,6)<=(F(29,25) if '--red-slope' in sys.argv else q(t["slope"]))==F(7,6),'sharp slope'
print('reference words',len(reference),'marked words',len(marked),'optimal triples',len(triples),'sharp slope',q(t["slope"]))
