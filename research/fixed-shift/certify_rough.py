#!/usr/bin/env python3
"""Outward bounds for the two-marked rough-pair calculation, using only integers."""
from array import array
from fractions import Fraction as F
from math import factorial

N = 115515  # divisible by 151, 153 and 5
S = N**3


def ceildiv(a, b):
    return -(-a//b)


def integrate():
    p, P, q, Q = (array('q', [v])*(2*N+1) for v in (2*S, 2*S, 0, 0))
    # On [i/N,(i+1)/N] the trapezoid error for either increment
    # is at most N^-3, since the integrand has |second derivative| <= 12.
    for i in range(2*N, 20*N):
        j = i-N
        den = 2*j*(j+1)
        p.append(p[i]+((j+1)*q[j]+j*q[j+1])//den-1)
        P.append(P[i]+ceildiv((j+1)*Q[j]+j*Q[j+1], den)+1)
        q.append(q[i]+((j+1)*p[j]+j*p[j+1])//den-1)
        Q.append(Q[i]+ceildiv((j+1)*P[j]+j*P[j+1], den)+1)
    return p, P, q, Q


def check():
    p, P, q, Q = integrate()
    h_lo = F(p[8*N]+q[8*N], 2*S)
    h_hi = F(P[8*N]+Q[8*N], 2*S)
    assert h_lo > F('4.49167586') and h_hi < F('4.49167588')
    log_upper = 0
    plus = minus = 0
    # Each cell has length 2/N. The logarithm starts at zero and
    # log(1+2/(i+N)) <= 2/(i+N). All sums have denominator S.
    for i in range(6*N, 20*N, 2):
        log_upper += ceildiv(2*S, i+N)
        # Bound the two differences using monotonicity of P, Q, and h.
        dp = 4*P[i//2+1]-p[i]-q[i]  # scaled by 2*S
        dm = P[i+2]+Q[i+2]-4*q[i//2]
        assert min(dp, dm) >= 0
        plus += ceildiv(dp*log_upper, S*i)
        minus += ceildiv(dm*log_upper, S*i)
    tail = F(8, 7)*F(10, 9*factorial(9))
    dp, dm = F(plus, S)+tail, F(minus, S)+tail
    for label, val in [('upper excess', dp), ('lower deficit', dm),
                       ('lower loss', dp*dp), ('upper loss', dp*dm)]:
        print(label, '<=', ceildiv(val.numerator*10**10, val.denominator), '/ 10^10')
    assert dp < F('.011053') and dm < F('.011167')
    assert dp*dp < F('.000123') and dp*dm < F('.000124')
    # Independent endpoint evaluations of the marked integrals.
    def at(v, x):
        i = N*F(x)
        assert i.denominator == 1
        return F(v[int(i)], S)
    d, e = F(91, 151), F(31, 51)
    left = at(q, F(27, 5))/F(3, 5)-(at(Q, 9*d)-at(q, 8*d))/d
    right = at(P, F(28, 5))/F(3, 5)-(at(p, F(28, 3)*e)-at(P, 8*e))/e
    assert left > F('4.47884631') and right < F('4.50329342')
    print('Endpoint method for mixed bounds', 'A > 4.47884631, B < 4.50329342')
    lo = 1-2*(h_hi-left)-dp*dm
    hi = 1+2*(right-h_lo)+dp**2
    assert lo > F('.97421') and hi < F('1.02336')
    assert 2*(F('4.50502164')-h_lo)+dp**2 < F('.0269')
    assert (F('4.50503')-h_lo)*(h_hi-F('4.47831')) < F('.000179')
    assert (F('4.50503')-h_lo)**2 < F('.000179')
    print('Combined transfer (T-J)/M in (0.97421,1.02336) in the limit with slack')
    assert 1-F('13.4')/16/(1-F('.0834'))**2 > 0
    assert 1-F(12)/F('13.4') > F('.10')
    print('Dilation moment implication and positive proportion constants passed')
    return h_lo, h_hi, dp, dm


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled')
    check()
