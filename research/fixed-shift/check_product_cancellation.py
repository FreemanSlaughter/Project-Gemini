#!/usr/bin/env python3
"""Closed boxes and directed sums for product-cancellation.tex, standard library."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement

import certify_fixed as cf
from certify_transfer import covers, ceildiv
from check_cutoffs import one_mark
from check_products import model_integral

# Normalized A, first slot range, all in thousandths. Later slots <= 1.
ROWS = ((4560, 1070, 1470), (4600, 1110, 1450), (4660, 1165, 1440),
        (4680, 1200, 1320), (4680, 1370, 1420), (4700, 1230, 1290), (4700, 1380, 1410))
N = 33600
S = cf.S


def packing(d, lo, hi):
    # As in certify_transfer.verify_boxes but the second slot has a separate cap.
    h = 5000-d
    def visit(a, b):
        b = list(b)
        k = len(a)
        for i in range(k):
            if i:
                b[i] = min(b[i], b[i-1])
            for j in range(1, k, 2):
                if j < i:
                    continue
                room = d-sum(a[:j])
                cap = ceildiv(room, 3) if i == j else room+a[i]-3*a[j]
                b[i] = min(b[i], cap)
            if b[i] < a[i]:
                return 1
        if covers(tuple(b)):
            return 1
        i = max(range(k), key=lambda j: b[j]-a[j])
        assert b[i]-a[i] >= 2
        mid = (a[i]+b[i])//2
        upper = [max(t, mid) if j <= i else t for j, t in enumerate(a)]
        return visit(upper, b)+visit(a, b[:i]+[mid]+b[i+1:])

    assert 1000 <= lo <= hi <= 1500
    k = 3
    leaves = []
    while k % 2 or lo+(k+1)*h < d:
        leaves.append(visit([lo]+[h]*(k-1), [hi]+[1000]*(k-1)))
        k += 1
    print('Row', d, lo, hi, 'leaves', *leaves)


def expansions():
    # 0 is below the inner cutoff, 1..7 in the band, 8 above.
    trials = 0
    for k in range(1, 10):
        for x in combinations_with_replacement(range(9), k):
            band = sorted(set(x).intersection(range(1, 8)))
            value = (1-len(band))*int(x[0] >= 1)
            value += sum(x[0] >= u for u, t in combinations(band, 2))
            assert value == int(x[0] >= 8)
            trials += 1
    print('Two-mark identities checked', trials)


def returned(end=5):
    # u >= 2/15. D=1-3u. Keep whole squares with t>u.
    total = 0
    for j in range(2*N//15, N//7+1):
        for i in range(j+1, min(N//end, N-6*j)):
            assert i < N//5
            s = cf.N*(N-4*j-i-5)//(j+1)
            if s > 2*cf.N:
                total += cf.Q_LO[s]*N//((i+1)*(j+1)*(N-4*j-i))
    return F(total, S)


def gains(end=5):
    # t in [i,i+1]/N, u in [j,j+1]/N. Levels in 1/(2N) units.
    # Enforce the first slot lower bound by rounding its required
    # level up. Round the cap on the admissible level down.
    baseline = 6*N//5
    pair, combined = 0, 0
    for i in range(3*N//40+1, N//end):
        choices = []
        for d, lo, hi in ROWS:
            bottom = max(baseline, 2*N-(6000*i)//lo)
            cap = min(2*N*d//(d+3000), 2*N-ceildiv(6000*(i+1), hi))
            if cap >= bottom:
                choices.append((bottom, cap))
        for j in range(3*N//40, min(i, 2*N//15)):
            v = i+j
            middle = max(baseline, min(N+v, 2*N-3*(v+2)))
            best = middle
            for bottom, cap in choices:
                level = min(cap, 2*N-6*(j+1))
                if level >= bottom:
                    best = max(best, level)
            if best == baseline:
                continue
            r = baseline-2*v
            assert r > 4*j
            high = cf.Q_HI[ceildiv(cf.N*r, 2*j)]
            # Minimum gain at lower t,u. Bound 1/(tu) separately.
            def gain(d):
                if d == baseline:
                    return 0
                b = d-2*v
                low = cf.Q_LO[cf.N*b//(2*j)]
                return max(0, 2*N*(r*low-b*high)//(r*b*(i+1)*(j+1)))
            x = gain(middle)
            pair += x
            combined += x if best == middle else max(x, gain(best))
    return F(pair, S), F(combined, S)


def check():
    assert N % 120 == 0
    expansions()
    for row in ROWS:
        packing(*row)
    cf.integrate()
    h, H = cf.mass(8)
    b, B = cf.mass(5)
    start = cf.sieve(F(15, 2), F(3, 5))[0]
    cost, back = one_mark(), returned()
    pair, extra = gains()
    rough = start-cost+back+extra
    tl, th = model_integral(False)
    sl, sh = cf.log_bounds(4)
    m, M = b-1-sh-th, B-1-sl-tl
    assert 0 < m <= M
    fee = F(10, 3)*M
    count = rough-fee
    dp, dm = F('.008714'), F('.009947')
    cross = dp*(B-rough)
    # J/M >= C(c,S)/M + 2h-1 - d_+^2 - h - d_+
    #                      - h H(5) - cross + (h-d_-)m4 + count
    shift = h-1-dp**2-dp-H*B-cross+(h-dm)*m+count
    first = count-F('.077503')
    second = -F('.94')-shift
    def lower(label, x):
        print(label, '>=', cf.outward(x))
    def upper(label, x):
        print(label, '<=', cf.outward(x, True))
    lower('Initial term', start)
    upper('One-mark cost', cost)
    lower('Large second mark', back)
    lower('Gain using only the middle group for both marks', pair)
    lower('Gain with all rows', extra)
    lower('Prime with rough successor', rough)
    cf.show('Four-factor mass', m, M)
    upper('Switched four-factor cost', fee)
    lower('Prime with prime or product', count)
    upper('Mixed rough excess', cross)
    lower('Constant added to composite count', shift)
    lower('Permitted prime-to-product ceiling', first)
    upper('Required composite-to-product floor', second)
    # Upper sieve for the prime and product cluster, then price its
    # contribution to the composite count through the mixed rough error.
    ceiling = F(10, 3)
    raw = h*b-dp*(ceiling-b)-(H+dp)*(1+M)-ceiling
    lower('Unconditional composite-to-product floor', raw)
    assert raw > F('4.7039') and count > F('2.27918')
    assert first > F('2.2016') and second < F('5.8449')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    check()
