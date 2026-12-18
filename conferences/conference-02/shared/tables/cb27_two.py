"""Exact classification of proper sign extensions on cell 10. Bit 0 labels slot 1."""
import json, sys
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from pathlib import Path

if not __debug__:
    raise RuntimeError("Assertions must be enabled")
def rat(x):
    return dict(num=x.numerator, den=x.denominator)
A, z = 31, 32
low = [s for s in range(64) if s.bit_count() <= (2 if s & z else 3)]
maximal = [s for s in low if not any(t != s and t & s == s for t in low)]
unions = {s | t for s,t in combinations(maximal,2) if s | t != 63}
def sets(k):
    return [s for s in range(32) if s.bit_count() == k]
triples = sets(3)
large = {s | z for s in triples + sets(4)}
assert len(unions) == 31 and A in unions and large <= unions
def g(j):
    return 1 + 2*j + 4*comb(j,2) - 8*comb(j,3)
for B in triples:
    for s in range(32):
        assert g(s.bit_count()) <= 9 + 2*bool(B & s)
    for s in range(64):
        b = int(bool(s & z))
        assert int(bool(B & s)) <= b + (1-b)*(B & s).bit_count()

def witness(tables, required):
    # Each list is a uniform multiset of negative masks on its own domain.
    assert all(any(d & r == r for d in tables) for r in required)
    moments = {}
    for d, masks in tables.items():
        assert all(s & d == s for s in masks)
        for t in low:
            if d & t == t:
                q = Q(sum(s & t == t for s in masks), len(masks))
                assert moments.setdefault(t, q) == q
    assert len(moments) == len(low)
    value = sum((-2)**s.bit_count()*m for s,m in moments.items())
    return dict(domains=tables, value=rat(value)), value

joint, v = witness({63:[39]}, unions)
assert v == 9
four = {D | z:[s | z for s in sets(2) if s & D == s] for D in sets(4)}
noA, u = witness(four, unions - {A})
pair = {B | z:[(s & B) | (z if s & B else 0) for s in triples] for B in sets(2)}
noB, w = witness({A:triples, **pair}, unions - large)
# Recover each coefficient by counting inclusions under a random four-set.
for s in low:
    r = (s & A).bit_count()
    assert Q(sum(d & s == s for d in four),5) == Q(comb(4,r),comb(5,r))
rows4 = [1 - Q(10*l,4) + Q(40*comb(l,2),6) - Q(80*comb(l,3),4)
         + max(0,5*l-2) for l in range(5)]
assert max(rows4) == u == Q(32,3)
rows2 = [g(j) - 2*(1-Q(comb(5-j,2),10)) for j in range(6)]
assert max(rows2) == w == Q(46,5)
if '--red' in sys.argv:
    assert u <= 9, "four plus six on every four-set still gives 32/3"
if '--red-pairs' in sys.argv:
    assert w <= 9, "pairs plus six still give 46/5"
doc = dict(low=low, proper_unions=sorted(unions), required=A, choose_one=sorted(large),
           g=[g(j) for j in range(6)], joint=joint, omit_first_five=noA, omit_triple_six=noB,
           omit_first_prices=list(map(rat,rows4)), omit_triple_prices=list(map(rat,rows2)))
path = Path(__file__).with_suffix('.json')
wire = json.dumps(doc, indent=2)+'\n'
if '--make' in sys.argv:
    path.write_text(wire)
assert path.read_text() == wire
print("PASS proper unions",len(unions),"sufficient choices",len(large),"prices",v,u,w)
