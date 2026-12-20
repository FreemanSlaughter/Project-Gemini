"""Audit the best held-out result and its location on the original cover."""
from pathlib import Path
from decimal import Decimal
import argparse
import csv
import subprocess
import os
import sys

from profile5 import here,run

p=argparse.ArgumentParser()
p.add_argument('--root',type=Path,default=here.parent)
p.add_argument('--generate',action='store_true')
p.add_argument('--base',type=Path,default=here/'build/base')
a=p.parse_args()
a.root=a.root.resolve()
sys.path.insert(0,str(a.root/'pursuit'))
from review import cover
with (here/'paired.tsv').open() as f:
    rows=list(csv.DictReader(f,delimiter='\t'))
t=max(rows,key=lambda r:Decimal(r['best_merit']))
m,i,g=int(t['multiplier']),int(t['row']),int(t['gap'])
assert int(t['first'])<=m<int(t['first'])+int(t['windows'])
assert all(any(r['bound']==b and int(r['multiplier'])==m and int(r['row'])==i and int(r['gap'])==g for r in rows)
           for b in set(r['bound'] for r in rows))
A,B=cover(367,13800,i,a.root/'cascade')
origin=A*m+B
v=a.root/'verify'
proof=here/'winner.tsv'
cert=here/'winner.json'
if a.generate:
    _,data=run(a,i,int(t['first']),int(t['windows'])//16384,0,0)
    hit=next(v for v in map(str.split,data.splitlines()) if int(v[5])==m and int(v[1])==g)
    subprocess.run([os.environ.get('GAPCHECK',v/'gapcheck'),hit[2],str(g),proof],check=True,stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable,v/'certify.py',hit[2],str(g),cert],check=True,stdout=subprocess.DEVNULL)
with proof.open() as f:kind,start,length=f.readline().split()
assert kind=='gap-v1' and int(length)==g
low=int(start)
assert low<origin+6900<=low+g
merit=Decimal(g)/Decimal(low).ln()
assert abs(merit-Decimal(t['best_merit']))<Decimal('1e-9')
print('row m left right gap merit',flush=True)
print(i,m,low-origin,low+g-origin,g,f'{merit:.12f}',flush=True)
subprocess.run([sys.executable,v/'replay.py',proof,cert],check=True)
