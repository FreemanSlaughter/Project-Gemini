"""Validate the new search coordinates, replay the proofs, and compare exact starts."""
import argparse
import csv
import io
import math
import re
import subprocess
import sys
from decimal import Decimal as D, getcontext
from pathlib import Path

getcontext().prec = 64
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
VERIFY = ROOT/"verify"
RUNS = {
    # tag prefix: P, window length, first multiplier, blocks, row -> cutoff
    'd': (137, 3950, 15000000, 42500, {1:182, 2:181, 3:182, 4:182, 5:183, 6:183}),
    't': (137, 3950, 15000000, 27000, {7:181, 8:182}),
    'm': (97, 2850, 154761000, 28336, {1:134, 2:135, 9:136, 3:134, 6:135, 10:135, 4:135, 5:134, 8:135, 7:134, 12:135, 13:137, 14:137, 15:135, 16:135}),
}
PRIMES = [p for p in range(2,7001) if all(p % q for q in range(2,math.isqrt(p)+1))]
BATCH = 16384


def expand(expr):
    t = expr.replace(' ', '')
    if t.isdecimal():
        return int(t)
    power = re.fullmatch(r'(\d+)\^(\d+)([+-]\d+)', t)
    if power:
        return int(power[1])**int(power[2])+int(power[3])
    m = re.fullmatch(r'(\d+)\*(\d+)#(?:/(\d+))?([+-]\d+)', t)
    if not m or int(m[2]) > PRIMES[-1]:
        raise ValueError(f'Unsupported catalogue expression {expr}')
    a = int(m[1])*math.prod(p for p in PRIMES if p<=int(m[2]))
    b, rem = divmod(a,int(m[3] or '1'))
    if rem:
        raise ValueError('Inexact primorial division')
    return b + int(m[4])


def catalogue():
    source = ROOT/'records'
    scores = {int(g):D(m) for g,m,*_ in map(str.split,(source/'merits.txt').read_text().splitlines())}
    exact = {}
    with (source/'allgaps.sql').open() as f:
        for line in f:
            if not line.startswith('INSERT INTO gaps VALUES('):
                continue
            g = int(line.partition('(')[2].split(',',1)[0])
            if g>6000:
                break
            fields = next(csv.reader([line.partition('(')[2].strip()[:-2]],quotechar="'"))
            exact[g] = fields[-1]
            if scores[g] != round(D(fields[7]),4):
                raise ValueError(f'Discrepant catalogue merits at {g}')
    return scores, exact


def pattern(bound, n, row):
    primes = [p for p in PRIMES if p<=bound]
    src = (HERE/f'cover/custom.{n}.{bound}').read_text().splitlines()[row-1]
    c, *r = map(int,src.split())
    a = math.prod(primes)
    b = sum(-x*(a//p)*pow(a//p,-1,p) for x,p in zip(r,primes,strict=True))%a
    if sum(math.gcd(b+i,a)==1 for i in range(n)) != c:
        raise ValueError(f'Incorrect survivor count in {src}')
    return a,b


def selected_count(base, n):
    # Re-sieve a saved window by direct marking, independently of the block sieve.
    available = bytearray([1])*n
    for q in PRIMES:
        start = (-base)%q
        available[start::q] = bytes(len(range(start,n,q)))
    return sum(available)


def read_logs(partial):
    scores, exact = catalogue()
    hits, stats = [], []
    for prefix,(p,n,start,blocks,cutoffs) in RUNS.items():
        for k,cut in cutoffs.items():
            tag = prefix+str(k)
            path = HERE/'logs'/f'{tag}.txt'
            if partial and (not path.exists() or not path.stat().st_size):
                continue
            a,b = pattern(p,n,k)
            progress = path.with_suffix('.log').read_text().splitlines()
            if partial and not progress:
                continue
            latest = progress[-1].split()
            counts = [int(latest[i]) for i in (0,2,4)]
            expected = [BATCH*(i+1) for i in range(0,blocks-1,256)] + [blocks*BATCH]
            if not partial and (latest[1:6:2] != ['centers','selected','tests'] or
                                [int(t.split()[0]) for t in progress] != expected):
                raise ValueError(f'Incomplete run {path}')
            candidates = []
            for line in path.read_text().splitlines():
                m,*fields = line.split()
                g,lo,hi,row,mult,x,y = map(int,fields)
                merit = D(g)/D(lo).ln()
                center = mult*a+b
                if not (lo == center+x and hi == center+y and hi-lo == g
                        and start <= mult < start+blocks*BATCH and row == k
                        and x < n//2 <= y and abs(D(m)-merit) < D('1e-9')):
                    raise ValueError('Invalid result '+line)
                candidates.append((merit,g,lo,hi,mult,x,y))
            if not candidates:
                raise ValueError(f'Empty candidate file {path}')
            top = max(candidates)[0]
            saved = [row for row in candidates
                     if row[0] >= min(top,D(24)) or row[2] < expand(exact[row[1]])]
            if not partial and abs(D(latest[6])-top) > D('0.000051'):
                raise ValueError(f'Inconsistent best in {tag}')
            stats.append([tag,cut,*counts,f'{top:.12f}'])
            for merit,g,lo,hi,mult,x,y in saved:
                count = selected_count(mult*a+b,n)
                old = expand(exact[g])
                old_merit = D(g)/D(old).ln()
                if count > cut or scores[g] not in (round(old_merit,4),round(old_merit,2)):
                    raise ValueError(f'Bad selection or catalogue record for {g}')
                hits.append((merit,tag,mult,x,y,count,g,lo,hi,old,old_merit))
    if len({t[7] for t in hits}) != len(hits):
        raise ValueError('Duplicate prime pair')
    print('Windows, selected, screens',*(sum(s[i] for s in stats) for i in (2,3,4)),flush=True)
    return sorted(hits, reverse=True),stats


def replay(hit,generate):
    merit,tag,mult,x,y,count,g,lo,hi,old,old_merit = hit
    base = HERE/'proofs'/f'{tag}-{mult}'
    witness,proof = base.with_suffix('.tsv'),base.with_suffix('.json')
    if generate:
        base.parent.mkdir(exist_ok=True)
        if not witness.exists():
            subprocess.run([VERIFY/'gapcheck',str(lo),str(g),witness],check=True,stdout=subprocess.DEVNULL)
        if not proof.exists():
            subprocess.run([sys.executable,VERIFY/'certify.py',str(lo),str(g),proof],check=True,stdout=subprocess.DEVNULL)
    with witness.open() as f:
        if f.readline().split()!=['gap-v1',str(lo),str(g)]:
            raise ValueError('Wrong pair in proof')
    subprocess.run([sys.executable,VERIFY/'replay.py',witness,proof],check=True,stdout=subprocess.DEVNULL)
    print(f'Proved {g} at {merit:.12f}  catalogue {old_merit:.12f}  {tag} m={mult}',flush=True)
    return [tag,mult,x,y,count,g,lo,hi,f'{merit:.15f}',old,f'{old_merit:.15f}',f'{merit-old_merit:.15f}']


def table(name,columns,rows,generate):
    output = io.StringIO()
    w = csv.writer(output,delimiter='\t',lineterminator='\n')
    w.writerow(columns.split())
    w.writerows(rows)
    path = HERE/name
    if generate:
        path.write_text(output.getvalue())
    elif path.read_text() != output.getvalue():
        raise ValueError(f'Mismatch in {name}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group()
    action.add_argument('--generate',action='store_true',help='create any missing proofs and write tables')
    action.add_argument('--partial',action='store_true',help='inspect logs only, even during a search')
    args = parser.parse_args()
    hits,stats = read_logs(args.partial)
    if args.partial:
        for merit,tag,mult,x,y,c,g,lo,hi,old,old_merit in hits:
            print(f'{tag} {mult} {g} {merit:.12f} {merit-old_merit:+.10f}')
        return
    rows = [replay(row,args.generate) for row in hits]
    table('results.tsv','run multiplier left_offset right_offset survivors gap first_prime second_prime merit listed_start listed_merit delta',rows,args.generate)
    table('counts.tsv','run cutoff windows selected screens best_merit',stats,args.generate)


if __name__=='__main__':
    main()
