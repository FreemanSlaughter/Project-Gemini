"""Symposium 6. Replay the common-half pinning obstruction on 55 lists.
Run python3 -I s6_chorus_overlap.py [--red] next to the JSON.
No numerical solver or prior conference files are needed.
"""
import json
from collections import Counter
from fractions import Fraction
from itertools import combinations
from pathlib import Path
import sys

data = json.loads(Path(__file__).with_suffix('.json').read_text())
n = data['atoms']
assert n == 87 and len(data['rows']) == 55
if '--red' in sys.argv:
    data['rows'][0]['weight'] -= 1

# Expand a_k - 1 directly as (-1)^k times the low subset sum.
# The empty coefficient is 1 by prime-freeness. A tuple of sizes
# indexes the mean of c over permutations of the atom labels.
coeff = Counter()
cost = 0
for row in data['rows']:
    b, side, w = row['blocks'], row['side'], row['weight']
    k = len(b)
    assert 2 <= k <= 4 and all(type(i) is int and i > 0 for i in b)
    assert sum(b) == n and type(w) is int and w > 0
    subsets = [s for j in range(k+1) for s in combinations(b,j)]
    if side == 'pos':  # -(a_3 - 1) <= 1
        assert k == 3 and 2*max(b) < n
        coeff[()] -= w
        sign = -1
    else:  # +/-(a_k - 1) <= E
        assert side in ('+', '-')
        assert any(n < 4*sum(s) and 10*sum(s) < 3*n for s in subsets)
        cost += w
        sign = 1 if side == '+' else -1
    for s in subsets:
        assert 2*sum(s) != n
        if 2*sum(s) < n:
            coeff[tuple(sorted(s))] += sign * w * (-1)**k
residual = {k:v for k,v in coeff.items() if k and v}
assert not residual, residual
assert (coeff[()],cost) == (1922,7642)
q = data['bound']
assert Fraction(coeff[()],cost) == Fraction(q['num'],q['den']) > Fraction(1,4)
print('55 rows, all nonempty coefficients cancel, 1922 <= 7642 E. E >= 961/3821.')
