"""Run the staged sieve, replay all retained blocks and estimate merit opportunities."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from tempfile import TemporaryDirectory
import argparse
import csv
import math
import re
import subprocess
import sys
from groups import HERE,ROOT,GROUPS,BASE,limits

def command(exe,group,i,first,count,dump=False):
    tag,p,n,start,blocks,k,cuts=group
    a,b,c,d=limits(tag,i)
    return [exe,*map(str,[n,i,first,count,a,k,'dump' if dump else 'cascade',b,c,d])]

def scan(exe,group):
    tag,p,n,start,blocks,k,cuts=group
    logs=HERE/'logs'
    logs.mkdir(exist_ok=True)
    def trial(i):
        with (logs/f'{tag}{i}.txt').open('w') as out,(logs/f'{tag}{i}.log').open('w') as err:
            subprocess.run(command(exe,group,i,start,blocks),cwd=HERE,check=True,stdout=out,stderr=err)
        print('Finished',tag+str(i),flush=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(trial,cuts))

def build(path,p,*flags):
    subprocess.run([sys.executable,ROOT/'rank8/compile.py','--wheel',str(p),'-o',path,*flags],check=True)
    return path

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('task',choices=['scan','compare','estimate'])
    parser.add_argument('group',choices=[g[0] for g in GROUPS])
    parser.add_argument('--binary',type=Path)
    opt=parser.parse_args()
    group=next(g for g in GROUPS if g[0]==opt.group)
    with TemporaryDirectory() as tmp:
        p=group[1]
        flags=['--prefix-counts'] if opt.task=='estimate' else []
        exe=opt.binary.resolve() if opt.binary else build(Path(tmp)/'fast',p,*flags)
        if opt.task=='scan':scan(exe,group)
        elif opt.task=='compare':compare(exe,group,build(Path(tmp)/'ref',p,'--gmp'))
        else:estimate(exe,group)

def run(*args):
    r=subprocess.run(command(*args),cwd=HERE,text=True,capture_output=True,check=True)
    return r.stdout,re.sub(r' best [0-9.e+-]+s',' best',r.stderr)

def compare(exe,group,ref):
    tag,p,n,start,blocks,k,cuts=group
    with (HERE/'results.tsv').open() as f:
        results=list(csv.DictReader(f,delimiter='\t'))
    print('run first_m pairs selected tests skipped')
    for i in cuts:
        checks={}
        for row in results:
            if row['run']==tag+str(i):
                m=int(row['multiplier'])
                first=start+16384*((m-start)//16384)
                checks.setdefault(first,set()).add((m,int(row['first_prime']),int(row['second_prime'])))
        if not checks:raise ValueError('Missing best pair')
        for first,needed in sorted(checks.items()):
            out,log=run(exe,group,i,first,1)
            if (out,log)!=run(ref,group,i,first,1):raise ValueError('GMP mismatch')
            pairs={(int(v[5]),int(v[2]),int(v[3])) for v in map(str.split,out.splitlines())}
            if not needed<=pairs:raise ValueError('Missing pair')
            fields=log.split()
            print(tag+str(i),first,len(needed),fields[2],fields[4],fields[11],flush=True)

def estimate(exe,group):
    sys.path[:0]=[str(ROOT/'pursuit'),str(ROOT/'rank8')]
    from review import cover
    from check import primes
    alpha=math.prod(p/(p-1) for p in primes)
    tag,p,n,start,blocks,k,cuts=group
    print('run','windows','baseline','staged','added','mean_remaining','pass_probability',
          'base_expected','staged_expected','extra_third','extra_final','extra_expected',sep='\t')
    for i in cuts:
        step,b=cover(p,n,i,HERE)
        x,y,z,w=limits(tag,i)
        coarse=BASE[tag][i]
        assert coarse<=x
        base=[]
        chosen=[]
        extra=[]
        added=passed=0
        remain=[]
        probs=[]
        for j in range(4):
            first=start+16384*((2*j+1)*blocks//8-4)
            raw,log=run(exe,group,i,first,8,True)
            data=raw.splitlines()
            fields=log.splitlines()[-1].split()
            assert len(data)==int(fields[fields.index('entered')+1])
            for line in data:
                m,c,d,e,f,s,r=line.split()
                m,c,d,e,f,r=map(int,(m,c,d,e,f,r))
                s=float(s)
                assert c<=x and 0<=r<=2*k and e<=d<=c and f<=e
                if c<=coarse:base.append(s)
                if d>y or e>z+8:continue
                if e>z:
                    passed+=1
                    if f<=w:extra.append(s)
                    continue
                if f>w:continue
                chosen.append(s)
                added+=c>coarse
                remain.append(r)
                probs.append((1-alpha/math.log(step*m+b))**r)
        def score(scores):return format(math.fsum(scores)*1.e-13,'.12g')
        print(tag+str(i),524288,len(base),len(chosen),added,f'{sum(remain)/len(chosen):.6f}',
              f'{math.fsum(probs)/len(chosen):.12g}',score(base),score(chosen),
              passed,len(extra),score(extra),sep='\t',flush=True)

if __name__=='__main__':main()
