#!/usr/bin/env python3
"""Combine directed cell sums and check the transfer at both cutoffs."""
from fractions import Fraction as F
from pathlib import Path
import re

import certify_fixed as cf
from check_cutoffs import one_mark
from check_product_cancellation import gains, returned
from check_products import model_integral


def low(name, x):
    print(name, '>=', cf.outward(x))


def high(name, x):
    print(name, '<=', cf.outward(x, True))


def transfer():
    old = Path(__file__).with_name('adaptive-checks.txt').read_text()
    new = Path(__file__).with_name('width-checks.txt').read_text()
    prev = re.findall(r'^k=(\d+) .*?upper gain (\d+) lower gain (\d+) / 10\^18$', old, re.M)
    assert [int(k) for k, _, _ in prev] == list(range(1, 6))
    limits = [F(int(x), 10**12) for x in re.findall(r'<= (\d+) / 10\^12', old)]
    errors = []
    for j, name in enumerate(('upper', 'lower')):
        curr = re.findall('^'+name+r' k=(\d+) n=\d+ gain >= (\d+) / 10\^18$', new, re.M)
        assert [int(k) for k, _ in curr] == list(range(3, 6-j))
        base = {row[0]: int(row[1+j]) for row in prev}
        add = sum(max(0, int(v)-base[k]) for k, v in curr)
        print('Improvement in the certified', name, 'gain', add, '/ 10^18')
        errors.append(limits[j]-F(add, 10**18))
    du, dl = errors
    assert du <= F('.00860139') and dl <= F('.00992561')
    assert 0 < du < dl < F('.01')
    high('New lower deficit', dl)
    high('New upper excess', du)
    low('Original transfer lower endpoint', 1-(2+du)*dl)
    high('Original transfer upper endpoint', (1+du)**2)
    return 1-(2+du)*dl, (1+du)**2


def products():
    cf.integrate()
    h, H = cf.mass(6)
    D = F(3, 5)
    u = cf.sieve(6, D)[1]
    start = cf.sieve(F(15, 2), D)[0]
    cost, back = one_mark(6), returned(6)
    extra = gains(6)[1]
    ell = start-cost+back+extra
    t, T = model_integral(False, 6)
    a, A = cf.log_bounds(2)
    b, B = cf.log_bounds(F(5, 2))
    s, S = a+b+t, A+B+T
    w, W = h-1-S, H-1-s
    assert 0 < w <= W and 0 < ell < h <= H < u
    cf.show('Rough mass', h, H)
    cf.show('Two- or three-factor mass', s, S)
    cf.show('Four or more factors', w, W)
    cf.show('Product square density', s*s, S*S)
    high('Upper sieve mass', u)
    low('Initial sieve', start)
    high('One-mark cost', cost)
    low('Large second mark', back)
    low('Level gain', extra)
    low('Lower sieve mass', ell)
    p, m = u-h, H-ell
    emin, emax = -p**2, p*m
    low('Rough covariance', emin)
    high('Rough covariance', emax)
    y0, y1 = emin-p*(1+W), emax+m*(1+W)
    low('One product endpoint covariance', y0)
    high('One product endpoint covariance', y1)
    high('Relative mixed error', max(-y0, y1)/(h*s))
    assert max(-y0, y1)/(h*s) < F('.02874')
    assert y0 > F('-.22201') and y1 < F('.21743')
    assert H*S+y1 < F('7.95')
    floor = h*h+emin-2*u*(1+W)
    cap = H*H+emax-2*ell
    low('Product count less twins', floor)
    high('Product count less twins', cap)
    low('Twins less product integral', s*s-cap)
    high('Twins less product integral', S*S-floor)
    # Global label model, using the rounded Part IV errors.
    a0 = 1+a+b
    g = H-a0
    dp, dm = F('.00860139'), F('.00992561')
    pr = max(p, m)
    mixed_r = (pr*dp+g*dm)/a0
    mixed_R = (p*pr+g*pr)/a0
    artificial = H*H+emax-2*(h-F('.064'))
    high('Model mixed error at 1/8', mixed_r)
    high('Model mixed error at 1/6', mixed_R)
    high('Model product pair coefficient', artificial)
    assert a0 > F('2.609') and 0 < g < F('.760')
    assert mixed_r < F('.0035') and mixed_R < F('.064')
    assert dp*dm+F('.007') < F('.0071')
    assert artificial < F('4.770') and artificial-s*s < F('-.488')
    return floor, cap, s, S


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    lo, hi = transfer()
    floor, cap, s, S = products()
    high('Product floor sufficient for -0.94', cap+hi-F('.94'))
    high('Product integral sufficient for -0.94', cap+hi-F('.94')-s*s)

    assert hi < F('1.017277') and lo > F('.980063')
    assert floor > F('3.68865') and cap < F('4.98889')
    assert s*s-cap > F('.26946') and S*S-floor < F('1.56979')
    assert cap+hi-F('.94') < F('5.06617')
    assert cap+hi-F('.94')-s*s < F('-.19218')
    # Use rounded constants for the scale-density implications.
    for a, boundary, margin in (('.95', '4.98889', '.002'),
                                ('.9521', '5.00617', '.0001'),
                                ('.964', '5.06617', '.00099')):
        x = F(boundary)
        density = (F(a)*s*s-x)/(F('7.95')-x)
        low('Logarithmic proportion at '+a, density)
        assert density > F(margin)
