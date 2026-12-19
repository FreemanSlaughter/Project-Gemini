"""Test the remaining lower offsets to the first unlisted PRP hit."""
from pathlib import Path
import subprocess,concurrent.futures as cf
here=Path(__file__).resolve().parent
table=here.parent/'oeis/targets/34913#.txt'
completed={int(s.split()[0].split('-')[-1]) for s in (here/'combined.log').read_text().splitlines() if '-' in s.split()[0]}
jobs=[int(s.split()[0]) for s in table.read_text().splitlines() if int(s.split()[0])<42677 and int(s.split()[0]) not in completed]
def run(i):
    stream=''.join(f'1 34913 -{q} 3\n' for q in jobs[i::4])
    with (here/f'backfill{i}.log').open('w') as f:
        subprocess.run([str(here/'sprp')],input=stream,text=True,stdout=f,check=True)
print(len(jobs),'extra cases',flush=True)
with cf.ThreadPoolExecutor(4) as pool: list(pool.map(run,range(4)))
