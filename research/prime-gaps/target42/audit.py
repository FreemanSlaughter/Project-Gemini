"""Certify the two greatest catalogue merits via one-sided integer bounds.

Verification by Freeman Slaughter, University of South Florida, fslaughter@usf.edu.
Record credits: Seth Troisi and Mario Vojvoda. Run with Python 3.11 or later.
"""
import argparse
from bisect import bisect_right
import csv
import hashlib
import math
from pathlib import Path
import re
import subprocess
import sys
from decimal import Decimal as D, localcontext

HERE = Path(__file__).resolve().parent
SQL = "0753936be962711f41447c25aa0c9fb85153b8ac746b301a503072e239c62c3c"
MERITS = "994044950ea52cd9a4d864e0d53f775faa9b92651e008458dcd323c5bcf46225"
PREFIX = 'INSERT INTO gaps VALUES('
G = 14282
SECOND = 59724
EXPRESSIONS = {G: "6213645659191*337#/210-7908",
               SECOND: "17440361647223*1439#/2310-21464"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def primes(limit):
    sieve = bytearray([1]) * (limit+1)
    for p in range(2,limit+1):
        if sieve[p]:
            yield p
            if p*p <= limit:
                sieve[p*p::p] = bytes(1+(limit-p*p)//p)


def primorial(t):
    return math.prod(primes(t))


P = 6213645659191 * (primorial(337)//210) - 7908
RUNNER = 17440361647223 * (primorial(1439)//2310) - 21464


def primorial_bounds():
    # Store c,e such that p# >= c*2^e. Discarding low bits always rounds down.
    c,e = 1,0
    bounds = {}
    for p in primes(951109):
        c *= p
        discard = max(c.bit_length()-192, 0)
        c >>= discard
        e += discard
        bounds[p] = c,e
    return bounds, list(bounds)


FORM = re.compile(r'(?:(\d+)\*)?(\d+)#(?:/(\d+)(#)?)?([+-]\d+)')
POWER = re.compile(r'(2|10)\^(\d+)([+-]\d+)')


def lower(expr, bounds):
    """Parse every start as data. Return c,e with 0 < c*2**e <= start."""
    if expr.isdecimal():
        return int(expr[:64]), max(0,len(expr)-64)*33219//10000
    if m := POWER.fullmatch(expr):
        base,n,offset = map(int,m.groups())
        e = (n if base == 2 else n*33219//10000)
        keep = min(64,e)
        c = 1 << keep
        e -= keep
    else:
        m = FORM.fullmatch(expr)
        require(m is not None, f'Unknown start expression {expr}')
        k,p,d,sharp,offset = m.groups()
        values,keys = bounds
        index = bisect_right(keys,int(p))-1
        require(index >= 0 and int(p) <= 951109, f'Bad primorial argument {p}')
        c,e = values[keys[index]]
        divisor = int(d or 1)
        if sharp:
            require(divisor <= 23, 'Unexpected primorial divisor')
            divisor = primorial(divisor)
        keep = min(e,divisor.bit_length()+4)
        c = (int(k or 1)*c << keep) // divisor
        e -= keep
        offset = int(offset)
    # The right shift floors signed offsets, including negative offsets.
    return c + (offset >> e),e


def check_catalogue(records):
    for name,digest in [('allgaps.sql',SQL),('merits.txt',MERITS)]:
        require(hashlib.sha256((records/name).read_bytes()).hexdigest() == digest,
                f'Expected the frozen 2026-12-19 snapshot of {name}')
    listed_scores = {}
    for line in (records/'merits.txt').read_text().splitlines():
        g,merit,*_ = line.split()
        require(int(g) not in listed_scores, f'Duplicate merit entry {g}')
        listed_scores[int(g)] = D(merit)

    require(10**10000 > 1<<33219, 'Bad base-10 conversion bound')
    bounds = primorial_bounds()
    # Write U=ceil(log2(RUNNER**64)). Then RUNNER**64 < 2**U.
    # The new P beats RUNNER if SECOND * log(P) < G * log(RUNNER).
    u = (RUNNER**64).bit_length()
    require(SECOND*(P**64).bit_length() <= G*(u-1), 'Leader comparison failed')
    refined = count = 0
    best = {}
    with (records/'allgaps.sql').open() as source:
        for line in source:
            if not line.startswith(PREFIX):
                continue
            cells, = csv.reader([line[len(PREFIX):].strip()[:-2]],quotechar="'")
            g = int(cells[0])
            require(listed_scores.pop(g) == round(D(cells[7]),4), f'Discrepant score for gap {g}')
            count += 1
            expr = cells[-1].replace(' ','')
            if g in EXPRESSIONS:
                require(expr == EXPRESSIONS[g], f'Unexpected start for {g}')
                best[g] = cells[5],cells[6],cells[7]
                continue
            c,e = lower(expr, bounds)
            require(c > 0 and e >= 0, f'Nonpositive lower bound for gap {g}')
            # x**64 >= 2**v. The inequality g*u <= SECOND*v proves
            # g*log(RUNNER) < SECOND*log(x), without rounding a logarithm.
            v = 64 * (c.bit_length()-1+e)
            if g*u > SECOND*v:
                v = (c**64).bit_length()-1+64*e
                refined += 1
            require(g*u <= SECOND*v, f'Insufficient lower bound at gap {g}')
    require(not listed_scores and count == 130947 and best.keys() == EXPRESSIONS.keys(),
            'Catalogue rows incomplete')
    print('Matched catalogue rows', count)
    print('Starts strictly below the top two in merit', count-2)
    print('Refined integer bounds needed', refined)
    with localcontext() as ctx:
        ctx.prec = 75
        for g,x in [(G,P),(SECOND,RUNNER)]:
            print('Gap',g,*best[g],EXPRESSIONS[g])
            print('Merit',D(g)/D(x).ln())
        print('P',P)
        print('Q',P+G)
        print('ln(P)',D(P).ln())
        print('M*ln(2)',D(G)*D(2).ln()/D(P).ln())
        print('M*ln(10)',D(G)*D(10).ln()/D(P).ln())


def replay(verify):
    tsv = HERE/'14282.tsv'
    with tsv.open() as f:
        require(f.readline().split() == ['gap-v1',str(P),str(G)], 'Wrong proof header')
    subprocess.run([sys.executable,verify/'replay.py',tsv,HERE/'14282.json'],check=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--records', type=Path, default=HERE.parent/'records')
    parser.add_argument('--verify', type=Path, default=HERE.parent/'verify')
    parser.add_argument('--replay', action='store_true', help='validate the incumbent proof with PARI')
    args = parser.parse_args()
    check_catalogue(args.records)
    if args.replay:
        replay(args.verify)
