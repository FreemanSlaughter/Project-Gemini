"""Compare two search builds on identical 137# inputs with short deterministic runs."""
import re
import sys
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROUNDS = HERE.parent / 'rounds'
CASES = (
    (5, 181200000, 128, 0),
    (5, 181200000, 128, 179),
    (7, 181200000, 128, 180),
    (6, 976000, 96, 181),
    (8, 976000, 96, 182),
)


def run(exe, args):
    p = subprocess.run([str(HERE / exe), *map(str, args)], cwd=ROUNDS,
                       check=True, text=True, capture_output=True)
    cpu = float(re.findall(r' best ([0-9.e+-]+)s', p.stderr)[-1])
    log = re.sub(r' best [0-9.e+-]+s', ' best', p.stderr)
    return cpu, (p.stdout, log)


print('cover start blocks cutoff windows selected tests reference_s optimized_s speedup')
for i, args in enumerate(CASES):
    order = ['ref', 'fast'][::(-1 if (i + ("--reverse" in sys.argv)) % 2 else 1)]
    result = {exe: run(exe, args) for exe in order}
    t0, ref = result['ref']
    t1, fast = result['fast']
    if ref != fast:
        raise RuntimeError(f'Search output differs for {args}')
    last = ref[1].splitlines()[-1].split()
    print(*args, last[0], last[2], last[4], t0, t1, f'{t0/t1:.3f}', flush=True)
print('Candidate logs, counts, merits and partial histograms match.')
