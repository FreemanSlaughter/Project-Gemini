"""Compare the dynamic search with the original scalar sieve enlarged to 5900."""
import argparse
from pathlib import Path
import subprocess
import re

HERE = Path(__file__).resolve().parent
ROUNDS = HERE.parent / "rounds"
DEFAULT_COVERS = HERE.parent / "highcovers"
# (row, start, blocks of 16384, cutoff)
CASES = [
    (1, 160000000, 112, 0),
    (1, 160000000, 96, 295),
    (2, 160000000, 96, 294),
    (3, 160000000, 96, 294),
    (4, 160000000, 96, 295),
    (5, 1, 64, 294),
    (9, 670000000, 64, 294),
]

def build_reference():
    # Use the older full-row layout. Only adjust the fixed bounding sizes,
    # the input name and the final (ninth) 64-bit word's mask.
    src = (ROUNDS / 'search205.cpp').read_text()
    for old,new in (
        ('N=3950,words=6', 'N=5900,words=9'),
        ('custom.3950.137', 'custom.5900.137'),
        ('length>320&&length<384', 'length>512&&length<576'),
        ('hist[385]', 'hist[577]'),
        ('r.bits[5]&=(1UL<<(length-320))-1;', 'r.bits[8]&=(1UL<<(length-512))-1;'),
    ):
        if src.count(old) != 1:
            raise ValueError(f'Unexpected reference source at {old!r}')
        src = src.replace(old,new)
    subprocess.run(['g++', '-O3', '-march=native', '-std=c++17', '-I', str(ROUNDS),
                    '-x', 'c++', '-', '-lgmpxx', '-lgmp', '-o', str(HERE / 'ref')],
                   input=src, text=True, check=True)

def compare(exe, case, covers):
    args = [str(HERE/exe)]
    if exe=='fast':
        args.append('5900')
    p = subprocess.run([*args, *map(str,case)], cwd=covers,
                       check=True, text=True, capture_output=True)
    cpu = float(re.findall(r' best ([0-9.e+-]+)s',p.stderr)[-1])
    log = re.sub(r' best [0-9.e+-]+s',' best',p.stderr)
    return cpu, (p.stdout,log)

if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--build', action='store_true')
    parser.add_argument('--reverse', action='store_true')
    parser.add_argument('--covers', type=Path, default=DEFAULT_COVERS)
    args=parser.parse_args()
    if args.build:
        build_reference()
    print('row start blocks cutoff windows selected tests reference_s optimized_s speedup M_windows_per_CPU_s')
    for idx,case in enumerate(CASES):
        order=['ref','fast'][::(-1 if (idx+args.reverse)%2 else 1)]
        result={exe:compare(exe,case,args.covers) for exe in order}
        t0,ref=result['ref']
        t1,fast=result['fast']
        if ref!=fast:
            raise RuntimeError(f'Output mismatch at {case}')
        last=ref[1].splitlines()[-1].split()
        print(*case,last[0],last[2],last[4],t0,t1,f'{t0/t1:.3f}',
              f'{int(last[0])/1e6/t1:.3f}',flush=True)
    print('Candidate lines, merits, counts and partial histograms match.')
