"""Directed estimates and finite exchange tests for thin-model.tex. Python 3.9+."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from math import factorial, isqrt, prod


def log_lower(x, terms=10):
    """Positive terms of 2 atanh((x-1)/(x+1))."""
    assert x >= 1
    y = (x-1)/(x+1)
    return 2*sum(y**i / i for i in range(1, 2*terms, 2))


def down(x, digits=8):
    z = 10**digits
    return f'{int(x*z)//z}.{int(x*z)%z:0{digits}d}'


def constants():
    mass = []
    for k in (4, 5):
        vertex = F(1, 6)**(k-1)*(1-F(k-1, 6))
        mass.append((1-F(k, 6))**(k-1)/(factorial(k)*factorial(k-1)*vertex))
    assert mass == [F(1, 9), F(1, 960)]
    surplus = 4*(log_lower(F(2), 24)*log_lower(F(5), 24)-1-sum(mass))
    assert surplus > F('.013')
    print('Local surplus coefficient >=', down(surplus))

    # Decreasing integrand on [1/8,1/6]. Right endpoints and a lower
    # logarithm from H_a-H_b <= log(a/b), with each term rounded down.
    n, scale = 96000, 10**13
    prefix = [0]
    for i in range(1, n+1):
        prefix.append(prefix[-1] + scale//i)
    total = 0
    for i in range(n//8+1, n//6+1):
        a, b = n-4*i, 2*i
        assert a >= b > 0
        total += 2*n*(prefix[a]-prefix[b])//(i*(n//2-i))
    integral = F(total, scale)
    assert integral > F('.5885') and 2*integral > F('1.177')
    print('Each orientation, integral >=', down(integral))

    # Part IV constants as inputs. Strict margins absorb the o(1) terms.
    for target, row in [('0', ('1.81', '3.31', '10.96')),
                        ('.017277', ('1.79', '3.23', '10.49')),
                        ('.077277', ('1.73', '3.00', '9.01'))]:
        ratio = (F('3.19521842')-F(target))/F('2.36877')
        powers = [ratio**k for k in (2, 4, 8)]
        assert all(F(v) < p for v, p in zip(row, powers))
        print('T/M target', target, 'critical powers >=', *(down(p) for p in powers))


def exchange(x):
    """Run the actual two constructions on one interval, including both directions."""
    end = 2*x
    least = list(range(end+1))
    for p in range(2, isqrt(end)+1):
        if least[p] == p:
            for i in range(p*p, end+1, p):
                if least[i] == i:
                    least[i] = p
    omega = bytearray(end+1)
    for i in range(2, end+1):
        omega[i] = omega[i//least[i]]+1
    sites = range(x, end+1)
    f = {n for n in sites if omega[n] == 1}
    r = {n for n in sites if least[n]**8 >= x}
    R = {n for n in r if least[n]**6 >= x}
    Q = {n for n in R if omega[n] == 2}
    S = {n for n in R if omega[n] in (2, 3)}
    edges = [(n, n+2) for n in sorted(r) if n+2 in r]
    assert len({m for e in edges for m in e}) == 2*len(edges)
    twins = [n for n, m in edges if n in f and m in f]
    t = len(twins)
    assert t > 0

    def count(A, B):
        return sum(n in A and m in B for n, m in edges)

    # Theorem 1, one cell with the stricter block threshold and modulus 30.
    supplies = defaultdict(list)
    for n, m in edges:
        if n in Q and m in S and min(least[n], least[m])**6 >= end:
            supplies[n % 30].append(n)
    g = f.copy()
    for n in twins:
        g.remove(n)
        g.add(supplies[n % 30].pop())
    assert g <= R and len(g ^ f) == 2*t and count(g, g) == 0
    assert Counter(n % 30 for n in g) == Counter(n % 30 for n in f)
    for A in (r, R):
        assert count(g, A) == count(f, A) and count(A, g) == count(A, f)
    Sg = (S | f)-g
    assert count(Sg, Sg) == count(S, S)-t

    # Theorem 2. Record matching edge pairs by their common least prime.
    repairs = []
    for side in (0, 1):
        prime, semi = defaultdict(list), defaultdict(list)
        for e in edges:
            i, j = e[side], e[1-side]
            if i in R:
                continue
            if j in f:
                prime[least[i]].append((i, j))
            if j in Q:
                semi[least[i]].append(j)
        repairs.append([(i, j, k) for p in sorted(prime)
                        for (i, j), k in zip(prime[p], semi[p])])
    g = f.copy()
    for ix, n in enumerate(twins):
        side = ix % 2
        i, j, k = repairs[side][ix//2]
        g.difference_update((n+2*side, j))
        g.update((i, k))
    assert len(g) == len(f) and len(g ^ f) == 4*t and g <= r
    assert count(g, g) == 0 and len(g-f) == 2*t

    def profiles(A, side):
        return Counter(0 if e[1-side] in f else least[e[1-side]]
                       for e in edges if e[side] in A)

    for side in (0, 1):
        assert profiles(g, side) == profiles(f, side)
    # Check the factorial-moment inequality in rational units, stripping
    # the common multiplier S_2/log X off the reference sizes.
    sizes = Counter(least[n] for n in R-f)
    a = Counter(least[n] for n in R-f if n-2 in f)
    assert sum(a.values()) == count(f, R)-t
    for k in (2, 4, 8):
        total = sum(F(prod(v-i for i in range(k)), sizes[p]**(k-1))
                    for p, v in a.items())
        assert max(0, sum(a.values())-(k-1)*len(sizes))**k <= total*sum(sizes.values())**(k-1)
    print('X', x, 'T', t, 'edits', 2*t, 4*t, 'left/right capacities',
          len(repairs[0]), len(repairs[1]), 'divisor classes', len(sizes))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    constants()
    for x in (2**18, 10**6):
        exchange(x)
