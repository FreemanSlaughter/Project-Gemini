"""Transfer four stage limits to a different sieve width without moving the midpoint."""
import csv
import math
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import itertools
import subprocess
import statistics
root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent.parent
here=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'pursuit'))
from review import cover
sys.path.insert(0,str(root/'rank8'))
from check import primes
qs=[p for p in primes if p<=367]
survival=[math.prod(1-1/p for p in primes if 367<p<=depth) for depth in [16384,32768,65536,196607]]
widths=(12000,13200,13800,14400)

def transform(line,n,baseline):
    c,*rs=map(int,line.split())
    new=[(r+(n-13800)//2)%q for r,q in zip(rs,qs,strict=True)]
    ok=bytearray([1])*n
    for r,q in zip(new,qs):
        ok[r::q]=bytes(len(range(r,n,q)))
    count=sum(ok)
    def offset(t,v):return round(count*v-.5+(t+.5-c*v)*math.sqrt(count/c))
    base=[baseline+7,*(round(baseline*d/569) for d in (534,497,450))]
    staged=tuple(offset(t,v) for t,v in zip(base,survival))
    return ' '.join(map(str,[count,*new])),round(count*survival[0]-.5+(baseline+.5-c*survival[0])*math.sqrt(count/c)),staged

def benchmark():
    with TemporaryDirectory() as tmp:
        folder=Path(tmp)
        (folder/'cover').mkdir()
        exe=folder/'scan'
        if len(sys.argv)>2:exe=Path(sys.argv[2]).resolve()
        else:subprocess.run([sys.executable,root/'rank8/compile.py','--wheel','367','-o',exe],check=True)
        src=root/'cascade'
        srcrows=(src/'cover/custom.13800.367').read_text().splitlines()
        ref=list(csv.DictReader((src/'rows.tsv').open(),delimiter='\t'))
        policies={}
        for n in widths:
            with (folder/'cover'/f'custom.{n}.367').open('w') as f:
                for i in range(1,9):
                    text,_,limits=transform(srcrows[i-1],n,int(ref[i-1]['cutoff']))
                    policies[n,i]=limits
                    print(text,file=f)
        table=csv.writer(sys.stdout,delimiter='\t',lineterminator='\n')
        table.writerow('row width trial slot max16 max32 max65 max196 selected tests skipped rejected score42 merit gap multiplier seconds'.split())
        start=24641537
        for i in range(1,9):
            a,b=cover(367,13800,i,src)
            def call(n,dump=False):
                x,y,z,w=policies[n,i]
                cmd=[exe,*map(str,[n,i,start,12,x,56,'dump' if dump else 'cascade',y,z,w])]
                result=subprocess.run(cmd,cwd=folder,check=True,capture_output=True,text=True)
                return list(map(str.split,result.stdout.splitlines())),result.stderr.splitlines()[-1].split()
            scored={}
            for n in widths:
                assert cover(367,n,i,folder)==(a,b+(13800-n)//2)
                data,log=call(n,True)
                assert len(data)==int(log[14])
                scored[n]=[r for r in data if all(int(t)<=c for t,c in zip(r[1:5],policies[n,i],strict=True))]
            j=(i-1)%4
            order=widths[j:]+widths[:j]
            if i>4:order=order[::-1]
            for trial,seq in enumerate((order,order[::-1]),1):
                for slot,n in enumerate(seq,1):
                    out,log=call(n)
                    kept=scored[n]
                    assert int(log[2])==len(kept)
                    best=max(((float(r[0]),int(r[1]),int(r[5])) for r in out),default=(0,0,0))
                    if best[2]:assert best[2] in {int(r[0]) for r in kept}
                    table.writerow([i,n,trial,slot,*policies[n,i],log[2],log[4],log[12],log[10],
                                    f'{math.fsum(float(r[5])*1.e-13 for r in kept):.12g}',*best,log[8][:-1]])
                    sys.stdout.flush()

if __name__=='__main__':benchmark()
