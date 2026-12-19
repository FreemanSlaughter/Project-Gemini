"""Check or regenerate CloudyGo's simple decimal log from the proven pairs, offline."""
from decimal import Decimal, localcontext
from pathlib import Path
import argparse, csv, re, subprocess, sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent

def expected():
    with (ROOT/'campaign/results.tsv').open() as f:
        rows = {int(row['gap']):row for row in csv.DictReader(f,delimiter='\t')
                if int(row['first_prime'])<int(row['listed_start'])}
    if set(rows) != {2894,4266}:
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
            yield f'{gap} {merit:.12f} {lo}\n'

if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true',help='Replace logdata.txt')
    args=parser.parse_args()
    subprocess.run([sys.executable,'-I',ROOT/'check_records.py'],check=True,stdout=subprocess.DEVNULL)
    data=''.join(expected())
    file=HERE/'logdata.txt'
    if args.write:
        file.write_text(data,encoding='ascii')
    if file.read_text(encoding='ascii') != data or not all(
            re.fullmatch(r'[0-9]+ [0-9]+\.[0-9]+ [0-9]+',s) for s in data.splitlines()):
        raise ValueError('The saved lines do not match the verified decimal starts')
    outstanding = ''.join(s for s in data.splitlines(keepends=True) if s.startswith('4266 '))
    if args.write:
        (HERE/'pending.txt').write_text(outstanding,encoding='ascii')
    if (HERE/'pending.txt').read_text() != outstanding or not (HERE/'form.txt').read_text().endswith(outstanding):
        raise ValueError('The pending row or its form copy is incorrect')
    print(outstanding,end='')
