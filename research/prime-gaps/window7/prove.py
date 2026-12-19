"""Confirm the pilot's winning pair for each filter and all screened hits above merit 24."""
from pathlib import Path
import argparse
import csv
import os
import sys
import subprocess
from decimal import Decimal as D
here=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('--root',type=Path,default=here.parent)
p.add_argument('--generate',action='store_true')
a=p.parse_args()
root=a.root.resolve()
os.environ['GAP_ROOT']=str(root)
sys.path.insert(0,str(root/'pursuit'))
from review import cover,cutoff,survivors
check=os.environ.get('GAPCHECK',root/'verify/gapcheck')
with (here/'pairs.tsv').open() as f:
    pairs=list(csv.DictReader(f,delimiter='\t'))
by_mode={}
for r in pairs:
    i,m,g=int(r['row']),int(r['multiplier']),int(r['gap'])
    mode=r['mode']
    A,B=cover(359,13600,i,root/'early359')
    lo,hi=int(r['first_prime']),int(r['second_prime'])
    assert 1<=i<=4 and 200000000<=m<201048576
    origin=m*A+B
    assert hi-lo==g and origin+int(r['left_offset'])==lo and origin+int(r['right_offset'])==hi
    assert lo<origin+6800<=hi
    assert survivors(origin,13600,359)<=(560 if mode=='count' else 566)
    merit=D(g)/D(lo).ln()
    assert abs(merit-D(r['merit']))<D('1e-9')
    by_mode.setdefault(mode,[]).append((merit,i,m,g,lo))
assert set(by_mode)=={'count','sliding'}
winners={max(rows) for rows in by_mode.values()}
winners.update(item for rows in by_mode.values() for item in rows if item[0]>24)
for merit,i,m,g,lo in sorted(winners,reverse=True):
    name=here/f'gap-{i}-{m}'
    cert=name.with_suffix('.json')
    proof=name.with_suffix('.tsv')
    if a.generate:
        subprocess.run([check,str(lo),str(g),proof],stdout=subprocess.DEVNULL,check=True)
        subprocess.run([sys.executable,root/'verify/certify.py',str(lo),str(g),cert],
                       stdout=subprocess.DEVNULL,check=True)
    with proof.open() as f: assert f.readline().split()==['gap-v1',str(lo),str(g)]
    subprocess.run([sys.executable,root/'verify/replay.py',proof,cert],check=True,stdout=subprocess.DEVNULL)
    print(i,m,g,f'{merit:.12f}',cutoff(lo)[0],'valid')
