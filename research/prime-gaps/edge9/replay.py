"""Paired fixed-rule runs. Each timing pass uses both methods on identical windows."""
import argparse
import math
import os
from pathlib import Path
import subprocess
import sys
here=Path(__file__).resolve().parent

def parse():
    p=argparse.ArgumentParser()
    p.add_argument('--root',type=Path,default=here.parent)
    p.add_argument('--campaign',type=Path)
    p.add_argument('--build',type=Path,default=here/'build')
    a=p.parse_args()
    a.root=a.root.resolve()
    a.campaign=(a.campaign or a.root/'staged9').resolve()
    a.build=a.build.resolve()
    os.environ['GAP_ROOT']=str(a.root)
    sys.path.insert(0,str(a.campaign))
    return a

def groups():
    from groups import GROUPS,limits
    for i in range(1,9):
        for tag in ('bd' if i%2 else 'db'):
            _,p,n,start,blocks,k,_=next(g for g in GROUPS if g[0]==tag)
            first=start+((2*i-1)*blocks//16-8)*16384
            assert start<=first and first+16*16384<=start+blocks*16384 and k==56
            yield p,n,i,first,limits(tag,i)

def run(a,group,policy,mode='cascade',blocks=16):
    p,n,i,first,(c,x,y,d)=group
    args=[n,i,first,blocks,c,56,mode,x,y,d]
    proc=subprocess.run([a.build/f'{policy}{p}',*map(str,args)],text=True,cwd=a.campaign,capture_output=True,check=True)
    t=proc.stderr.splitlines()[-1].split()
    assert int(t[0])==blocks*16384
    return t,[s.split() for s in proc.stdout.splitlines()]

def dump(a,group):
    p,n,i,first,(c,x,y,d)=group
    t,raw=run(a,group,'edge','dump')
    data={}
    for line in raw:
        m,v,w,z,r,q=map(int,line[:6])
        s=float(line[6])*1.e-13
        assert first<=m<first+16*16384 and m not in data
        assert v>=w>=z>=r>=q>0 and v<=c and w<=x and z<=y and r<=d+1 and 0<s<1
        data[m]=(v,w,z,r,q,s)
    assert len(data)==int(t[20])
    return data

def main():
    a=parse()
    print('wheel row first windows c16 c32 c65 c196 c262 pass order policy selected marked unique tests skips early cpu_s mass best gap m',flush=True)
    for group in groups():
        p,n,i,first,limits=group
        data=dump(a,group)
        d=limits[-1]
        bound=(440*d+225)//450
        keep={'base':{m for m,(*_,r,q,s) in data.items() if r<=d},
              'edge':{m for m,(*_,r,q,s) in data.items() if r<=d-2 or q<=bound}}
        marked=sum(r>d-2 for *_,r,q,s in data.values())
        for rep in (1,2):
            for j in (1,2):
                edge=(i+rep+j)%2==0
                name,other=('edge','base') if edge else ('base','edge')
                t,out=run(a,group,name)
                chosen=keep[name]
                assert len(chosen)==int(t[2])
                if edge: assert marked==int(t[20])
                assert all(int(h[5]) in chosen for h in out)
                hit=max(out,key=lambda h:float(h[0]))
                mass=math.fsum(data[m][-1] for m in chosen)
                print(p,i,first,t[0],*limits,bound,rep,j,name,t[2],marked if edge else 0,len(chosen-keep[other]),
                      t[4],t[12],t[10],t[8][:-1],f'{mass:.15g}',hit[0],hit[1],hit[5],flush=True)
if __name__=='__main__':main()
