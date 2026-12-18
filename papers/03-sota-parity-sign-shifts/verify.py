"""Exact check of the polynomial in margin.tex, by integrating one axis first."""
from fractions import Fraction as Q
from itertools import product, permutations
from math import factorial as fac, prod
from pathlib import Path
from collections import defaultdict
import re


def simplex_square(terms, dimension):
    total = Q()
    for (a, r), x in terms.items():
        for (b, s), y in terms.items():
            p = tuple(i + j for i, j in zip(a, b))
            total += x*y*Q(fac(r+s)*prod(map(fac, p)), fac(sum(p)+r+s+dimension))
    return total


raw = Path(__file__).with_name('margin.tex').read_text(encoding='ascii')
block = raw.split(r'\begin{verbatim}')[1].split(r'\end{verbatim}')[0]
coeffs = list(map(int, re.findall(r'-?[0-9]+', block)))
basis = sorted((a for a in product(range(7), repeat=5)
                if sum(a) <= 6 and tuple(sorted(a, reverse=True)) == a),
               key=lambda a: (sum(a), tuple(-k for k in a)))
assert len(coeffs) == len(basis) == 29
square = {}
marginal = defaultdict(Q)
for a, c in zip(basis, coeffs):
    orbit = set(permutations(a))
    for b in orbit:
        coeff = Q(c, len(orbit))
        square[(b, 0)] = coeff
        marginal[b[1:], b[0]+1] += coeff/(b[0]+1)
I = simplex_square(square, 5)
J = 5*simplex_square(marginal, 4)
assert I == Q(205231914220518089071, 666913927680000)
assert J == Q(1235726521181299621811, 2000741783040000)
assert J/I > Q(200704, 100000)
bounds = [Q(1)]*5
for i in range(5, 21):
    bounds.append((bounds[i-4]+2*sum(bounds[i-3:i]))/(2*i-1))
assert bounds[20] == Q(2327194384842209, 5937640151728910625) < Q(1, 2500)
theta = Q(1, 2)-Q(1, 625)
assert theta+Q(6,3790) < Q(1,2)
assert theta*Q(200704,100000)-1-Q(3,10000) == Q(273,31250000) > 0
print("Exact checks passed. I =", I, "J =", J, "ratio =", J/I)

