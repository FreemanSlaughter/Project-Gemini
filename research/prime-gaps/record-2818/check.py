"""Verify the 2,818 gap by Lucas certificates and Fermat's little theorem.

Freeman Slaughter, University of South Florida, fslaughter@usf.edu
Only the Python standard library and lucas.json are needed.
"""
import json
from decimal import Decimal as D, localcontext
from math import gcd, isqrt, prod
from pathlib import Path

P = 875788207098494450686130736906191855537137633
Q = 875788207098494450686130736906191855537140451
G = 2818


def require(condition, message):
    if not condition:
        raise ValueError(message)


def check_primes(proof):
    verified = {2}

    def prove(n):
        if n in verified:
            return
        a, factors = proof[str(n)]
        require(type(a) is int and 1 < a < n, 'Invalid Lucas witness')
        require(all(type(q) is int and type(e) is int and 2 <= q < n
                    and 1 <= e < n.bit_length() for q,e in factors), 'Invalid factor')
        require(prod(q**e for q,e in factors) == n-1, 'Incomplete product')
        require(pow(a,n-1,n) == 1, 'Fermat test failed')
        for q,_ in factors:
            prove(q)
            require(gcd(pow(a,(n-1)//q,n)-1,n) == 1, 'Order test failed')
        verified.add(n)

    prove(P)
    prove(Q)
    require(set(proof) == {str(p) for p in verified if p != 2}, 'Unreferenced proof')
    print(f'Verified {len(verified)-1} Lucas certificates, with 2 as the base case.')


def main():
    require(Q-P == G and P>2 and P%2 == Q%2 == 1, 'Wrong gap')
    check_primes(json.loads(Path(__file__).with_name('lucas.json').read_text()))
    # The even interior integers are all greater than 2.
    for n in range(P+2, Q, 2):
        require(pow(2,n-1,n) != 1, f'Inconclusive Fermat test at P+{n-P}')
    print(f'{G//2} even composites and {G//2-1} odd base-2 Fermat failures.')
    print(f'Consecutive primes\nP = {P}\nQ = {Q}\nGap = {Q-P}')

    primes = [q for q in range(2,98) if all(q%d for d in range(2,isqrt(q)+1))]
    a = prod(primes)
    b = 2006874107448109336735260391474685311
    w = 379857900*a+b
    require(0 <= b < a and w+(-678) == P and w+(2140) == Q, 'CRT mismatch')
    residues = [1, 2, 4, 0, 10, 4, 4, 0, 19, 25, 28, 35, 18, 40, 14, 5, 32, 49, 57, 52, 16, 66, 2, 84, 7]
    require(all(0<=r<q and (b+r)%q == 0 for q,r in zip(primes,residues,strict=True)),
            'Unexpected cover residues')
    window = range(w, w+2820)
    require(sum(gcd(t,a)==1 for t in window)==284, 'Unexpected cover count')
    sieve = prod(q for q in range(2,7001) if all(q%d for d in range(2,isqrt(q)+1)))
    ok = [t for t in window if gcd(t,sieve)==1]
    require(len(ok)==130 and len(ok)<=137, 'Unexpected sieve count')
    center = w+1410
    left = [t for t in ok if t<center][-13:]
    right = [t for t in ok if t>=center][:13]
    require(len(left)==len(right)==13 and all(P<t<Q for t in left+right), 'Prefix failed')
    print('Confirmed cover row 2, multiplier 379857900 and 130 sieve survivors.')
    # Prior starting integer in the 19 December 2026 list.
    old = 8083001535361010126621226066046546624982078809
    require(P<old, 'Earlier example required')
    with localcontext() as ctx:
        ctx.prec = 65
        previous, current = D(G)/D(old).ln(), D(G)/D(P).ln()
        require(round(previous,4) == D('26.6588'), 'Incorrect incumbent merit')
        print(f'Listed lower prime = {old}\nListed merit = {previous:.30f}')
        print(f'New merit = {current:.30f}\nIncrease = {current-previous:.30f}')
        print(f'Percent increase = {(current/previous-1)*100:.12f}%')


if __name__ == '__main__':
    main()
