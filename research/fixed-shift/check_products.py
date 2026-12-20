#!/usr/bin/env python3
"""Directed arithmetic for product-tests.tex. Run with python3 -B check_products.py."""
from fractions import Fraction as F

import certify_fixed as cf

G = 200000             # marked-prime mesh denominator
N = 600000             # model integrals, divisible by 3, 5 and 8
S = cf.S


def ceildiv(a, b):
    assert b > 0
    return -(-a // b)


def mark_cost(end, adaptive):
    """Upper rectangles. w(i) is d(i/G)-i/G in units of 1/(qG)."""
    if adaptive:
        q = 10

        def w(i):
            return max(6*G-10*i, 5*(G-i))
    else:
        q = 7

        def w(i):
            return 4*G-7*i

    total = 0
    for i in range(G//8, G//end):
        left, right = w(i), w(i+1)
        assert left >= right > 0 and 8*right >= q*G
        j = ceildiv(8*cf.N*left, q*G)
        total += ceildiv(cf.P_HI[j]*q*G, i*right)
    return F(total, S)


def model_integral(double_mark, start=5):
    """Decreasing integrands. Enclose log(A/B) by summing reciprocals."""
    lo, hi = (N//8, N//4) if double_mark else (N//start, N//3)
    # For A >= B, log(A/B) lies between H_A-H_B and H_(A-1)-H_(B-1).
    # Store a prefix with each term rounded down. A difference of prefixes
    # has lost at most one unit per summand in the difference.
    prefix = [0]
    for i in range(1, N+1):
        prefix.append(prefix[-1] + S//i)

    def log_ratio(a, b):
        assert 1 <= b <= a <= N
        return prefix[a]-prefix[b], prefix[a-1]-prefix[b-1]+(a-b)

    lower = upper = 0
    for i in range(lo, hi+1):
        # log((1-2u)/u), plus log(1/(3-4u)) for the double mark.
        l, h = log_ratio(N-2*i, i)
        if double_mark:
            x, y = log_ratio(3*N//4-i, N//4)
            l, h = l-y, h-x
        denom = i*(N-i)
        if i > lo:
            lower += max(0, l)*N//denom
        if i < hi:
            upper += ceildiv(h*N, denom)
    return F(lower, S), F(upper, S)


def check():
    assert G % 40 == 0 and N % 120 == 0
    cf.integrate()
    h, H = cf.mass(8)
    h5, H5 = cf.mass(5)
    h4, H4 = cf.mass(4)
    for k in (4, 5, 8):
        cf.show('H(%d)' % k, *cf.mass(k))
    assert h > F('4.491666') and H < F('4.491686') and H5 < F('2.807277')
    u = mark_cost(5, False)
    v = mark_cost(4, True)
    print('U(1/5, 4/7) <=', cf.outward(u, True))
    print('U(1/4, variable) <=', cf.outward(v, True))
    assert u < F('2.33830') and v < F('3.40537')

    # The analytic constants below are inputs from Part II, not recomputed.
    rough_loss, mixed_upper = F('.000123'), F('4.50332')
    plus, minus = F('.011053'), F('.011167')
    a = F(1, 5)
    four = (1-4*a)**3 / (144*a**3*(1-3*a))
    assert four == F(5, 288)
    cost = (H+plus)*four
    assert cost < F('.07818')
    print('four-factor cost <=', cf.outward(cost, True))
    base = 2*h-1-rough_loss-mixed_upper
    band = (h-minus)*(h-H5)-u
    assert h > H5 and h > minus
    floors = (base-u-cost, base-v, band-(H-1)**2)
    shifts = (-2, -1, F('6.044'))
    for i, (floor, shift, bound) in enumerate(zip(floors, shifts,
            ('1.06340', '.07451', '-6.98327')), 1):
        assert floor > F(bound) and F(bound)+shift > F('-.94')
        print('test', i, 'constant >=', cf.outward(floor),
              'at threshold >=', cf.outward(floor+shift))
    print('test 3 required count / M <=', cf.outward(-floors[2]-F('.94'), True))

    # These are predictions under independence only.
    b, B = cf.log_bounds(4)
    c, C = model_integral(False)
    d, D = model_integral(True)
    cf.show('triple mass at 1/5', c, C)
    cf.show('double-mark triple mass', d, D)
    models = ((b+c, B+C), (h4-1-D, H4-1-d), ((h-1)*(b+c), (H-1)*(B+C)))
    for i, ((l, r), (a, z)) in enumerate(zip(models, (
            ('1.7923', '1.7925'), ('.8675', '.8678'), ('6.2582', '6.2587'))), 1):
        cf.show('independence model %d' % i, l, r)
        assert F(a) < l <= r < F(z)
    print('Directed checks passed. All three count hypotheses remain open.')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    check()
