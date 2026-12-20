"""Design disjoint 409# sibling patterns for a matched comparison."""
from pathlib import Path
import argparse
from math import prod,gcd
import csv
import random
import sys
import subprocess
from collections import defaultdict

here=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('--root',type=Path,default=here.parent)
p.add_argument('--rank',type=Path)
p.add_argument('--output',type=Path,default=here)
args=p.parse_args()
root=args.root.resolve()
sys.path.insert(0,str(root/'pursuit'))
from review import PRIMES,expand,cutoff
primes=[q for q in PRIMES if q<=409]
A=prod(primes)
cover=args.output/'cover/custom.15200.409'
num=56

def start(r):
    return -sum(a*(A//q)*pow(A//q,-1,q) for q,a in zip(primes,r,strict=True))%A

def distance(a,b,m):
    return min((a-b)%m,(b-a)%m,(a+b)%m,(-a-b)%m)

def previous():
    # Compare even when the multiplier ranges are themselves disjoint.
    old=defaultdict(set)
    for folder in ('aim','early359','expansion','frontier','cascade','staged9','higher397','width9'):
        d=root/folder
        for path in (d/'cover').glob('custom.*'):
            if folder=='staged9' and path.name!='custom.13800.367':continue
            p=int(path.suffix[1:])
            if p<359:continue
            m=prod(q for q in primes if q<=p)
            for line in path.read_text().splitlines():
                rs=list(map(int,line.split()[1:]))
                assert len(rs)==sum(q<=p for q in primes)
                b=start(rs+[0]*(len(primes)-len(rs)))
                old[p].add(b%m)
    assert set(old)=={359,367,379,397,401}
    assert len(old[367])==154 and len(old[397])==8
    old[409]=set()
    for line in (root/'records/allgaps.sql').open():
        if not line.startswith('INSERT INTO gaps VALUES('):continue
        row=next(csv.reader([line.partition('(')[2].strip()[:-2]],quotechar="'"))
        if 164<=int(row[8])<=172:old[409].add(expand(row[9]))
    return [(p,prod(q for q in primes if q<=p),old[p]) for p in sorted(old)]

prior=previous()
def separations(b):
    return [min(distance(b,z,m) for z in pool) for _,m,pool in prior]

def rank(wheel,rows):
    batch=''.join(' '.join(map(str,values))+'\n' for values in rows)
    raw=subprocess.check_output([args.rank,str(wheel)],input=batch,text=True)
    return [tuple(map(int,row[:4]))+(float(row[4]),) for row in map(str.split,raw.splitlines())]

def choose():
    source=[list(map(int,line.split()[1:])) for line in (root/'covers8/cover/custom.15200.401').read_text().splitlines()]
    with (root/'covers8/rows.tsv').open() as f:
        anchor=[int(r['origin']) for r in csv.DictReader(f,delimiter='\t')]
    # At each small change choose the best non-anchor residue at this prime.
    first=[]
    for i,r in enumerate(source):
        for q,t in zip(primes[:-1],r,strict=True):
            if 307<=q<=367 and anchor[i]%q==t:
                first.append([i,q,*r])
    parents=[]
    used=set()
    for i,q,a,n,mass in sorted(rank(401,first),key=lambda t:-t[-1]):
        if (i,q) in used or a==anchor[i]%q:continue
        used.add((i,q))
        r=source[i].copy()
        r[primes.index(q)]=a
        if any(distance(start(r+[0]),start(t+[0]),A//409)<=10**6 for *_,t in parents):continue
        if min(separations(start(r+[0]))[:-1])<=10**6:continue
        parents.append((i,q,a,n,mass,r))
        if len(parents)==num:break
    assert len(parents)==num
    second=[[i,409,*r,0] for i,(*_,r) in enumerate(parents)]
    scores=defaultdict(dict)
    for i,q,a,n,mass in rank(409,second):scores[i][a]=(n,mass)
    rng=random.Random(4097600)
    cover.parent.mkdir(exist_ok=True,parents=True)
    with (args.output/'rows.tsv').open('w') as table,cover.open('w') as output:
        print('row','parent','source','change','residue','choice','anchor','strike409','count','score','cut16','cut32','cut65','cut196',sep='\t',file=table)
        row=0
        for i,(src,q,r,_,_,pattern) in enumerate(parents):
            data=scores[i]
            assert len(data)==409
            choices={'random':rng.randrange(409),'anchor':anchor[src]%409,
                     'count':min(data,key=lambda x:(data[x][0],x)),
                     'model':max(data,key=lambda x:data[x][1]),
                     'alternate':max((x for x in data if x!=anchor[src]%409),key=lambda x:data[x][1])}
            for a in dict.fromkeys(choices.values()):
                n,mass=data[a]
                label='+'.join(k for k,v in choices.items() if v==a)
                # Transport cuts from a 401# row with 1,050 survivors and coarse cutoff 621.
                # The four constants are the original calibrated staged caps for that row.
                caps=[]
                for level,limit in zip((16384,32768,65536,196607),(629,584,544,490)):
                    v=prod(1-1/p for p in sieveprimes if 409<p<=level)
                    caps.append(round(limit+(n-1050*408/409)*v))
                row+=1
                print(n,*pattern,a,file=output)
                print(row,i+1,src+1,q,r,label,anchor[src],a,n,f'{mass:.12g}',*caps,sep='\t',file=table)

def audit():
    minima=[A]*(len(prior)+1)
    seen=[]
    with (args.output/'rows.tsv').open() as f:design=list(csv.DictReader(f,delimiter='\t'))
    for row,line in zip(design,cover.read_text().splitlines(),strict=True):
        c,*r=map(int,line.split())
        b=start(r)
        assert all(0<=a<p and (b+a)%p==0 for p,a in zip(primes,r,strict=True))
        assert c==int(row['count'])==sum(gcd(b+x,A)==1 for x in range(15200))
        assert (b+A*(7*16384+1)+15200).bit_length()<=569
        assert (b+A*(8*16384+1)+15200).bit_length()>569
        d=[*separations(b),min((distance(b,z,A) for z in seen),default=A)]
        minima=list(map(min,minima,d))
        seen.append(b)
    assert min(minima)>10**6
    print('409# bits, multiplier ceiling before offset, complete blocks')
    print(A.bit_length(),(2**569-1)//A,7)
    print('Rows',len(seen),'total distinct windows',len(seen)*7*16384)
    print('Strict winning gaps at extreme window edges',cutoff(A+min(seen))[0],cutoff(7*16384*A+max(seen)+15199)[0])
    for (bound,m,pool),v in zip(prior,minima):
        print('Minimum distance for',len(pool),'prior starts modulo',str(bound)+'#',v)
    print('Minimum pair distance modulo 409#',minima[-1])

if args.rank:
    bits=bytearray([1])*196608
    for i in range(2,444):
        if bits[i]:bits[i*i::i]=bytes(len(range(i*i,len(bits),i)))
    sieveprimes=[q for q in range(2,len(bits)) if bits[q]]
    choose()
audit()
