"""Exact checks for complementary divisor counts in Paper 03.
Usage: python3 -I verify_capped.py [output.json]. No LP solver needed.
The asymptotic progression and linear sieve estimates are paper inputs.
"""
import json
import sys
from fractions import Fraction as Q
from math import comb, perm
from pathlib import Path


def sieve_bounds(num=52, den=9, order=16):
    # Coefficients and uniform error for t F(t)/K or t f(t)/K,
    # t=(i+x)/den, 0 <= x <= 1, K=2 exp(gamma).
    U, L = {}, {}
    for i in range(den, 2*num):
        for initial_end, arr, other in ((3*den, U, L), (2*den, L, U)):
            if i < initial_end:
                arr[i] = ([Q(int(arr is U))] + [Q(0)]*order, Q(0))
                continue
            prev, delta = arr[i-1]
            rhs, eps = other[i-den]
            v = [sum(prev)]
            for j in range(order):
                v.append((rhs[j]-j*v[j])/((j+1)*(i-den)))
            residual = abs(order*v[-1]-rhs[-1])
            err = delta + (eps+residual)/(i-den)
            arr[i] = v, err

    def enclosure(arr, index):
        p, e = arr[index-1]
        return (sum(p)-e)*den/index, (sum(p)+e)*den/index

    return enclosure(L, num)[0], enclosure(U, num)[1], enclosure(U, 2*num)[1]


def delay():
    lo, single, double = sieve_bounds()
    assert lo > 0
    assert single < lo*Q('1.000403')
    assert double < lo*Q('1.000200463')


def bin_masses():
    scale, bins = 10**9, 512

    def logceil(a, b):
        assert b <= a <= 6*b
        v = Q(a-b, a+b)
        upper = 2*sum(v**(2*i+1)/(2*i+1) for i in range(50))
        upper += 2*v**101/(101*(1-v*v))
        return -(-upper*scale//1)

    # Positive-index bin masses, with the constant term added below.
    w = [0]+[logceil(i+1, i) for i in range(1, bins)]
    powers = [[1]+[0]*bins]
    for _ in range(15):
        row = [0]*(bins+1)
        for j, x in enumerate(powers[-1]):
            if x:
                for i in range(1, min(bins, bins+1-j)):
                    row[i+j] += x*w[i]
        powers.append(row)

    def mass(t, k):
        zero = logceil(t, 2*bins)
        num = sum(comb(k,j)*sum(powers[j])*zero**(k-j) for j in range(k+1))
        return Q(num, scale**k)

    return mass


def run():
    delay()
    mass = bin_masses()
    s = Q(52,9)
    m = Q('2.0071443')
    doc = json.loads(Path(__file__).with_name('r22orbit5_10.json').read_text())
    assert Q(int(doc['M']['num']), int(doc['M']['den'])) > m
    data = dict(depth=s, moment=m, single=Q('1.000403'), double=Q('1.000200463'))
    for t,k in [(3440,14),(3441,13),(3449,12),(3510,11),(4300,10)]:
        theta = Q(1,2)-s/t-Q(1,10**8)
        assert theta+s/t < Q(1,2) and Q(1,2)+theta+s/t < 1
        assert theta < (1-2*s/t)/2
        tail = sum(mass(t,j)/perm(2*k+1,j) for j in (k,k+1))
        cap = Q(-(-tail*10**11//1),10**11)
        gap = theta*m-data['double']-2*data['single']*cap
        assert gap > 0
        print(t,2*k-1,cap*10**11,gap*10**8//1)
        data.update({f'{t}_{key}':v for key,v in
                     [('theta',theta),('k',Q(k)),('b0',Q(2*k-1)),('cap',cap),
                      ('gap',gap),('Lk',mass(t,k)),('Lnext',mass(t,k+1))]})
    return dict(tier='Exact rational checks in Python, no external packages',
                framework='Paper 03, ordinary weight through square root, doubled B depth',
                note='Ink degree-ten quotient is input. Sieve estimates are analytic inputs.',
                rationals={key:dict(num=str(v.numerator), den=str(v.denominator))
                           for key,v in data.items()})


if __name__=='__main__':
    result = run()
    if len(sys.argv)==2:
        Path(sys.argv[1]).write_text(json.dumps(result,indent=2)+'\n')
