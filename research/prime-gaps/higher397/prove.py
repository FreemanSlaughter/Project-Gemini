"""Reconstruct and prove the best gap found in the held-out trials."""
from pathlib import Path
from decimal import Decimal as D
import sys
import subprocess
import csv
import argparse

here=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('--root',type=Path,default=here.parent)
p.add_argument('--gapcheck',type=Path)
args=p.parse_args()
root=args.root.resolve()
sys.path.insert(0,str(root/'pursuit'))
from review import cover,expand,catalogue,cutoff
sys.path.insert(0,str(root/'rank8'))
from check import primes,milestones
with (here/'summary.tsv').open() as f:
    best=max(csv.DictReader(f,delimiter='\t'),key=lambda r:D(r['best_merit']))
m,g,row=map(int,(best['m'],best['gap'],best['row']))
step,base=cover(397,15000,row,here)
mid=step*m+base+7500
ref=expand(catalogue()[g])
cert=here/'winner.tsv'
proof=here/'winner.json'
if args.gapcheck:
    from cypari2 import Pari
    pari=Pari()
    lo=int(pari.precprime(mid-1))
    assert int(pari.nextprime(mid))==lo+g
    subprocess.run([args.gapcheck.resolve(),str(lo),str(g),cert],check=True,stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable,root/'verify/certify.py',str(lo),str(g),proof],check=True,stdout=subprocess.DEVNULL)
v,p,d=cert.read_text().splitlines()[0].split()
p=int(p)
assert v=='gap-v1' and int(d)==g and p<mid<=p+g
assert abs(D(best['best_merit'])-D(g)/D(p).ln())<D('1e-9')
print('row m offsets gap listed_merit overall_gap_needed')
print(row,m,p-mid+7500,p-mid+7500+g,g,f'{D(g)/D(ref).ln():.12f}',cutoff(p)[0],flush=True)
alive=bytearray([1])*15000
counts=[]
for q in primes:
    r=-(step*m+base)%q
    alive[r::q]=bytes(len(range(r,15000,q)))
    if q in milestones:counts.append(sum(alive))
with (here/'rows.tsv').open() as f: baseline=int(list(csv.DictReader(f,delimiter='\t'))[row-1]['baseline'])
with (here/'moments.tsv').open() as f: moments=[r for r in csv.DictReader(f,delimiter='\t') if int(r['row'])==row]
with (here/'limits.tsv').open() as f: tuned=list(map(int,list(csv.reader(f,delimiter='\t'))[row][1:]))
print('survivors',*counts)
assert counts[0]<=baseline
for name,limits in [('ratio',[int(r['ratio']) for r in moments]),('standardized',[int(r['limit']) for r in moments]),('tuned',tuned)]:
    failed=next(int(r['depth']) for v,c,r in zip(counts,limits,moments,strict=True) if v>c)
    print(name,*limits,'fails at',failed,flush=True)
subprocess.run([sys.executable,root/'verify/replay.py',cert,proof],check=True)
