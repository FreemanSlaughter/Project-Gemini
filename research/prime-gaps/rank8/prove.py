"""Prove and replay the largest gap by merit in the held-out timing data."""
import argparse
import csv
import os
import subprocess
import sys
from decimal import Decimal
from math import log
from pathlib import Path
from pilot import run,select,here
from check import direct,wheel,A
p=argparse.ArgumentParser()
p.add_argument('--root',type=Path,default=here.parent)
p.add_argument('--exe',type=Path,default=here/'search')
p.add_argument('--generate',action='store_true')
a=p.parse_args()
v=a.root.resolve()/'verify'
with (here/'pilot.tsv').open() as f:
    r=max(csv.DictReader(f,delimiter='\t'),key=lambda t:Decimal(t['best_merit']))
i,m,g=map(int,[r['row'],r['best_m'],r['gap']])
gate=(r['gate'],int(r['coarse']),int(r['max32']),int(r['max65']),float(r['final']))
assert 1<=i<=6 and 16777217<=m<=17039360
proof=here/'winner.tsv'
cert=here/'winner.json'
if a.generate:
    output,_=run(a,i,int(r['first']),int(r['windows'])//16384,gate)
    line=next(x for x in map(str.split,output.splitlines()) if int(x[5])==m and int(x[1])==g)
    subprocess.run([os.environ.get('GAPCHECK',v/'gapcheck'),line[2],str(g),proof],check=True,stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable,v/'certify.py',line[2],str(g),cert],check=True,stdout=subprocess.DEVNULL)
with proof.open() as f:kind,lo,length=f.readline().split()
assert kind=='gap-v1' and int(length)==g
src=(a.root/'expansion/cover/custom.13800.367').read_text().splitlines()[i-1]
residues=list(map(int,src.split()))[1:]
B=-sum(x*(A//q)*pow(A//q,-1,q) for q,x in zip(wheel,residues,strict=True))%A
start=m*A+B
x=int(lo)-start
assert x<6900<=x+g
merit=Decimal(g)/Decimal(lo).ln()
assert abs(merit-Decimal(r['best_merit']))<Decimal('1e-9')
counts,score=direct(start,log(B+(int(r['first'])+int(r['windows'])//2)*A))
assert select([(m,*counts,score)],gate)[0]
subprocess.run([sys.executable,v/'replay.py',proof,cert],check=True,stdout=subprocess.DEVNULL)
print('row m gap merit left right coarse depth32 depth65 depth196')
print(i,m,g,f'{merit:.12f}',x,x+g,*counts)
