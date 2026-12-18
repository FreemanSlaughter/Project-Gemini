"""Strict next-fit and exhaustive optimal peak cost. Standard library only."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations_with_replacement
from pathlib import Path
import json
import sys

if not __debug__:
    raise RuntimeError("Assertions must be enabled")
rho = 10

def rat(x):
    return {"num": x.numerator, "den": x.denominator}

@lru_cache(None)
def optimum(s):
    if not s:
        return 0
    # Enumerate the block containing the first (largest) item.
    best = sum(s)
    for mask in range(1 << (len(s)-1)):
        rest = tuple(x for i,x in enumerate(s[1:]) if mask >> i & 1)
        if sum(s) - sum(rest) < rho:
            best = min(best, s[0]+optimum(rest))
    return best

def check(s, opt=None):
    assert s and tuple(sorted(s, reverse=True)) == s and 0 < s[-1] <= s[0] < rho
    bins = []
    for x in s:
        if not bins or sum(bins[-1])+x >= rho + int('--red-boundary' in sys.argv):
            bins.append([])
        bins[-1].append(x)
    assert all(sum(B) < rho for B in bins), ("strict capacity", bins)
    greedy = sum(max(B) for B in bins)
    if opt is None:
        opt = optimum(s)
    m2 = Q(sum(x*x for x in s),rho)
    bound = s[0]+sum(min(x,Q(x*x,rho-x)) for x in s)
    assert m2 <= opt <= greedy <= bound <= s[0]+2*m2
    assert bound <= s[0]+m2*rho/(rho-s[0])
    return dict(weights=s, groups=bins, lower=rat(m2), optimum=rat(opt),
                greedy=rat(greedy), upper=rat(bound))

half = check((5,)*8)
if '--red' in sys.argv:
    assert optimum((5,)*8) <= 5 + Q(3,2)*20, "coefficient 3/2 fails"

count = misses = 0
gap = 0
for n in range(1,8):
    for s in combinations_with_replacement(range(9,0,-1), n):
        row = check(s)
        count += 1
        delta = row['greedy']['num'] - row['optimum']['num']
        misses += int(delta>0)
        if delta>gap:
            gap = delta
            witness = row
assert count == 11439 and gap>0
# With one 5 and 94 ones, the first bin takes at most 4 ones, all others at most 9.
mixed = check((5,)+(1,)*94, 5+10)
data = dict(capacity=rat(rho), multiset_count=count, greedy_suboptimal=misses,
            maximum_gap=rat(gap), gap_example=witness, half=half, mixed=mixed)
file = Path(__file__).with_suffix('.json')
encoded = json.dumps(data,sort_keys=True,indent=2)+'\n'
if '--write' in sys.argv:
    file.write_text(encoded)
assert file.read_text() == encoded
print("PASS",count,misses,gap,witness, mixed['upper'])
