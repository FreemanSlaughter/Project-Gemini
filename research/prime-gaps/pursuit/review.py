"""Replay the overall-merit experiments with exact comparisons and independent proofs."""
import argparse
import csv
import io
import math
import os
import re
import subprocess
import sys
from decimal import Decimal as D, getcontext
from pathlib import Path

getcontext().prec=64
HERE=Path(__file__).resolve().parent
ROOT=Path(os.environ.get('GAP_ROOT', HERE.parent))
VERIFY=ROOT/'verify'
sys.path.insert(0,str(ROOT/'target42'))
from threshold import cutoff
from audit import P, G
STEP=16384
# label, bound, length, start, blocks, row => maximum survivors
GROUPS=[
    ('x',137,3950,457368000,15500,{1:181,2:182}),
    ('x',137,3950,15000000,15500,{3:184,4:184}),
    ('y',137,3950,268952000,27000,{3:184,4:184}),
    ('w',137,5900,15000000,42500,{1:295,2:294,3:294,4:295}),
    ('s',137,4450,15000000,42500,{1:210,2:213,3:212,4:209}),
    ('b',331,13900,2500000000,12000,{1:578,2:579,3:580,4:579}),
]
PRIMES=[q for q in range(2,16385) if all(q%d for d in range(2,math.isqrt(q)+1))]


def expand(expr):
    expr=expr.replace(' ','')
    if expr.isdecimal():
        return int(expr)
    prim=re.fullmatch(r'(\d+)\*(\d+)#(?:/(\d+))?([+-]\d+)',expr)
    if prim and int(prim[2])<=PRIMES[-1]:
        base=int(prim[1])*math.prod(p for p in PRIMES if p<=int(prim[2]))
        q,r=divmod(base,int(prim[3] or '1'))
        if r:
            raise ValueError('Nonintegral start')
        return q+int(prim[4])
    power=re.fullmatch(r'(\d+)\^(\d+)([+-]\d+)',expr)
    if power:
        return int(power[1])**int(power[2])+int(power[3])
    raise ValueError('Unknown catalogue form '+expr)


def catalogue():
    fields={}
    with (ROOT/'records/allgaps.sql').open() as f:
        for line in f:
            if not line.startswith('INSERT INTO gaps VALUES('):
                continue
            values=next(csv.reader([line.partition('(')[2].strip()[:-2]],quotechar="'"))
            if int(values[0])>25000:
                break
            fields[int(values[0])]=values[-1]
    # Compare to the two discoveries from the previous campaign as well.
    with (ROOT/'campaign/results.tsv').open() as f:
        for row in csv.DictReader(f,delimiter='\t'):
            if int(row['first_prime'])<int(row['listed_start']):
                fields[int(row['gap'])]=row['first_prime']
    if expand(fields[G])!=P:
        raise ValueError('Wrong incumbent')
    return fields


def cover(p,n,k,folder=HERE):
    qlist=[q for q in PRIMES if q<=p]
    src=(folder/f'cover/custom.{n}.{p}').read_text().splitlines()[k-1]
    c,*r=map(int,src.split())
    a=math.prod(qlist)
    b=sum(-x*(a//q)*pow(a//q,-1,q) for x,q in zip(r,qlist,strict=True))%a
    if any(not 0<=x<q or (b+x)%q for x,q in zip(r,qlist,strict=True)):
        raise ValueError('Invalid residue in row '+str(k))
    if sum(math.gcd(b+x,a)==1 for x in range(n))!=c:
        raise ValueError(f'Incorrect cover size in row {k}')
    return a,b


def survivors(center,n,p):
    ok=bytearray([1])*n
    limit=7000 if p<=139 else 16384
    for q in PRIMES:
        if q>limit:
            break
        start=(-center)%q
        ok[start::q]=bytes(len(range(start,n,q)))
    return sum(ok)


def check_progress(progress, blocks, tag):
    expected=[(i+1)*STEP for i in range(0,blocks-1,256)]+[blocks*STEP]
    previous=(0,0,0,D(0))
    for line,windows in zip(progress,expected,strict=True):
        words=line.split()
        seen,selected,tests=[int(words[i]) for i in (0,2,4)]
        best=D(words[6])
        if (words[1:8:2]!=['centers','selected','tests','best']
                or seen!=windows or not 0<=selected-previous[1]<=seen-previous[0]
                or tests<previous[2] or best<previous[3]):
            raise ValueError(f'Bad progress log {tag}')
        previous=seen,selected,tests,best


def check_classes():
    # Verify the frozen input rows against the separate optimization studies.
    paths = {3950:'novelcovers/triple.3950.137',4450:'cover4450/cover/custom.4450.137',
             5900:'highcovers/cover/custom.5900.137',13900:'covers331/cover/custom.13900.331'}
    ranges=[]
    for group,p,n,start,blocks,cuts in GROUPS:
        src=(HERE/f'cover/custom.{n}.{p}').read_text().splitlines()
        study=(ROOT/paths[n]).read_text().splitlines()
        for row in cuts:
            if src[row-1]!=study[row-1]:
                raise ValueError(f'Cover changed since ranking {group}{row}')
            a,b=cover(p,n,row)
            low,high=start*a+b,(start+blocks*STEP-1)*a+b+n-1
            for c,d,l,h in ranges:
                if low>h or high<l:
                    continue
                step=math.gcd(a,c)
                if min((b-d)%step,(d-b)%step)<13900:
                    raise ValueError('Possibly overlapping window ranges')
            ranges.append((a,b,low,high))


def results(partial):
    if not partial:
        check_classes()
    catalog=catalogue()
    hits,counts=[],[]
    for group,p,n,start,blocks,cuts in GROUPS:
        for k,cut in cuts.items():
            tag=f'{group}{k}'
            path=HERE/'logs'/(tag+'.txt')
            if partial and not path.exists():
                continue
            a,b=cover(p,n,k)
            progress=path.with_suffix('.log').read_text().splitlines()
            if not progress and partial:
                continue
            last=progress[-1].split()
            if not partial:
                check_progress(progress,blocks,tag)
            candidates=[]
            for line in path.read_text().splitlines():
                printed,*data=line.split()
                g,lo,hi,row,mult,x,y=map(int,data)
                center=a*mult+b
                m=D(g)/D(lo).ln()
                if not (row==k and start<=mult<start+blocks*STEP and lo==center+x
                        and hi==center+y and hi-lo==g and x<n//2<=y
                        and abs(D(printed)-m)<D('1e-9')):
                    raise ValueError('Bad log row '+line)
                old=expand(catalog[g])
                candidates.append((m,g,lo,hi,mult,x,y,old))
            if partial and not candidates:
                continue
            best=max(candidates)[0]
            if not partial and abs(D(last[6])-best)>D('0.000051'):
                raise ValueError(f'Mismatched best {tag}')
            counts.append([tag,p,n,start,start+blocks*STEP-1,cut,*[int(last[i]) for i in (0,2,4)],f'{best:.12f}'])
            for m,g,lo,hi,mult,x,y,old in candidates:
                if m<min(best,D(24)) and old<=lo:
                    continue
                size=survivors(a*mult+b,n,p)
                if size>cut:
                    raise ValueError('Window failed cutoff')
                required,_=cutoff(lo)
                previous=D(g)/D(old).ln()
                hits.append((m,tag,mult,x,y,size,g,lo,hi,old,previous,required))
    if len({row[7] for row in hits})!=len(hits):
        raise ValueError('Duplicate pairs')
    print('Windows, selected, tests',*(sum(row[i] for row in counts) for i in (6,7,8)),flush=True)
    return sorted(hits,reverse=True),counts


def replay(row,generate,folder=HERE):
    m,tag,mult,x,y,size,g,lo,hi,old,previous,required=row
    path=folder/'proofs'/f'{tag}-{mult}'
    w=path.with_suffix('.tsv')
    e=path.with_suffix('.json')
    if generate:
        path.parent.mkdir(exist_ok=True)
        if not w.exists():
            exe=Path(os.environ.get('GAPCHECK',VERIFY/'gapcheck'))
            subprocess.run([exe,str(lo),str(g),w],check=True,stdout=subprocess.DEVNULL)
        if not e.exists():
            subprocess.run([sys.executable,VERIFY/'certify.py',str(lo),str(g),e],check=True,stdout=subprocess.DEVNULL)
    with w.open() as f:
        if f.readline().split()!=['gap-v1',str(lo),str(g)]:
            raise ValueError('Proof and result disagree')
    subprocess.run([sys.executable,VERIFY/'replay.py',w,e],check=True,stdout=subprocess.DEVNULL)
    print(f'Proved {tag} gap {g} merit {m:.12f} prior {previous:.12f} target {required}',flush=True)
    return [tag,mult,x,y,size,g,lo,hi,f'{m:.15f}',old,f'{previous:.15f}',f'{m-previous:.15f}',required,required-g]


def save(name,columns,rows,write,folder=HERE):
    f=io.StringIO()
    writer=csv.writer(f,delimiter='\t',lineterminator='\n')
    writer.writerow(columns.split())
    writer.writerows(rows)
    path=folder/name
    if write:
        path.write_text(f.getvalue())
    elif path.read_text()!=f.getvalue():
        raise ValueError(f'Table differs from logs and proofs: {name}')


def main():
    args=argparse.ArgumentParser(description=__doc__)
    modes=args.add_mutually_exclusive_group()
    modes.add_argument('--generate',action='store_true',help='Create missing proofs and write tables')
    modes.add_argument('--partial',action='store_true',help='Inspect an unfinished run without proofs')
    opt=args.parse_args()
    hits,counts=results(opt.partial)
    if opt.partial:
        for m,t,mult,x,y,c,g,lo,hi,old,prior,goal in hits:
            print(f'{t} {mult} {g} {m:.12f} {m-prior:+.8f} {goal}')
        return
    records=[replay(row,opt.generate) for row in hits]
    save('counts.tsv','run primorial_bound window_length first_m last_m cutoff windows selected screens best_merit',
         counts,opt.generate)
    save('results.tsv','run multiplier left_offset right_offset survivors gap first_prime second_prime merit previous_start previous_merit delta minimum_gap_for_overall_record shortfall',records,opt.generate)


if __name__=='__main__':
    main()
