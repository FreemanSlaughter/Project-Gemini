"""Certify or replay the highest merit observed in the held-out blocks."""
import argparse,csv,os,subprocess,sys
from math import log
from decimal import Decimal as D
from pathlib import Path
from common import run,test_start
from test import policies,choose
from check import direct,step,wheel
import numpy as np

here=Path(__file__).resolve().parent
parser=argparse.ArgumentParser()
parser.add_argument('--root',type=Path,default=here.parent)
parser.add_argument('--work',type=Path,default=here)
parser.add_argument('--exe',type=Path,default=here/'build/trial')
parser.add_argument('--generate',action='store_true')
parser.add_argument('--staged',action='store_true')
args=parser.parse_args()
args.root=args.root.resolve()
args.exe=args.exe.resolve()
verify=args.root/'verify'
with (args.work/'measurements.tsv').open() as f:
    rows=csv.DictReader(f,delimiter='\t')
    top=max((r for r in rows if not args.staged or r['rule']!='base'),key=lambda r:D(r['high']))
with (args.work/'limits.tsv').open() as f:
    settings={int(r['row']):policies(r) for r in csv.DictReader(f,delimiter='\t')}
i,m,g=map(int,[top['row'],top['multiplier'],top['gap']])
args.start=test_start
args.blocks=16
assert args.start<=m<args.start+args.blocks*16384
name=top['rule']
decision=dict(settings[i])[name]
prefix='staged' if args.staged else 'winner'
proof=args.work/f'{prefix}.tsv'
cert=args.work/f'{prefix}.json'
if args.generate:
    out,_=run(args,i,name,decision)
    result=next(r for r in map(str.split,out.splitlines()) if int(r[5])==m and int(r[1])==g)
    subprocess.run([os.environ.get('GAPCHECK',verify/'gapcheck'),result[2],str(g),proof],check=True,stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable,verify/'certify.py',result[2],str(g),cert],check=True,stdout=subprocess.DEVNULL)
with proof.open() as f:
    kind,lo,length=f.readline().split()
assert kind=='gap-v1' and int(length)==g
source=(args.root/'frontier/cover/custom.14400.379').read_text().splitlines()[i-1]
residues=map(int,source.split()[1:])
b=-sum(r*(step//q)*pow(step//q,-1,q) for r,q in zip(residues,wheel,strict=True))%step
origin=m*step+b
offset=int(lo)-origin
assert offset<7200<=offset+g
sizes,score=direct(origin,log(b+step*(args.start+8192*args.blocks)))
row=np.array([[m,*sizes,score]]).T
kept=[rule for rule,limits in settings[i] if choose(row,rule,limits)[0][0]]
assert name in kept
merit=D(g)/D(lo).ln()
assert abs(merit-D(top['high']))<D('1e-9')
subprocess.run([sys.executable,verify/'replay.py',proof,cert],check=True,stdout=subprocess.DEVNULL)
print('row m gap merit left right depth16 depth32 depth65 depth196 accepted_by')
print(i,m,g,f'{merit:.12f}',offset,offset+g,*sizes,','.join(kept))
