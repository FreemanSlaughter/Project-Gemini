#!/usr/bin/env python3
"""Outward bounds for the one-sided composite mark test."""
from fractions import Fraction as F

import certify_fixed as cf


def ceildiv(a, b):
    return -(-a//b)


G = 200000


def exponent(i, tag):
    """Return the total level numerator and denominator for t=i/G."""
    if tag == 'half':
        return 1, 2
    if tag == 'classical':
        return 4, 7
    if 37*i < 7*G:
        return 22, 37
    return min(G+i, 2*G-3*i), 2*G


def check():
    cf.integrate()
    low, high = 0, 0
    costs = dict.fromkeys(['half', 'classical', 'volume10'], 0)
    for i in range(G//8, 272*G//1000):
        # m = integral of h(8(1-t))/(t(1-t)) dt.
        j0 = 8*cf.N*(G-i-1)//G
        j1 = ceildiv(8*cf.N*(G-i), G)
        low += (cf.P_LO[j0]+cf.Q_LO[j0])*G//(2*(i+1)*(G-i-1))
        high += ceildiv((cf.P_HI[j1]+cf.Q_HI[j1])*G, 2*i*(G-i))
        for tag in costs:
            # level(t)-t is decreasing. Use left for P, right in denominator.
            p, q = exponent(i, tag)
            k = ceildiv(8*cf.N*(G*p-q*i), G*q)
            r, s = exponent(i+1, tag)
            costs[tag] += ceildiv(cf.P_HI[k]*G*s, i*(G*r-s*(i+1)))
    m, big_m = F(low, cf.S), F(high, cf.S)
    cf.show('marked mass', m, big_m)
    for tag in costs:
        costs[tag] = F(costs[tag], cf.S)
        print(tag, 'upper cost', cf.outward(costs[tag], True))
    assert m > F('3.49216') and big_m < F('3.49229')
    assert costs['half'] < F('5.10039') and costs['classical'] < F('4.16871')
    assert costs['volume10'] < F('3.90340')
    h, H = cf.mass(8)
    assert H-1 < m
    floors = iter(['-.8314', '-.5661', '-.6927', '-.4274'])
    for loss in (F('.0973'), F('.011053')):
        for tag in ('classical', 'volume10'):
            c_j = h*m-loss*(costs['half']-m)-costs[tag]
            floor = c_j-(H-1)**2
            assert floor > F(next(floors))
            print('loss', str(loss), tag, 'C(c,j)/M >=', cf.outward(c_j),
                  'J/M-H/M >=', cf.outward(floor))
    cf.show('independent mark prediction', (H-1)*(h-1-big_m), (h-1)*(H-1-m))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    check()
