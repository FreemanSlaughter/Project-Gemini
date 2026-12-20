#!/usr/bin/env python3
"""Check reported totals on Part II's finer grid. The cell sums are inputs."""
from fractions import Fraction as F
from pathlib import Path
import re

import certify_rough as grid


def verify():
    text = Path(__file__).with_name("adaptive-checks.txt").read_text()
    entries = re.findall(r'^k=(\d) .*? upper gain (\d+) lower gain (\d+) / 10\^18$',
                         text, re.MULTILINE)
    assert [int(i) for i, _, _ in entries] == list(range(1, 6))
    gains = [[F(int(row[j]), 10**18) for row in entries] for j in (1, 2)]
    assert all(min(col) >= 0 for col in gains) and gains[1][-1] == 0
    p, P, q, Q = grid.integrate()
    n, unit = grid.N, grid.S

    def endpoint(values, x, sign):
        index = x*n
        i = int(index)
        remainder = index-i
        assert 2*n <= i <= 8*n
        value = (values[i]*(1-remainder)+values[i+1]*remainder)/unit
        return value + sign*F(1, 2*n*n)

    def integral(lo, hi, level, cutoff):
        return (endpoint(lo, level/cutoff, -1)-endpoint(hi, 8*level, 1))/level

    d = F(3, 5)
    # A lower enclosure for the negative of the integral being subtracted.
    def subtract(lo, hi, level, cutoff):
        return (endpoint(lo, 8*level, -1)-endpoint(hi, level/cutoff, 1))/level
    upper_first = integral(p, P, F(47, 77), F(51, 500)) + subtract(p, P, d, F(51, 500))
    lower_first = integral(q, Q, d, F(1, 9)) + subtract(q, Q, F(91, 151), F(1, 9))
    assert upper_first >= gains[0][0] and lower_first >= gains[1][0]
    print("First gains confirmed on grid 1/"+str(n))
    h_lo, h_hi = F(p[8*n]+q[8*n], 2*unit), F(P[8*n]+Q[8*n], 2*unit)
    du = F(P[24*n//5], unit)/d-h_lo-sum(gains[0])
    dl = h_hi-F(q[24*n//5], unit)/d-sum(gains[1])
    assert 0 < du < F('.01') and 0 < dl < F('.01')
    vals = [du, dl, 2*du+du**2, 2*dl+du*dl]
    reported = [F(int(x), 10**12) for x in re.findall(r'<= (\d+) / 10\^12', text)]
    assert len(reported) == 4 and all(x <= y for x, y in zip(vals, reported))
    assert reported[0] < F('.008714') and reported[1] < F('.009947')
    assert reported[2] < F('.017503') and reported[3] < F('.019981')
    assert 2*reported[0]+reported[0]**2 <= reported[2]
    assert 2*reported[1]+reported[0]*reported[1] <= reported[3]
    sums = [int(t) for t in re.findall(r'gain >= (\d+) / 10\^18', text)]
    assert sums == [sum(col)*10**18 for col in gains]
    print("Both mass errors and both transfer errors confirmed.")
    print("The multidimensional gain bounds are taken from the C++ calculation.")


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    verify()
