"""Replay the three Dejan Benko gaps and compare the exact catalogue starts."""
import argparse
import csv
import hashlib
import io
import math
import re
import subprocess
import sys
from decimal import Decimal as D, localcontext
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SOURCES = {17924: 223, 18834: 225, 19966: 166}
SOURCE_SHA256 = '3b01f02d167ab074f3675d8948010e67d66cb02b2daa97e96849d375949330f2'


def expand(expr):
    if expr.isdigit():
        return int(expr)
    parts = re.fullmatch(r'(\d+) \* (\d+)# +/ (\d+) - (\d+)', expr)
    if not parts:
        raise ValueError(f'Unsupported lower endpoint {expr!r}')
    k, bound, d, x = map(int, parts.groups())
    primes = [q for q in range(2, bound+1) if all(q % j for j in range(2, math.isqrt(q)+1))]
    a, r = divmod(k*math.prod(primes), d)
    if r:
        raise ValueError('Inexact primorial division')
    return a-x


def rows(lines):
    candidates = set()
    if lines:
        for text in lines:
            m = re.search(r"verify_gap_candidate\.py (\d+) [\d.]+ (\d+)",text)
            if m:
                candidates.add(tuple(map(int,m.groups())))
        if len(candidates)!=21:
            raise ValueError("Incomplete candidate list")
    wanted = set(SOURCES) | {g for g,p in candidates}
    table = {}
    for line in (ROOT/'records/allgaps.sql').read_text().splitlines():
        start = re.match(r'INSERT INTO gaps VALUES\((\d+),',line)
        if not start or int(start[1]) not in wanted:
            continue
        g = int(start[1])
        fields = next(csv.reader([line.partition('(')[2].removesuffix(');')],quotechar="'"))
        if len(fields) != 10 or g in table:
            raise ValueError(f'Bad catalogue record for {g}')
        table[g] = fields
    merits = {int(g): D(m) for g,m,*_ in map(str.split,(ROOT/'records/merits.txt').read_text().splitlines())}
    if lines:
        improved = {(g,p) for g,p in candidates if p < expand(table[g][-1])}
        found = {(g,int(lines[i-1].split()[3])) for g,i in SOURCES.items()}
        if improved != found:
            raise ValueError("Report comparison differs from published proof set")
        print(f"Compared {len(candidates)} distinct candidates, {len(improved)} improvements")
    for g, number in SOURCES.items():
        _,_,_,_,_,name,year,merit,digits,expression = table[g]
        a = expand(expression)
        old = D(g)/D(a).ln()
        if len(str(a)) != int(digits) or not round(old,4) == D(merit) == merits[g]:
            raise ValueError(f'Inconsistent catalogue for {g}')
        path = HERE/f'{g}.witness'
        with path.open() as f:
            version, lower, gap = next(f).split()
        p = int(lower)
        new = D(g)/D(p).ln()
        if version != 'gap-v1' or int(gap) != g or not 2 < p < a or new <= old:
            raise ValueError(f'Invalid improvement for {g}')
        yield g,p,p+g,f'{new:.18f}',a,f'{old:.18f}',f'{new-old:.18f}',name,year,number


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source',type=Path,help='Check the upstream all_logs.txt as well')
    parser.add_argument('--write',action='store_true',help='Regenerate results.tsv after verification')
    args = parser.parse_args()
    lines = []
    if args.source:
        source = args.source.read_bytes()
        if hashlib.sha256(source).hexdigest() != SOURCE_SHA256:
            raise ValueError('Use the exact version of all_logs.txt in README.md')
        lines = source.decode().splitlines()
    output = io.StringIO()
    w = csv.writer(output,delimiter='\t',lineterminator='\n')
    w.writerow('gap lower_prime upper_prime merit listed_lower listed_merit improvement listed_credit listed_year source_line'.split())
    with localcontext() as ctx:
        ctx.prec = 70
        for row in rows(lines):
            g, p, _, merit, _, old, diff, _, _, number = row
            if args.source:
                cmd, length, m, lower = lines[number-1].split()[:4]
                if (cmd != 'scripts/verify_gap_candidate.py' or int(length) != g
                        or D(m) != round(D(merit),4) or int(lower) != p):
                    raise ValueError(f'Wrong upstream row for {g}')
            replay = subprocess.run([sys.executable,ROOT/'verify/replay.py',
                                     HERE/f'{g}.witness', HERE/f'{g}.cert.json'],
                                    text=True,stdout=subprocess.PIPE,check=True)
            print(f'{g}: {old} -> {merit} (+{diff})')
            print(*replay.stdout.splitlines()[:2],sep='\n')
            w.writerow(row)
    results = HERE/'results.tsv'
    if args.write:
        results.write_text(output.getvalue())
    elif results.read_text() != output.getvalue():
        raise ValueError('The saved results table does not match the proofs')


if __name__ == '__main__':
    main()
