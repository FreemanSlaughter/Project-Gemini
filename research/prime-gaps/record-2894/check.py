"""Verify the 2,894 gap by Lucas certificates and Fermat's little theorem.

Freeman Slaughter, University of South Florida, fslaughter@usf.edu
Only the Python standard library and lucas.json are needed.
"""
import json
from decimal import Decimal as D, localcontext
from math import gcd, isqrt, prod
from pathlib import Path

P = 775869522725022636956740405609111993658237717
Q = 775869522725022636956740405609111993658240611
G = 2894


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

    primes = [k for k in range(2,98) if all(k%d for d in range(2,isqrt(k)+1))]
    a = prod(primes)
    b = 1304761495701003123521324848171640108
    require(0 <= b < a and 336519909*a + b == P+21 == Q-2873, 'CRT mismatch')
    # Craig Loizides's listed 2021 start, from the 19 December 2026 snapshot.
    old = 9617706002705*(a//30)-1388
    require(a%30 == 0 and P<old, 'Earlier example required')
    with localcontext() as ctx:
        ctx.prec = 65
        previous, current = D(G)/D(old).ln(), D(G)/D(P).ln()
        require(round(previous,4) == D('26.2561'), 'Incorrect incumbent merit')
        print(f'Listed lower prime = {old}\nListed merit = {previous:.30f}')
        print(f'New merit = {current:.30f}\nIncrease = {current-previous:.30f}')
        print(f'Percent increase = {(current/previous-1)*100:.12f}%')


if __name__ == '__main__':
    main()
