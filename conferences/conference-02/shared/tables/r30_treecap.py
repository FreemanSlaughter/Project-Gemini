"""Replay the tree and density constants. Red reduces the bin separation."""
import argparse
from fractions import Fraction as Q
import json
from math import comb, factorial
from pathlib import Path


def rational(v):
    return dict(num=v.numerator, den=v.denominator)


def bins(d):
    # Labelled assignments by number of balls already placed.
    states = {0: (1, 0, 0)}
    for j in range(1, d+1):
        nxt = {}
        for i, (count, a, b) in states.items():
            for c in range(j-i+1):
                ways = comb(d-i, c)
                p, u, v = nxt.get(i+c, (0, 0, 0))
                nxt[i+c] = (p+ways*count, u+ways*(a+Q(count, 2**(j-i-c))),
                            v+ways*(b+Q(c*count, 2**(d-j))))
        states = nxt
    count, a, b = states[d]
    return count, a/count, b/count


def tree(d):
    # 2F = exp(x/2) (x+F), then Lagrange inversion.
    n = d+1
    e = [Q(1, 2**i * factorial(i)) for i in range(n)]
    f = [0]
    first = 0
    ratio = 1
    for j in range(1, n+1):
        f.append(e[j-1]+sum(f[i]*e[j-i] for i in range(1, j)))
        first += j*f[j]*ratio
        ratio *= Q(n-j, n)
    return first-1


def certificate(red):
    R = 2**(12 if red else 14)
    g = Q(5, 6)
    response = (Q(1, 16)-Q(3, 4096)-Q(1, 1024))/2 - Q(6,4096)-Q(4,3*4096)-Q(24,2**22)
    k = Q(86, 1000)
    margins = dict(
        competition=Q(1,128)-Q(64,R),
        tree_exp=Q(5,3)**2-Q(11,4),
        walk=Q(1,2)-(g/(1-g)+g/(2*(1-g)**2)-1+4)/64,
        large=Q(3,4)-Q(1,2048)-Q(2,3),
        planted=Q(1,4)*(1-Q(4,3)/2)-Q(1,64)-Q(1,1024)-Q(1,16),
        equal_sign=2-Q(16,9),
        cutoff=2**160-9*factorial(6)*4**6,
        marked=24-3/(1-Q(3,4))/(1-Q(1,32)),
        endpoint=Q(1,4096)-Q(41,10*2**15),
        response=response-Q(1,64),
        prime=1-Q(3,4096)-Q(2,3*4096)-Q(24,2**22),
        volume=55-7-25*(2-k),
        width=47*k-4,
        cap=2**58-1-64*2**55//16)
    for key,v in margins.items():
        if v<=0:
            raise SystemExit('FAIL: '+key)
    if R*512*4!=2**25 or Q(4,2*2*8*4*4)!=Q(1,2**7):
        raise SystemExit('volume constant')
    cases = []
    for d in range(1, 25):
        count,a,b = bins(d)
        if count != (d+1)**(d-1) or a!=tree(d) or a>=19 or b>=4:
            raise SystemExit(f'bin check failed for {d}')
        cases.append(dict(d=d, count=count, A=rational(a), B=rational(b)))
    return dict(scope='B.6 at one dyadic width, three one-sided tests, zero prime',
                multiplier=rational(2**58), separation=rational(R),
                margins={key:rational(v) for key,v in margins.items()}, bins=cases)


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--red', action='store_true')
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    data = certificate(args.red)
    path = Path(__file__).with_suffix('.json')
    if args.write:
        path.write_text(json.dumps(data,indent=2)+'\n')
    if json.loads(path.read_text())!=data:
        raise SystemExit('replay mismatch')
    print('PASS',len(data['margins']),'margins and',len(data['bins']),'tree comparisons')
