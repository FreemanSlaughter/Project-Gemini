"""Calibrate the fifth-layer cutoff on previously searched 367# rows."""
import argparse
import csv
import math
from pathlib import Path
import subprocess
import sys

here=Path(__file__).resolve().parent
depths=[262143,393215,524287,786431,1048575,1966079]
def parse():
    a=argparse.ArgumentParser()
    a.add_argument('--root',type=Path,default=here.parent)
    a.add_argument('--exe',type=Path,default=here/'build'/'five')
    a.add_argument('--base',type=Path,default=here/'build'/'base')
    a.add_argument('--ref',type=Path,default=here/'build'/'ref')
    a.add_argument('--timings',type=Path,help='Reuse previous per-window strike timings for reproducible selection')
    a.add_argument('--dest',type=Path,default=here/'build')
    opt=a.parse_args()
    opt.root=opt.root.resolve()
    return opt

def stage(opt,i):
    row=(opt.root/'cascade'/'stages.tsv').read_text().splitlines()[i].split()
    assert row[0]=='k'+str(i)
    return list(map(int,row[2:6]))

def run(opt,i,first,blocks,depth,add,limit=999,mode='cascade',exe=None):
    c,a,b,d=stage(opt,i)
    cmd=[13800,i,first,blocks,c,56,mode,a,b,d+add]
    if depth:cmd.extend([depth,limit])
    exe=exe or (opt.exe if depth else opt.base)
    r=subprocess.run([exe.resolve(),*map(str,cmd)],text=True,capture_output=True,check=True,cwd=opt.root/'cascade')
    t=r.stderr.splitlines()[-1].split()
    assert int(t[0])==16384*blocks
    return t,r.stdout
def prof(opt,i,first,blocks,depth):
    t,data=run(opt,i,first,blocks,depth,20,mode='dump')
    rows=[(int(m),int(c),int(d),float(s),int(b)) for m,c,d,s,b in map(str.split,data.splitlines())]
    assert len(rows)==int(t[20]) and len(rows)==len({r[0] for r in rows})
    return rows,float(t[22])

def main():
    opt=parse()
    blocks=16
    first=11534337
    frozen={}
    if opt.timings:
        with opt.timings.open() as f:
            frozen={int(r['depth']):float(r['mark_us']) for r in csv.DictReader(f,delimiter='\t')}
    with (opt.dest/'grid.tsv').open('w') as f:
        def emit(*v):
            print(*v,sep='\t',file=f,flush=True)
        emit('depth','mark_us','added','limit569','selected','mass','seconds','rate','ratio')
        for depth in depths:
            entered=p32=p65=0
            raw=[]
            spent=0.
            for i in (1,3,4):
                c,a,b,d=stage(opt,i)
                t,data=run(opt,i,first,blocks,depth,20,mode='dump')
                entered+=int(t[14]);p32+=int(t[16]);p65+=int(t[18])
                spent+=float(t[22])
                assert len(data.splitlines())==int(t[20])
                raw.extend((int(v)-d,(int(w)*450-225+d-1)//d,float(s)*1.e-13) for _,v,w,s,_ in map(str.split,data.splitlines()))
            mark=frozen[depth] if frozen else round(spent*1.e6/len(raw),6)
            fourth=0.49*blocks*16384*3+2.4*entered+4.3*p32+12.4*p65
            reference=[r for r in raw if r[0]<=0]
            score=sum(r[2] for r in reference)
            cost=fourth+126*len(reference)
            baseline=score*1.e6/cost
            emit(depth,f'{mark:.6f}',0,0,len(reference),f'{score:.12g}',f'{cost*1.e-6:.7f}',f'{baseline:.12g}','1')
            test=126*math.log(196607)/math.log(depth)
            best=(-1.,)
            for extra in range(-4,17):
                passing=[(d,s) for c,d,s in raw if c<=extra]
                price=fourth+(mark+1)*len(passing)
                for bound in range(int(450*math.log(196607)/math.log(depth))-26, int(450*math.log(196607)/math.log(depth))+24):
                    # Nearest-integer limit for the input row, with exact half counts rounded up.
                    chosen=[s for d,s in passing if d<=bound]
                    h=sum(chosen)
                    t=price+test*len(chosen)
                    best=max(best,(h*1.e6/t,extra,bound,len(chosen),h,t))
            rate,extra,bound,n,mass,cost=best
            emit(depth,f'{mark:.6f}',extra,bound,n,f'{mass:.12g}',f'{cost*1.e-6:.7f}',f'{rate:.12g}',f'{rate/baseline:.7f}')
            print(depth, mark, extra,bound,rate/baseline,flush=True)
if __name__=='__main__':main()
