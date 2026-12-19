"""Verify the 4,266 gap by Lucas certificates and Fermat's little theorem.

Freeman Slaughter, University of South Florida, fslaughter@usf.edu
Only the Python standard library and lucas.json are needed.
"""
import json
from decimal import Decimal as D, localcontext
from math import gcd, isqrt, prod
from pathlib import Path

P = 23551312167636006257383281558685260235803052522916282348313521
Q = 23551312167636006257383281558685260235803052522916282348317787
G = 4266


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

    primes = [k for k in range(2,138) if all(k%d for d in range(2,isqrt(k)+1))]
    a = prod(primes)
    b = 63310695301602710679030829818648783170230094227510980
    require(0 <= b < a and 326884462*a + b == P+679 == Q-3587, 'CRT mismatch')
    # Dana Jacobsen's listed 2017 start, from the 19 December 2026 snapshot.
    old = 77568827299*(a*139//30)-1436
    require(a%30 == 0 and P<old, 'Earlier example required')
    with localcontext() as ctx:
        ctx.prec = 65
        previous, current = D(G)/D(old).ln(), D(G)/D(P).ln()
        require(round(previous,4) == D('28.7627'), 'Incorrect incumbent merit')
        print(f'Listed lower prime = {old}\nListed merit = {previous:.30f}')
        print(f'New merit = {current:.30f}\nIncrease = {current-previous:.30f}')
        print(f'Percent increase = {(current/previous-1)*100:.12f}%')


if __name__ == '__main__':
    main()
