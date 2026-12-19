"""Compare two search builds on identical 97# inputs with short deterministic runs."""
import re
import sys
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROUNDS = HERE.parent / 'rounds'
CASES = (
    (1, 2953820000, 112, 0),
    (1, 2953820000, 96, 136),
    (2, 2953820000, 96, 135),
    (3, 2953820000, 96, 136),
    (4, 2953820000, 96, 137),
    (8, 5400000000, 64, 138),
    (12, 1, 64, 141),
)


def run(exe, args):
    p = subprocess.run([str(HERE / exe), *map(str, args)], cwd=ROUNDS,
                       check=True, text=True, capture_output=True)
    cpu = float(re.findall(r' best ([0-9.e+-]+)s', p.stderr)[-1])
    log = re.sub(r' best [0-9.e+-]+s', ' best', p.stderr)
    return cpu, (p.stdout, log)


print('cover start blocks cutoff windows selected tests reference_s optimized_s speedup optimized_M_windows_per_CPU_s')
for i, args in enumerate(CASES):
    order = ['ref', 'fast'][::(-1 if (i + ("--reverse" in sys.argv)) % 2 else 1)]
    result = {exe: run(exe, args) for exe in order}
    t0, ref = result['ref']
    t1, fast = result['fast']
    if ref != fast:
        raise RuntimeError(f'Search output differs for {args}')
    last = ref[1].splitlines()[-1].split()
    print(*args, last[0], last[2], last[4], t0, t1, f'{t0/t1:.3f}', f'{int(last[0])/1e6/t1:.3f}', flush=True)
print('Candidate logs, counts, merits and partial histograms match.')
