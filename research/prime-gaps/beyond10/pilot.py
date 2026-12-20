"""Scan and score matched primorial covers, excluding repeated work from coverage."""
import argparse
import csv
import math
import os
from pathlib import Path
import random
import subprocess
import sys
from design import N,blocks,here

def run(exe,folder,q,row,phase,limits,first=1,count=None):
    if count is None:count=blocks(q)
    args=[str(exe.resolve()),*map(str,[N,row,first,count,limits[0],56,phase,*limits[1:]])]
    trial=subprocess.run(args,check=True,text=True,capture_output=True,cwd=folder,env=dict(os.environ,GAP_WHEEL=str(q)))
    log=trial.stderr.splitlines()[-1].split()
    assert int(log[0])==count*16384
    return log,trial.stdout

def cuts(r):
    return tuple(int(r[k]) for k in ('cut16','cut32','cut65','cut196'))
def original(limits):
    return tuple(t-u for t,u in zip(limits,(4,3,3,-2),strict=True))
def score(data,limits):
    counts=[0]*4
    matched={}
    for line in data:
        m,*s,v=line
        for j,(c,t) in enumerate(zip(s,limits,strict=True)):
            if int(c)>t:break
            counts[j]+=1
        else:matched[int(m)]=1e-13*float(v)
    assert len(matched)==counts[-1]
    return counts,matched

def scan(exe,folder,save):
    with (folder/'rows.tsv').open() as f:rows=list(csv.DictReader(f,delimiter='\t'))
    random.Random(621443).shuffle(rows)
    write=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    write('wheel row policy windows entered pass32 pass65 selected early tests skips added mass multiplier gap left right merit seconds'.split())
    save.mkdir(exist_ok=True)
    for r in rows:
        q,i=int(r['wheel']),int(r['row'])
        limits=cuts(r)
        log,dump=run(exe,folder,q,i,'dump',limits)
        data=list(map(str.split,dump.splitlines()))
        assert len(data)==int(log[14])
        new=score(data,limits)
        base=score(data,original(limits))
        arms=[('retuned',limits,new,base),('control',original(limits),base,new)]
        if (q+i)%2:arms.reverse()
        for policy,gate,(counts,matched),(_,other) in arms:
            log,out=run(exe,folder,q,i,'cascade',gate)
            (save/f'{q}-{i}-{policy}.txt').write_text(out)
            assert [int(log[j]) for j in (14,16,18,2)]==counts
            best=(0.,0,0,0,0)
            for v,g,lo,hi,line,m,x,y in map(str.split,out.splitlines()):
                assert int(m) in matched and int(line)==i and int(hi)-int(lo)==int(g)==int(y)-int(x)
                best=max(best,(float(v),int(m),int(g),int(x),int(y)))
            assert abs(best[0]-float(log[6]))<.000051
            write([q,i,policy,blocks(q)*16384,*counts,log[10],log[4],log[12],len(matched.keys()-other.keys()),
                   f'{math.fsum(matched.values()):.12g}',*best[1:],f'{best[0]:.12f}',log[8][:-1]])
            sys.stdout.flush()
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('exe',type=Path)
    p.add_argument('--input',type=Path,default=here)
    p.add_argument('--save',type=Path,default=here/'logs')
    a=p.parse_args()
    scan(a.exe,a.input,a.save)
