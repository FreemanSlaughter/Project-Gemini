"""Resume the 34913# batch at the first absent result, then run several streams."""
from pathlib import Path
import subprocess, sys, concurrent.futures as cf, threading
root=Path(__file__).resolve().parent
jobs=(root/'primjobs').read_text().splitlines()
seen={}
stop=threading.Event()
def ingest(line):
    expr=line.split()[0]
    seen[expr]=line
    if 'pass=1' in line and '-' in expr:
        stop.set()
        print('Found lower PRP',line,flush=True)
for path in [root/'prim.log']+list(root.glob('worker*.log')):
    if path.is_file():
        for line in path.read_text().splitlines(): ingest(line)
def testlane(i,todo):
    with (root/f'worker{i}.log').open('a') as log:
        for item in todo:
            if stop.is_set():return
            result=subprocess.check_output([str(root/'sprp')], input=item+'\n',text=True).strip()
            print(result,file=log,flush=True)
            ingest(result)
def expr(job):
    b,n,c,_=map(int,job.split())
    return f'{b}^{n}{c:+}'
todo=[job for job in jobs if expr(job) not in seen]
n=int(sys.argv[1])
with cf.ThreadPoolExecutor(n) as pool:
    futures=[pool.submit(testlane,i,todo[i::n]) for i in range(n)]
    for f in futures: f.result()
(root/'combined.log').write_text(''.join(seen[expr(j)]+'\n' for j in jobs if expr(j) in seen))
print(len(seen),'checked,',len(jobs),'in this batch')
