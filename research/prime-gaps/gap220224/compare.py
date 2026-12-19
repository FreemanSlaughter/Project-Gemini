"""Check the source row, probable-prime logs, decimal endpoints and merit gain."""
import argparse
import csv
import math
import re
import sys
from decimal import Decimal as D, localcontext
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent/'records'
K = 13878
OFFSETS = (-22767, 197457)
BASES = (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53)
G = OFFSETS[1]-OFFSETS[0]


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def incumbent():
    match = f"INSERT INTO gaps VALUES({G},"
    with (SOURCE/'allgaps.sql').open() as f:
        line, = [s for s in f if s.startswith(match)]
    fields = next(csv.reader([line.partition('(')[2].strip()[:-2]],quotechar="'"))
    require(fields[5:7] == ['M.Jansen','2021'], 'Unexpected incumbent')
    require(fields[9].replace(' ','') == '1*40483#/30030-106906', 'Check listed start')
    primes = bytearray([1])*40484
    primes[:2] = bytes(2)
    for i in range(2,math.isqrt(len(primes)-1)+1):
        if primes[i]:
            primes[i*i::i] = bytes(len(primes[i*i::i]))
    start, rem = divmod(math.prod(i for i,v in enumerate(primes) if v),30030)
    start -= 106906
    require(not rem and D(start).adjusted()+1 == int(fields[8]), 'Bad primorial expression')
    with (SOURCE/'merits.txt').open() as f:
        row, = [line.split() for line in f if line.startswith(f'{G} ')]
    require(round(D(G)/D(start).ln(),4) == D(fields[7]) == D(row[1]), 'Listed merit differs')
    return start


def source_row():
    with (SOURCE/'border-10000-14999.txt').open(encoding='latin1') as f:
        row, = [s for s in f if s.startswith(f'{K}\t')]
    require(row.split()[:4] == [str(K), str(OFFSETS[0]), f'{OFFSETS[1]:+d}', f'*{G}']
            and row.count('PK (') == 2, 'Bad World of Numbers offsets or attribution')


def endpoint_logs():
    jobs = [f'10 {K} {x} {a}' for x in OFFSETS for a in BASES]
    require((HERE/'bases').read_text().splitlines() == jobs, 'Wrong base job list')
    lines = (HERE/'bases.log').read_text().splitlines()
    with (HERE/'gmp.log').open() as f:
        require(f.readline().strip() == 'GMP 6.3.0, mpz_probab_prime_p(reps=24)', 'Wrong GMP run')
        for x in OFFSETS:
            require(f.readline().split()[:3] == [f'10^{K}{x:+d}',f'gap={G}','status=1'], 'GMP endpoint failed')
        require(not f.read(), 'Extra GMP data')
    require(len(lines)==len(jobs), 'Wrong number of base tests')
    for job,line in zip(jobs,lines,strict=True):
        _,_,x,a = map(int,job.split())
        m = re.fullmatch(r'10\^13878([+-]\d+) base=(\d+) pass=1 FFT=(\d+) maxerr=(0\.\d+) last64=([a-f\d]{16}) time=[\d.]+s',line)
        require(m and int(m[1])==x and int(m[2])==a and int(m[3])>0
                and D(m[4])<D('0.4') and int(m[5],16) in (1,(x-1)%2**64), 'Bad strong-test result '+line)
    print('Both endpoints passed the archived GMP test and all 16 strong tests per endpoint.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true',help='Write both decimal endpoints in primes.txt')
    args = parser.parse_args()
    if hasattr(sys,'set_int_max_str_digits'):
        sys.set_int_max_str_digits(20000)
    source_row()
    endpoint_logs()
    p,q = [10**K+x for x in OFFSETS]
    text = f'{p}\n{q}\n'
    if args.write:
        (HERE/'primes.txt').write_text(text)
    require((HERE/'primes.txt').read_text()==text, 'Wrong decimal endpoints')
    with localcontext() as ctx:
        ctx.prec = 64
        old = incumbent()
        require(old>p and q-p==G,'Earlier starting point required')
        a,b = D(G)/D(old).ln(),D(G)/D(p).ln()
        print(f'Gap {G}, starting digits {len(str(old))} -> {len(str(p))}')
        print(f'Merit {a:.18f} -> {b:.18f}, gain {b-a:.18f} ({100*(b/a-1):.9f}%)')


if __name__=='__main__':
    main()
