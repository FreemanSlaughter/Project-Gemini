"""Independently check scores by conditioning on every possible nearest left prime."""
import argparse
import math
import subprocess
from pathlib import Path

here=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('--root',type=Path,default=here.parent)
p.add_argument('--exe',type=Path,default=Path('search'))
p.add_argument('--ref',type=Path,default=Path('reference'))
a=p.parse_args()
folder=a.root/'early359'
covers=(folder/'cover/custom.13600.359').read_text().splitlines()
n,k,h=13600,56,6800
isprime=bytearray([1])*262145
for d in range(2,513):
    if isprime[d]:
        isprime[d*d::d]=bytes(len(range(d*d,len(isprime),d)))
primes=[i for i in range(2,len(isprime)) if isprime[i]]
P=math.prod(q for q in primes if q<=359)

def origin(index):
    r=list(map(int,covers[index-1].split()))[1:]
    b=0
    for q,x in zip((q for q in primes if q<=359),r,strict=True):
        b-=x*(P//q)*pow(P//q,-1,q)
    return b%P

def model(start,L,depth):
    goal=int(L*42.540184521013998)+1
    inside=outside=1/L
    alive=bytearray([1])*(2*goal)
    edge=start+h-goal
    for q in primes:
        if q>depth:break
        inside/=1-1/q
        if q<=359:
            outside/=1-1/q
            at=(-edge)%q
            alive[at::q]=bytes(len(range(at,len(alive),q)))
        else:
            at=(-start)%q+goal-h
            alive[at:goal+h:q]=bytes(len(range(at,goal+h,q)))
        if q==16381:
            left=[d for d in range(1,h+1) if alive[goal-d]][k-1]
            right=[d for d in range(h) if alive[goal+d]][k-1]
    # right_empty[t] gives no right prime at distances 0 through t-1
    right_empty=[1.]
    for j in range(goal):
        prob=inside if j<h else outside
        right_empty.append(right_empty[-1]*(1-prob*alive[goal+j]))
    left_empty=1.
    score=0.
    for d in range(1,goal):
        if alive[goal-d]:
            prob=inside if d<=h else outside
            if d>left:
                score+=left_empty*prob*right_empty[max(goal-d,right+1)]
            left_empty*=1-prob
    score+=left_empty*right_empty[right+1]
    return sum(alive[goal-h:goal+h]),score*1.e13

def run(exe,row,first,blocks,depth,threshold):
    cmd=[exe.resolve(),*map(str,[n,row,first,blocks,566,k,depth,threshold])]
    proc=subprocess.run(cmd,cwd=folder,text=True,capture_output=True,check=True)
    log=proc.stderr.splitlines()[-1].split()
    return proc.stdout,log[:8]+log[9:]

print('row first blocks depth checks max_relative_error selected tests skipped')
for row,first,blocks,depth in [(5,66011712,2,65536),(7,88007000,2,131072),(8,95485760,2,196607)]:
    B=origin(row)
    L=math.log(B+P*(first+blocks*8192))
    out,log=run(a.exe,row,first,blocks,depth,-1)
    table=out.splitlines()
    errors=[]
    for line in table[::max(1,len(table)//12)]:
        m,c,d,x,y=line.split()
        for q,expected,score in [(16384,int(c),float(x)),(depth,int(d),float(y))]:
            total,value=model(B+P*int(m),L,q)
            assert total==expected
            errors.append(abs(value-score)/score)
    assert max(errors)<1.e-10
    fast=run(a.exe,row,first,blocks,depth,2.2)
    reference=run(a.ref,row,first,blocks,depth,2.2)
    assert fast==reference
    log=fast[1]
    assert int(log[2])==sum(float(line.split()[4])>=2.2 for line in table)
    print(row,first,blocks,depth,len(errors),f'{max(errors):.2g}',log[2],log[4],log[11])
