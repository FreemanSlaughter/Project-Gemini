"""Independent rational bounds and finite checks for shift-parity.tex."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import isqrt, prod

def log_upper(x):
    """Bound log(x) from above by the atanh series for rational x >= 1."""
    assert x >= 1
    y = (x - 1) / (x + 1)
    t = y
    total = F(0)
    for j in range(1, 35, 2):
        total += t / j
        t *= y * y
    return 2 * (total + t / (35 * (1 - y * y)))

def ceil_scaled(x, scale):
    return -(-x.numerator * scale // x.denominator)

def constants():
    # All comparisons use rational numbers. Round the positive integrand
    # upwards before summing, to keep denominators small.
    assert log_upper(F(39, 11)) < F('1.266')
    scale = 10**10
    n = 6000
    assert n % 150 == 0
    total = 0
    for i in range(11 * n // 50, n // 3):
        # The numerator decreases and t(1-t) increases on this interval.
        total += ceil_scaled(log_upper(F(n-2*i, i)) * F(n*n, i*(n-i)), scale)
    assert F(total, n * scale) < F('.284')
    print('Upper bounds for b2 and b3 are 1.266 and', ceil_scaled(F(total, n*scale), 10**6), '/ 1000000')
    e = F(32, 4) * F('.06')**2
    b = F(4**4, 6*24) * F('.12')**3
    reference = 1 - F('1.266') - F('.284') + 2*e + b
    assert reference == F('-.489328')
    base, cost = F('1.857056'), F('.109354')
    assert F('.098938') + F('.010416') == cost
    first = (1-F('.798')) * base/2 - cost
    second = (base + reference - F('.99'))/2 - cost
    assert first == F('.078208656') and second == F('.079510')
    assert min(first, second) > F('.078') > F('1.017503') - F('.94')
    print('Signed reference lower coefficient', reference)
    print('Lower coefficients for T before vanishing errors', first, second)
    dp, dm = F('.00871346'), F('.00994686')
    lo, hi = 1 - 2*dm - dp*dm, 1 + 2*dp + dp**2
    assert lo > F('.980019') and hi < F('1.017503')
    print('Model bounds for -J/M before vanishing errors', lo, hi)

def grouping():
    # Exponents in thousandths. The continuum proof uses the same split
    # with slack for the right endpoint and multiplicative box widths.
    assert F(169,1000) > F(1,6)
    assert F(7,16) < F('.441') and F('.441')+F('.005') < F(9,20)
    count = 0
    for first, second in combinations_with_replacement(range(125, 440), 2):
        if first + 2*second > 1001:
            continue
        exponent = first if first >= 170 else second if second >= 170 else first+second
        assert 169 < exponent < 441
        count += 1
    print('Admissible first-two-exponent grid cases checked', count)

def arithmetic():
    cap = 200000
    spf = list(range(cap+1))
    for q in range(2, isqrt(cap)+1):
        if spf[q] == q:
            for j in range(q*q, cap+1, q):
                if spf[j] == j:
                    spf[j] = q
    def factors(n):
        fs = []
        while n > 1:
            fs.append(spf[n])
            n //= spf[n]
        return fs

    for x in (2000, 20000, cap):
        twins = r = signed = exc = boundary = 0
        for n in range(x//2, x-1):
            if spf[n] != n:
                continue
            fs = factors(n+2)
            if fs[0]**50 < x**11:
                continue
            r += 1
            assert len(fs) <= 4
            g = prod(-1 if p*p <= x else 1 for p in fs)
            signed += g
            twins += len(fs) == 1
            boundary += len(fs) == 2 and fs[-1]**2 <= x
            exc += len(fs) == 4 or (len(fs) == 3 and fs[-1]**2 > x)
        assert 2*(twins + exc + boundary) == r + signed
        print('x, R, Q, twins, positive triples or quadruples, boundary semis', x, r, signed, twins, exc, boundary)

    # Exhaust the shared composite signs in Proposition 3 with a small
    # integer proxy for the logarithmic discrepancy. The prime term
    # cancels when the two signs are added.
    x = 200
    support = {n: factors(n) for n in range(x//2+2, x+1)
               if spf[n]**50 >= x**11}
    primes = {n for n, fs in support.items() if len(fs) == 1}
    composites = set(support) - primes
    small = sorted({q for n in composites for q in support[n]})
    assert max(small) < x//2
    weights = {n: 7*(spf[n-2] == n-2) - 2*(spf[n-2] > 3) for n in support}
    target = sum(abs(weights[n]) for n in primes)
    kernels = {n: prod(q for q in set(support[n]) if support[n].count(q) % 2)
               for n in composites}
    diagonal = sum(weights[n]*weights[m] for n in composites for m in composites
                   if kernels[n] == kernels[m])
    total_sq = 0
    for signs in product((-1, 1), repeat=len(small)):
        mapping = dict(zip(small, signs))
        errors = []
        for orientation in (-1, 1):
            mapping.update({n: orientation*(1 if weights[n] >= 0 else -1)
                            for n in primes})
            errors.append(sum(weights[n]*prod(mapping[q] for q in support[n])
                              for n in support))
        assert errors[1]-errors[0] == 2*target
        total_sq += (errors[1]-target)**2
    assert total_sq == 2**len(small)*diagonal
    print('Shared sign assignments and composite second moment', 2**len(small), diagonal)

    # For each rough pair of odd-parity sites verify the possible two
    # selection events never overlap for a discretized uniform variable.
    rough = {n for n in range(cap//2, cap+1) if spf[n]**8 >= cap//2}
    odd = {n for n in rough if len(factors(n)) % 2}
    pairs = [(n,n+2) for n in rough if n+2 in rough]
    assert len({v for pair in pairs for v in pair}) == 2*len(pairs)
    for l, r in pairs:
        for u in range(1, 100, 2):
            assert not (l in odd and u < 45 and r in odd and 100-u < 45)
    print('Disjoint distance-two blocks, both endpoints odd parity', len(pairs), sum(l in odd and r in odd for l,r in pairs))

if __name__ == '__main__':
    constants()
    grouping()
    arithmetic()
