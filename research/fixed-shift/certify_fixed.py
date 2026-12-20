#!/usr/bin/env python3
"""Outward enclosures for the fixed-shift paper. Standard-library arithmetic."""
from array import array
from fractions import Fraction as F

N = 182000  # divisible by 7, 13 and 5
S = 10**14
P_LO, P_HI, Q_LO, Q_HI = (array("q", [x]) * (2*N+1)
                            for x in (2*S, 2*S, 0, 0))


def integrate():
    # On [i/N,(i+1)/N], each numerator increases, the reciprocal decreases.
    for i in range(2*N, 8*N):
        j = i-N
        P_LO.append(P_LO[i] + Q_LO[j]//(j+1))
        P_HI.append(P_HI[i] + (Q_HI[j+1]+j-1)//j)
        Q_LO.append(Q_LO[i] + P_LO[j]//(j+1))
        Q_HI.append(Q_HI[i] + (P_HI[j+1]+j-1)//j)


def value(lo, hi, x):
    i = N*x
    assert int(i) == i
    i = int(i)
    return F(lo[i], S), F(hi[i], S)


def mass(x):
    p = value(P_LO, P_HI, x)
    q = value(Q_LO, Q_HI, x)
    return (p[0]+q[0])/2, (p[1]+q[1])/2


def sieve(u, level):
    return (value(Q_LO, Q_HI, u*level)[0]/level,
            value(P_LO, P_HI, u*level)[1]/level)


def log_bounds(x):
    x = F(x)
    assert 1 <= x <= 4
    t = (x-1)/(x+1)
    lo = sum(2*t**(2*j+1)/(2*j+1) for j in range(32))
    return lo, lo + 2*t**65/(65*(1-t*t))


def outward(x, up=False):
    z = -((-x*10**8)//1) if up else (x*10**8)//1
    sign = '-' if z < 0 else ''
    return f'{sign}{abs(z)//10**8}.{abs(z)%10**8:08d}'


def show(label, lo, hi):
    assert lo <= hi
    print(f'{label:31s} [{outward(lo)}, {outward(hi, True)}]')


def main():
    integrate()
    h, H = mass(8)
    show('h', h, H)
    a, b = sieve(8, F(1, 2))
    minus, plus = H-a, b-h
    err = minus*plus
    assert 0 < minus < F('.0973') and 0 < plus < F('.0973')
    assert err < F('.00947') and plus**2 < F('.00947')
    show('R/M (limiting bounds)', h*h-plus**2, H*H+err)
    assert h*h-plus**2 > F('20.1656') and H*H+err < F('20.1847')
    for t, low, high in [(F(1, 2), '.796', '1.205'),
                         (F(4, 7), '.942', '1.059'),
                         (F(3, 5), '.963', '1.037')]:
        l, u = sieve(8, t)
        if t == F(3,5):
            print('Conditional input for the following two lines')
        show(f'prime-rough level {t}', l, u)
        floor = 1-err-2*(H-l)
        ceiling = 1+plus**2+2*(u-h)
        show(f'(T-J)/M level {t}', floor, ceiling)
        assert floor > F(low) and ceiling < F(high)
    even = value(Q_LO, Q_HI, 8)
    odd = value(P_LO, P_HI, 8)
    e, E = [x/2 for x in even]
    o, O = [x/2 for x in odd]
    assert o > 2
    show('lambda c against r', a*e-b*(O-1), b*E-a*(o-1))
    assert a*e-b*(O-1) > F('4.152') and b*E-a*(o-1) < F('4.8313')
    assert a*e-b*(O-1)-b > F('-.437')
    model_hi = -1 + err + 2*minus
    print('upper bound for odd model J/M', outward(model_hi, True))
    assert model_hi < F('-.796')
    alt_hi = -1 + (1-2/H)*err
    print('upper bound for rough model J/M', outward(alt_hi, True))
    assert alt_hi < F('-.994')
    for t in [F(13, 100), F(1, 7)]:
        u = log_bounds(3*t/(F(1,2)-t))
        ul, uh = 4*u[0], 4*u[1]
        ell = ul*log_bounds(1/t-4)[0]/2
        lo, hi = mass(1/t)
        m, M = h-hi, H-lo
        dm, dp = M-ell, uh-m
        show(f'band {t} mass', m, M)
        print('band errors at most', outward(dm, True), outward(dp, True))
        ratio = max(dm**2, dm*dp)/(m*m)
        print('band relative bound', outward(ratio, True))
        diff = 2*(1+plus)*max(dm, dp) + max(dm**2, dm*dp)
        print('change in coefficient at most', outward(diff, True))
        if t == F(13,100):
            assert m > F('.172738') and M < F('.172775')
            assert dm < F('.03525') and dp < F('.03784')
            assert ratio < F('.045') and diff < F('.085')
        else:
            assert m > F('.56144') and M < F('.56148')
            assert dm < F('.16088') and dp < F('.16785')
            assert diff < F('.396')
    for u, half_bound, bfi_bound in [(6, '-.569', '.097'),
                                     (7, '.401', '.761'),
                                     (8, '.796', '.942')]:
        lo, hi = mass(u)
        a, b = sieve(u, F(1,2))
        low = 1-(hi-a)*(2+b-lo)
        bfi = 1-(hi-a)*(b-lo)-2*(hi-sieve(u, F(4,7))[0])
        print(f'u={u} lower transfer at 1/2, 4/7', outward(low), outward(bfi))
        assert low > F(half_bound) and bfi > F(bfi_bound)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run without -O so that the checks are enabled.')
    main()
