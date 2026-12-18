"""Expand all subset coefficients of the six-list lower bound at denominator seven."""
from itertools import combinations
from collections import Counter
from pathlib import Path
from fractions import Fraction
import sys,json
assert __debug__
a=json.loads(Path(__file__).with_suffix('.json').read_text())
coeff=Counter()
total=0
for X,w in a['rows']:
    assert 2<=len(X)<=4 and min(X)>0 and sum(X)==7 and X==sorted(X)
    if '--red' in sys.argv and w==3:w=2
    total+=abs(w)
    subs=[S for j in range(len(X)+1) for S in combinations(X,j)]
    assert any(sum(S)==2 for S in subs)
    for S in subs:
        if sum(S)<=3:coeff[S]+=(-1)**len(X)*w
assert not {k:v for k,v in coeff.items() if k and v},coeff
assert (coeff[()],total)==(2,8)
assert Fraction(coeff[()],total)==Fraction(a['lower']['num'],a['lower']['den'])
print('PASS: 2 <= 8 E without off-band positivity')
