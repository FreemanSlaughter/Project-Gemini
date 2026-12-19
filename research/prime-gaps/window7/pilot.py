"""Run matched count and sliding filters on the fresh 359# pilot and replay the top blocks."""
import csv
from pathlib import Path
import sys
import subprocess
import argparse

here=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('--root',type=Path,default=here.parent)
p.add_argument('--exe',type=Path,default=Path('search'))
p.add_argument('--ref',type=Path,default=Path('reference'))
p.add_argument('--pairs',type=Path,default=Path('pairs.tsv'))
a=p.parse_args()
first=200000000
blocks=64
n=13600
depth=131072
k=56
main=(566,depth,2.22)
baseline=(560,16384,0)
folder=a.root/'early359'

def run(exe,row,start,count,config):
    cut,q,minimum=config
    cmd=[exe.resolve(),*map(str,[n,row,start,count,cut,k,q,minimum])]
    r=subprocess.run(cmd,text=True,cwd=folder,check=True,capture_output=True)
    log=r.stderr.splitlines()[-1].split()
    assert int(log[0])==count*16384
    return [x.split() for x in r.stdout.splitlines()],log

def candidates(rows):
    return {(int(r[5]),int(r[2]),int(r[3])) for r in rows}

out=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n')
out.writerow('row mode first windows selected tests skipped stopped cpu_s modeled_mass rate best_merit gap best_m'.split())
with a.pairs.open('w') as f:
    pairout=csv.writer(f,delimiter='\t',lineterminator='\n')
    pairout.writerow('row mode multiplier left_offset right_offset gap merit first_prime second_prime'.split())
    for row in range(1,5):
        scores,metrics=run(a.exe,row,first,blocks,(566,depth,-1))
        assert int(metrics[14])==len(scores)
        for config in ((baseline,main) if row%2 else (main,baseline)):
            mode='count' if config==baseline else 'sliding'
            selection={int(t[0]):float(t[4])*1e-13 for t in scores
                       if int(t[1])<=config[0] and float(t[4])>=config[2]}
            mass=sum(selection.values())
            records,log=run(a.exe,row,first,blocks,config)
            assert len(selection)==int(log[2])
            top=max(records,key=lambda r:float(r[0]))
            assert abs(float(top[0])-float(log[6]))<0.000051
            for r in records:
                if r!=top and float(r[0])<=24:continue
                score,g,lo,hi,index,m,x,y=r
                start=first+((int(m)-first)//16384)*16384
                assert int(m) in selection
                matched,base=run(a.exe,row,start,1,config)
                other,ref=run(a.ref,row,start,1,config)
                assert candidates(matched)==candidates(other)
                assert (int(m),int(lo),int(hi)) in candidates(matched)
                assert base[:8]+base[9:]==ref[:8]+ref[9:]
                pairout.writerow([row,mode,m,x,y,g,score,lo,hi])
            sec=float(log[8][:-1])
            out.writerow([row,mode,first,blocks*16384,log[2],log[4],log[12],log[10],sec,
                         f'{mass:.11g}',f'{mass/sec:.10g}',top[0],top[1],top[5]])
            f.flush()
            sys.stdout.flush()
