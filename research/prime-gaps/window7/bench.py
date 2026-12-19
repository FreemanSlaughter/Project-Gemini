"""Matched screening times and modeled probabilities. Run after build.py."""
from pathlib import Path
import argparse
import csv
import sys
import subprocess
parser=argparse.ArgumentParser()
here=Path(__file__).resolve().parent
parser.add_argument('--root',type=Path,default=here.parent)
parser.add_argument('--exe',type=Path,default=Path('search'))
parser.add_argument('--train',action='store_true')
args=parser.parse_args()

def run(row,first,blocks,cut,depth,threshold):
    cmd=[str(args.exe.resolve()),'13600',str(row),str(first),str(blocks),str(cut),'56',str(depth),str(threshold)]
    proc=subprocess.run(cmd,cwd=args.root/'early359',capture_output=True,text=True,check=True)
    log=proc.stderr.splitlines()[-1].split()
    assert int(log[0])==blocks*16384
    return proc.stdout,log

def scores(row,first,blocks,cut,depth):
    out,log=run(row,first,blocks,cut,depth,-1)
    table=[(int(m),int(c),int(d),float(x),float(y)) for m,c,d,x,y in map(str.split,out.splitlines())]
    assert len(table)==int(log[14])
    return table

writer=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n')
writer.writerow('row first windows cutoff threshold depth count_base shortlist selected swapped tests skipped stopped cpu_s best_merit best_gap best_m mass_base mass_equal mass_selected rate equal_threshold'.split())
def trial(row,first,blocks,cut0,cut,depth,threshold,table):
    base=[r for r in table if r[1]<=cut0]
    candidates=[r for r in table if r[1]<=cut]
    equal=sorted(candidates,key=lambda r:-r[4])[:len(base)]
    mass0=sum(r[4] for r in base)
    mass1=sum(r[4] for r in equal)
    if threshold is None:threshold=round(equal[-1][4],2)
    subset=[r for r in candidates if r[4]>=threshold]
    mass2=sum(r[4] for r in subset)
    true_depth=depth if threshold else 16384
    out,log=run(row,first,blocks,cut,true_depth,threshold)
    assert len(subset)==int(log[2]) and len(candidates)==int(log[14])
    seconds=float(log[8][:-1])
    best=max(((float(t[0]),int(t[1]),int(t[5])) for t in map(str.split,out.splitlines())),default=(0.,0,0))
    writer.writerow([row,first,blocks*16384,cut,threshold,true_depth,len(base),len(candidates),len(subset),sum(r[1]>cut0 for r in equal),log[4],log[12],log[10],
        seconds,*best,*(f'{x*1.e-13:.11g}' for x in (mass0,mass1,mass2,mass2/seconds)),f'{equal[-1][4]:.8g}'])
    sys.stdout.flush()

if args.train:
    for depth in [65536,32768,131072,196607]:
        row,first,blocks=7,87745532,32
        data=scores(row,first,blocks,566,depth)
        for cut in [560,562,564,566]:
            trial(row,first,blocks,560,cut,depth,None if cut>560 else 0,data)
else:
    depth=131072
    first=64000000
    blocks=32
    for row,cut in [(5,560),(6,561),(7,560),(8,558)]:
        data=scores(row,first,blocks,cut+6,depth)
        configs=[(cut,0),(cut+6,2.22)]
        if row%2==0:configs.reverse()
        for c,threshold in configs+configs[::-1]:
            trial(row,first,blocks,cut,c,depth,threshold,data)
