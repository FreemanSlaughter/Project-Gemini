"""Replay prior 367# windows with three gates, using a common scorer."""
import argparse
import csv
import itertools
import math
import subprocess
import sys
from pathlib import Path

here=Path(__file__).resolve().parent
def parse():
    p=argparse.ArgumentParser()
    p.add_argument('--root',type=Path,default=here.parent)
    p.add_argument('--exe',type=Path,default=here/'search')
    p.add_argument('--ref',type=Path,default=here/'reference')
    p.add_argument('--train',action='store_true')
    return p.parse_args()

def run(a,row,m,blocks,settings,exe=None):
    mode,cut,c32,c65,last=settings
    cmd=[(exe or a.exe).resolve(),*map(str,[13800,row,m,blocks,cut,56,mode,c32,c65,last])]
    proc=subprocess.run(cmd,cwd=a.root/'expansion',check=True,text=True,capture_output=True)
    log=proc.stderr.splitlines()[-1].split()[:19]
    assert int(log[0])==blocks*16384
    return proc.stdout,log

def model(a,row,m,blocks,limit):
    out,log=run(a,row,m,blocks,('dump',limit,0,0,0))
    data=[(int(i),int(c),int(x),int(y),int(z),float(s)) for i,c,x,y,z,s in map(str.split,out.splitlines())]
    assert len(data)==int(log[14])==int(log[16])==int(log[18])
    return data

def gates(cut):
    # Transfer the optimized counts as ratios to each production coarse cutoff.
    return [('base',cut,0,0,0),('slide',cut+3,0,0,2.16),
            ('cascade',cut+7,*[round(cut*d/569) for d in (534,497,450)])]

def select(data,settings):
    mode,cut,ca,cb,last=settings
    shortlist=[r for r in data if r[1]<=cut]
    first=[r for r in shortlist if r[2]<=ca]
    second=[r for r in first if r[3]<=cb]
    if mode=='cascade':
        keep=[r for r in second if r[4]<=last]
    elif mode=='slide':
        keep=[r for r in shortlist if r[5]>=last]
    else:
        assert mode=='base'
        keep=shortlist
    return keep,[len(shortlist),len(first),len(second)]

def pilot():
    a=parse()
    write=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n').writerow
    write('row first windows pass order gate coarse max32 max65 final entered pass32 pass65 selected replaced tests skipped stopped cpu_s best_merit gap best_m probability'.split())
    blocks,m,rows=(32,8507786,[(16,569)]) if a.train else (16,16777217,list(enumerate([566,567,568,566,566,569],1)))
    for row,cut in rows:
        data=model(a,row,m,blocks,cut+7)
        order=list(itertools.permutations(gates(cut)))[(row-1)%6]
        for rep,configs in enumerate((order,order[::-1]),1):
            for j,gate in enumerate(configs,1):
                out,log=run(a,row,m,blocks,gate)
                keep,counts=select(data,gate)
                assert len(keep)==int(log[2]) and counts==list(map(int,log[14:19:2]))
                best=max(((float(t[0]),int(t[1]),int(t[5])) for t in map(str.split,out.splitlines())),default=(0.,0,0))
                if best[2]:assert best[2] in {r[0] for r in keep}
                write([row,m,blocks*16384,rep,j,*gate,*counts,len(keep),sum(r[1]>cut for r in keep),
                       log[4],log[12],log[10],log[8][:-1],*best,f'{math.fsum(r[5] for r in keep)*1.e-13:.12g}'])
                sys.stdout.flush()
if __name__=='__main__':pilot()
