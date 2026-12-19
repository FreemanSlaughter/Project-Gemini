"""Scan fresh rows with the staged sieve. Also reproduce selected blocks and estimate yield."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse
import csv
import math
import os
import re
import subprocess
import sys
from groups import GROUPS,BASE,limits

here = Path(__file__).resolve().parent
root = Path(os.environ.get('GAP_ROOT',here.parent))
tag,p,n,start,blocks,k,cuts = GROUPS[0]

def args(exe,i,first,count,dump=False):
    a,b,c,d = limits(i)
    return [exe,*map(str,[n,i,first,count,a,k,'dump' if dump else 'cascade',b,c,d])]

def scan(exe):
    logs = here/'logs'
    logs.mkdir(exist_ok=True)
    def trial(i):
        with (logs/f'{tag}{i}.txt').open('w') as out,(logs/f'{tag}{i}.log').open('w') as err:
            subprocess.run(args(exe,i,start,blocks),cwd=here,check=True,stdout=out,stderr=err)
        print('Finished',tag+str(i),flush=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(trial,BASE))

def run(*a):
    trial=subprocess.run(args(*a),cwd=here,check=True,text=True,capture_output=True)
    return trial.stdout,re.sub(r' best [0-9.e+-]+s',' best',trial.stderr)

def compare(exe,ref):
    with (here/'results.tsv').open() as f:
        results=list(csv.DictReader(f,delimiter='\t'))
    print('run first_m pairs selected tests skipped')
    for i in BASE:
        checks={}
        for row in results:
            if row['run']==tag+str(i):
                m=int(row['multiplier'])
                first=start+16384*((m-start)//16384)
                checks.setdefault(first,set()).add((m,int(row['first_prime']),int(row['second_prime'])))
        if not checks:raise ValueError('Missing best pair')
        for first,needed in sorted(checks.items()):
            out,log=run(exe,i,first,1)
            if (out,log)!=run(ref,i,first,1):raise ValueError('GMP mismatch')
            pairs={(int(v[5]),int(v[2]),int(v[3])) for v in map(str.split,out.splitlines())}
            if not needed<=pairs:raise ValueError('Missing pair')
            fields=log.split()
            print(tag+str(i),first,len(needed),fields[2],fields[4],fields[11],flush=True)

def estimate(exe):
    print('run','windows','base_selected','cascade_selected','new','base_expected','cascade_expected',sep='\t')
    for i in BASE:
        data=[]
        for j in range(4):
            first=start+16384*((2*j+1)*blocks//8-4)
            out,log=run(exe,i,first,8,True)
            data.extend([int(c),int(x),int(y),int(z),float(s)] for m,c,x,y,z,s in map(str.split,out.splitlines()))
        base=[r for r in data if r[0]<=BASE[i]]
        chosen=[r for r in data if all(t<=l for t,l in zip(r[:4],limits(i),strict=True))]
        def mass(rows):return format(1e-13*math.fsum(r[-1] for r in rows),'.12g')
        print(tag+str(i),524288,len(base),len(chosen),sum(r[0]>BASE[i] for r in chosen),
              mass(base),mass(chosen),sep='\t',flush=True)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('task',choices=['scan','compare','estimate'])
    parser.add_argument('--binary',type=Path)
    opt=parser.parse_args()
    with TemporaryDirectory() as tmp:
        def build(name,flags):
            path=Path(tmp)/name
            subprocess.run([sys.executable,root/'rank8/compile.py','-o',path,*flags],check=True)
            return path
        exe=opt.binary.resolve() if opt.binary else build('fast',[])
        if opt.task=='compare':compare(exe,build('reference',['--gmp']))
        elif opt.task=='estimate':estimate(exe)
        else:scan(exe)
if __name__=='__main__':main()
