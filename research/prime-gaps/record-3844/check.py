"""Verify the 3,844 gap by Lucas certificates and Fermat's little theorem.

Freeman Slaughter, University of South Florida, fslaughter@usf.edu
Only the Python standard library and lucas.json are needed.
"""
import json
from decimal import Decimal as D, localcontext
from math import gcd, isqrt, prod
from pathlib import Path

P = 30204517755201511406380607821779577423039132139463827302148227
Q = 30204517755201511406380607821779577423039132139463827302152071
G = 3844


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
    b = 5047710951700445470001497956322601607301308106560638
    require(0 <= b < a and 419228767*a + b == P+181 == Q-3663, 'CRT mismatch')
    residues = [0,1,2,0,1,3,10,7,19,18,27,26,3,28,20,15,11,0,58,40,
                18,2,60,88,1,14,75,102,64,101,103,18,80]
    require(all((b+r)%p == 0 for p,r in zip(primes,residues,strict=True)),
            'Unexpected cover residues')
    window = range(P+181, P+181+4450)
    require(sum(gcd(x,a)==1 for x in window)==405, 'Unexpected cover count')
    sieve = prod(k for k in range(2,7001) if all(k%d for d in range(2,isqrt(k)+1)))
    require(sum(gcd(x,sieve)==1 for x in window)==203, 'Unexpected sieve count')
    print('Confirmed cover row 4, multiplier 419228767 and 203 sieve survivors.')
    # Dana Jacobsen's listed 2017 start, from the 19 December 2026 snapshot.
    old = 91908737267*(a//30)-2230
    require(a%30 == 0 and P<old, 'Earlier example required')
    with localcontext() as ctx:
        ctx.prec = 65
        previous, current = D(G)/D(old).ln(), D(G)/D(P).ln()
        require(round(previous,4) == D('26.7777'), 'Incorrect incumbent merit')
        print(f'Listed lower prime = {old}\nListed merit = {previous:.30f}')
        print(f'New merit = {current:.30f}\nIncrease = {current-previous:.30f}')
        print(f'Percent increase = {(current/previous-1)*100:.12f}%')


if __name__ == '__main__':
    main()
