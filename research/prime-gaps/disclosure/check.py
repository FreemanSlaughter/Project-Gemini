"""Reconstruct CloudyGo's decimal logs from the independently proved pairs offline."""
import argparse
import csv
from decimal import Decimal, localcontext
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
ACCEPTED = {2894}


def expected():
    rows = {}
    for name, old in [('campaign','listed_start'),('pursuit','previous_start'),
                      ('expansion','previous_start')]:
        with (ROOT/name/'results.tsv').open() as f:
            for row in csv.DictReader(f,delimiter='\t'):
                if int(row['first_prime']) < int(row[old]):
                    gap = int(row['gap'])
                    if gap not in rows or int(rows[gap]['first_prime']) > int(row['first_prime']):
                        rows[gap] = row
    if set(rows) != {4266, 2818, 3844, 2894}:
        raise ValueError("Unexpected set of earlier starting primes")
    for gap,row in sorted(rows.items()):
        lo, hi = int(row['first_prime']), int(row['second_prime'])
        proof = (ROOT/f'record-{gap}/result.txt').read_text()
        if f'P = {lo}\nQ = {hi}\nGap = {gap}\n' not in proof or hi-lo != gap:
            raise ValueError('Proof and search logs disagree')
        with localcontext() as ctx:
            ctx.prec=60
            merit = Decimal(gap)/Decimal(lo).ln()
            if f'{merit:.15f}' != row['merit']:
                raise ValueError('Merit mismatch')
            yield gap, f'{gap} {merit:.12f} {lo}\n'


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true',help='Replace the text logs')
    args=parser.parse_args()
    subprocess.run([sys.executable,'-I',ROOT/'check_records.py'],check=True,stdout=subprocess.DEVNULL)
    data=dict(expected())
    pending=''.join(row for gap,row in data.items() if gap not in ACCEPTED)
    for name,log in [('logdata.txt',''.join(data.values())),('pending.txt',pending)]:
        if args.write:
            (HERE/name).write_text(log,encoding='ascii')
        if (HERE/name).read_text(encoding='ascii') != log:
            raise ValueError('Wrong gap text in '+name)
    form=(HERE/'form.txt').read_text()
    if form.split('Log data',1)[1].partition('\n')[2] != pending:
        raise ValueError('Wrong pending rows in the form')
    if '\nFreemanS\n' not in form or '\n2026-12-19\n' not in form:
        raise ValueError('Wrong credit or date')
    if pending not in (HERE/'github-review.md').read_text():
        raise ValueError('Wrong rows in the draft')
    print(pending,end='')
