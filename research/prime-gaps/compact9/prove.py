"""Reconstruct the strongest held-out gap and verify both endpoints and the interior."""
from pathlib import Path
import sys,os,subprocess,csv
from decimal import Decimal as D
from math import log
from fit import here,parse

a=parse()
from pilot import run
from check import direct,wheel,A
with (here/'paired.tsv').open() as f:
    row=max(csv.DictReader(f,delimiter='\t'),key=lambda r:D(r['merit']))
i,m,g=map(int,[row['row'],row['m'],row['gap']])
assert 7<=i<=12 and 20971521<=m<=21233664
gate=('cascade',*(int(row[k]) for k in ('first','second','third','last')))
line=(a.root/'expansion/cover/custom.13800.367').read_text().splitlines()[i-1]
rs=list(map(int,line.split()[1:]))
b=-sum(x*(A//q)*pow(A//q,-1,q) for x,q in zip(rs,wheel,strict=True))%A
origin=m*A+b
v=a.root/'verify'
proof,cert=here/'winner.tsv',here/'winner.json'
if not proof.exists() or not cert.exists():
    raw,_=run(a,i,20971521,16,gate)
    rec=next(x for x in map(str.split,raw.splitlines()) if int(x[5])==m and int(x[1])==g)
    if not proof.exists():
        subprocess.run([os.environ.get('GAPCHECK',v/'gapcheck'),rec[2],str(g),proof],check=True,stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable,v/'certify.py',rec[2],str(g),cert],check=True,stdout=subprocess.DEVNULL)
with proof.open() as f:kind,lo,length=f.readline().split()
assert kind=='gap-v1' and int(length)==g
x=int(lo)-origin
assert x<6900<=x+g
merit=D(g)/D(lo).ln()
assert abs(merit-D(row['merit']))<D('1e-9')
counts,score=direct(origin,log(origin))
assert all(c<=t for c,t in zip(counts,gate[1:],strict=True))
subprocess.run([sys.executable,v/'replay.py',proof,cert],check=True,stdout=subprocess.DEVNULL)
print('row m gap merit left right coarse depth32 depth65 depth196')
print(i,m,g,f'{merit:.12f}',x,x+g,*counts)
