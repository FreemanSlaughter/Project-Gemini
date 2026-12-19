"""Compare GMP base-2 tests with accelerated screening on each winning block."""
import csv
import re
import subprocess
import tempfile
from pathlib import Path
from review import GROUPS, HERE, ROOT, STEP


def compile_one(source, program, flags):
    subprocess.run(['g++', '-std=c++17', '-O3', '-march=native', *flags,
                    source, '-lgmpxx', '-lgmp', '-o', program], check=True)


def run(binary, n, row, first, cut):
    args = [binary, str(row), str(first), '1', str(cut)]
    if n:
        args.insert(1, str(n))
    result = subprocess.run(args, cwd=HERE, check=True, text=True, capture_output=True)
    log = re.sub(r' best [0-9.e+-]+s', ' best', result.stderr)
    return result.stdout, log


def main():
    with (HERE/'results.tsv').open() as f:
        hits = list(csv.DictReader(f, delimiter='\t'))
    with tempfile.TemporaryDirectory() as temp:
        path = Path(temp)
        compile_one(ROOT/'fast205/search205.cpp', path/'original', [])
        for wheel in (137, 331):
            flags = [] if wheel == 137 else ['-DPROFILE331']
            for name in ('gmp', 'fast'):
                extra = ['-DREFERENCE_GMP'] if name == 'gmp' else []
                compile_one(ROOT/'highengine/search.cpp', path/name, flags + extra)
            for group, p, length, start, blocks, cuts in GROUPS:
                if p != wheel:
                    continue
                for k, cut in cuts.items():
                    tag = group + str(k)
                    best = next(row for row in hits if row['run'] == tag)
                    first = start + STEP*((int(best['multiplier'])-start)//STEP)
                    if not start <= first < start+STEP*blocks:
                        raise ValueError(f'Block outside run {tag}')
                    ref = run(path/'gmp', length, k, first, cut)
                    if ref != run(path/'fast', length, k, first, cut):
                        raise ValueError(f'GMP comparison failed for {tag}')
                    if group in ('x', 'y') and ref != run(path/'original', None, k, first, cut):
                        raise ValueError(f'Original 205-bit comparison failed for {tag}')
                    pairs = {tuple(line.split()[2:4]) for line in ref[0].splitlines()}
                    if (best['first_prime'], best['second_prime']) not in pairs:
                        raise ValueError(f'Missing gap in {tag}')
                    print(tag, first, first+STEP-1, 'matched, including gap', best['gap'], flush=True)


if __name__ == '__main__':
    main()
