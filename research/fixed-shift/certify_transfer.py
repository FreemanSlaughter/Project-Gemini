#!/usr/bin/env python3
"""Packing for two marked sieve weights and directed bounds for the transfer.

Uses the recurrence implementation of certify_fixed.py.  The continuous
box test adapts the method in ../10-parity-bounds/tenthpacking_check.py.
"""
from fractions import Fraction as F
from functools import lru_cache

import certify_fixed as cf

B = 1000   # units per normalized logarithm


def ceildiv(a, b):
    return -(-a // b)


@lru_cache(maxsize=8192)
def covers(slots):
    """Do the upper endpoints fit (m, 2, 3-m) throughout 0 <= m <= 3/2?"""
    # Cover from the current right edge. A closed interval [a,3-c]
    # extending the cover must have a <= edge. Maximize its upper end.
    edge = 0
    while edge < 3*B//2:
        best = edge

        def extend(i, a, b, c):
            nonlocal best
            if a > edge or b > 2*B or 3*B-c <= best or best >= 3*B//2:
                return
            if i == len(slots):
                best = 3*B-c
                return
            p = slots[i]
            extend(i+1, a+p, b, c)
            extend(i+1, a, b+p, c)
            extend(i+1, a, b, c+p)

        extend(0, 0, 0, 0)
        if best == edge:
            return False
        edge = best
    return True


def verify_boxes(d, odd, lo, hi, k):
    """Verify every feasible prefix of length k, including closed boundaries."""
    cubic = range(0 if odd else 1, k, 2)   # zero-based indices

    def visit(a, b):
        b = list(b)
        for i in range(k):
            if i:
                b[i] = min(b[i], b[i-1])
            for j in cubic:
                if j < i:
                    continue
                rem = d-sum(a[:j])
                cap = ceildiv(rem, 3) if j == i else rem+a[i]-3*a[j]
                b[i] = min(b[i], cap)
            if b[i] < a[i]:
                return 1
        if covers(tuple(b)):
            return 1
        i = max(range(k), key=lambda j: b[j]-a[j])
        assert b[i]-a[i] >= 2, (d, k, a, b)
        mid = (a[i]+b[i])//2
        # Both children include the split point. Decreasing order raises
        # the lower endpoints of the earlier slots in the upper child.
        upper = [max(t, mid) if j <= i else t for j, t in enumerate(a)]
        return visit(upper, b) + visit(a, b[:i]+[mid]+b[i+1:])

    return visit([lo] + [5*B-d]*(k-1), [hi]*k)


def certify_packing():
    # Unmarked lower support is proved by hand in the paper.
    for d, odd, lo, hi, first_impossible, alpha in [
        (4500, True, 500, 960, 7, None),
        (4550, False, 838, 950, 8, F(1, 9)),
        (4650, True, 800, 960, 11, F(3, 28)),
    ]:
        h = 5*B-d
        assert lo >= h and hi < B
        assert (d+3*B)/8 < hi  # strict room for the exponent loss
        if alpha is None:
            assert lo == h
        else:
            assert lo < alpha*(d+3*B)
        assert first_impossible % 2 == int(odd)
        assert lo + (first_impossible+1)*h >= d
        counts = [verify_boxes(d, odd, lo, hi, k) for k in range(3, first_impossible)]
        print('Packing', d, 'odd' if odd else 'even', 'leaves for k >= 3', counts)


def subtraction(level, start, upper, cells=20000):
    """Outward bound on the subtracted integral from start to 1/8."""
    p, q = level.numerator, level.denominator
    l, r = start.numerator, start.denominator
    n, width = 8*r*cells, r-8*l
    total = 0
    assert 0 < start < F(1, 8) < level/2
    values = cf.P_HI if upper else cf.Q_LO
    for j in range(cells):
        # Both integrands decrease. The left endpoint bounds the upper sum.
        i = 8*l*cells + width*(j + int(not upper))  # t = i/n
        arg = cf.N*(p*n-q*i)  # sieve argument in grid units, divided by qi
        idx = ceildiv(arg, q*i) if upper else arg//(q*i)
        assert 2*cf.N <= idx <= 8*cf.N
        top = values[idx]*n*n*q
        bot = i*(n*p-q*i)
        total += ceildiv(top, bot) if upper else top//bot
    return F(total*width, n*cf.S)


def certify_transfer():
    cf.integrate()
    h, H = cf.mass(8)
    a, b = cf.sieve(8, F(1, 2))
    low0, high0 = cf.sieve(8, F(3, 5))
    low_start = cf.sieve(9, F(3, 5))[0]
    high_start = cf.sieve(F(28, 3), F(3, 5))[1]
    cost = subtraction(F(91, 151), F(1, 9), True)
    saving = subtraction(F(31, 51), F(3, 28), False)
    low, high = low_start-cost, high_start-saving
    assert low > F('4.47883346') and high < F('4.50331058')
    assert low0 > F('4.47831') and high0 < F('4.50503')
    cf.show('plain level 3/5 mixed counts', low0, high0)
    print('Lower start >=', cf.outward(low_start), 'cost <=', cf.outward(cost, True))
    print('Upper start <=', cf.outward(high_start, True), 'saving >=', cf.outward(saving))
    cf.show('marked mixed counts', low, high)
    plus, minus = b-h, H-a
    for label, left, right in [('plain', low0, high0), ('marked', low, high)]:
        floor = 1-plus*minus-2*(H-left)
        ceiling = 1+plus**2+2*(right-h)
        cf.show('(T-J)/M '+label, floor, ceiling)
        if label == 'plain':
            assert floor > F('.9638') and ceiling < F('1.0362')
        else:
            assert floor > F('.9648') and ceiling < F('1.0328')
            cf.show('boundary for T/M at J/M=-.94', floor-F('.94'), ceiling-F('.94'))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    certify_packing()
    certify_transfer()
