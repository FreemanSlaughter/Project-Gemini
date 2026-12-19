"""Reconstruct the weighted scores directly and compare CPU and GMP screen logs."""
import argparse
from bisect import bisect_left
from math import prod, log, gcd, isclose
from pathlib import Path
import re
import subprocess

from evaluate import HERE, TEST_START, STEP, N, predictions

W = 359
H = N // 2
TARGET = 42.540184521013998
primes = []
for n in range(2, 16385):
    if all(n % p for p in primes if p*p <= n):
        primes.append(n)
small = [p for p in primes if p <= W]
A = prod(small)


def scalar(line):
    count,*residues = map(int, line.split())
    b = sum(-r * (A//p) * pow(A//p, -1, p)
            for p,r in zip(small, residues, strict=True)) % A
    xs = [x for x in range(N) if gcd(x+b, A) == 1]
    assert len(xs) == count
    cols = [bytearray(b'\x01')*STEP for _ in xs]
    for q in primes[len(small):]:
        inv = pow(A,-1,q)
        first = (-TEST_START - (b%q)*inv) % q
        for x, col in zip(xs, cols):
            j = (first-x*inv) % q
            col[j::q] = bytes(len(range(j, STEP, q)))
    ln = log(b+A*(TEST_START + STEP//2))
    g = int(ln*TARGET)+1
    assert g <= N
    inside = 1 / (ln*prod(1-1/p for p in primes))
    fin = 1-inside
    fout = 1-1/(ln*prod(1-1/p for p in small))
    outer = [[i for i in range(H+1,g) if gcd(b+H-i,A) == 1],
             [i for i in range(H,g) if gcd(b+H+i,A) == 1]]
    for m, bits in enumerate(zip(*cols), TEST_START):
        c = sum(bits)
        if c > 641:
            continue
        ds = [[], []]
        for x, ok in zip(xs,bits):
            if ok:
                ds[x>=H].append(abs(x-H))
        ds[0].reverse()
        prob = fin**c
        for side in [0,1]:
            for j,d in enumerate(ds[side]):
                nout = bisect_left(outer[1-side],g-d)
                prob += fin**(len(ds[1-side])+j) * inside * fout**nout
        yield m, c, prob*1e13


def screen(directory, exe, row, k):
    cmd = [HERE/exe,N,row,TEST_START,1,641,k,2.05]
    p = subprocess.run(list(map(str,cmd)),cwd=directory,
                       text=True,capture_output=True,check=True)
    return p.stdout, re.sub(r' best [0-9.e+-]+s',' best',p.stderr)


def check(directory):
    lines = (directory / 'cover/custom.15200.359').read_text().splitlines()
    print('row coarse selected max_relative_error K tests best_merit emitted')
    for row in range(1,5):
        measured = predictions(directory,row,TEST_START,1,641,32)
        chosen = set()
        error = 0.
        for (m,c,value), actual in zip(scalar(lines[row-1]),measured,strict=True):
            assert (m,c) == tuple(actual[:2])
            assert isclose(value,actual[2],rel_tol=3e-6)
            assert (value>=2.05) == (actual[2]>=2.05)
            error = max(error,abs(value/actual[2]-1))
            if value >= 2.05:
                chosen.add(m)
        for k in (32,48):
            out, stats = screen(directory,'search',row,k)
            assert (out,stats) == screen(directory,'reference',row,k)
            fields = stats.split()
            assert int(fields[2]) == len(chosen)
            assert all(int(s.split()[5]) in chosen for s in out.splitlines())
            print(row,len(measured),len(chosen),f'{error:.5g}',k,
                  fields[4],fields[6],len(out.splitlines()),flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=HERE.parent)
    check(parser.parse_args().root.resolve()/'bigger5')
