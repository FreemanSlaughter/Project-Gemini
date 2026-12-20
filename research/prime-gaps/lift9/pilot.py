"""Run 409# scans and compare their selected rows against a separate probability pass."""
from pathlib import Path
import argparse
import math
import random
import csv
import subprocess
import sys

here=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('exe',type=Path)
p.add_argument('--input',type=Path,default=here)
args=p.parse_args()
exe=args.exe.resolve()
with (args.input/'rows.tsv').open() as f:
    rows=list(csv.DictReader(f,delimiter='\t'))
random.Random(15200409).shuffle(rows)
print('row','entered','pass32','pass65','selected','early','tests','skips','mass','best_m','gap','left','right','best_merit','cpu',sep='\t')
for r in rows:
    row=int(r['row'])
    limits=[int(r[q]) for q in ('cut16','cut32','cut65','cut196')]
    def run(mode):
        cmd=[exe,*map(str,[15200,row,1,7,limits[0],56,mode,*limits[1:]])]
        trial=subprocess.run(cmd,cwd=args.input,check=True,text=True,capture_output=True)
        log=trial.stderr.splitlines()[-1].split()
        assert int(log[0])==7*16384
        return log,list(map(str.split,trial.stdout.splitlines()))
    log,hits=run('cascade')
    counts=tuple(int(log[j]) for j in (14,16,18,2))
    entered,p32,p65,selected=counts
    early,tests,skips=map(int,[log[10],log[4],log[12]])
    assert 0<=early<=selected<=p65<=p32<=entered
    data=run('dump')[1]
    totals=[0,0,0,0]
    matched={}
    for m,s0,s1,s2,s3,score in data:
        for i,c in enumerate([s0,s1,s2,s3]):
            if int(c)>limits[i]:break
            totals[i]+=1
        else:
            matched[int(m)]=1.e-13*float(score)
    assert tuple(totals)==counts and len(matched)==selected and len(data)==entered
    mass=math.fsum(matched.values())
    top=(0.,'0','0','0','0')
    for merit,g,lo,hi,line,m,x,y in hits:
        assert int(line)==row and int(m) in matched and int(g)==int(hi)-int(lo)==int(y)-int(x)
        top=max(top,(float(merit),m,g,x,y))
    assert abs(top[0]-float(log[6]))<.000051
    print(row,*counts,early,tests,skips,f'{mass:.12g}',*top[1:],f'{top[0]:.12f}',log[8][:-1],sep='\t',flush=True)
