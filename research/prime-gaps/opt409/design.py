"""Design a new 409# search by optimizing a changed strike with 409 already anchored."""
from pathlib import Path
import csv
from math import prod,gcd
from collections import defaultdict
import sys,argparse,subprocess

here=Path(__file__).resolve().parent
WIDTH=15200
ROWS=128
BLOCKS=7
BATCH=16384
N=BLOCKS*BATCH

def cover(path):
    return [list(map(int,line.split())) for line in path.read_text().splitlines()]
def table(path):
    with path.open() as f:return list(csv.DictReader(f,delimiter='\t'))

bits=bytearray([1])*196608
for i in range(2,444):
    if bits[i]:bits[i*i::i]=bytes(len(range(i*i,len(bits),i)))
sieve=[q for q in range(2,len(bits)) if bits[q]]
primes=[q for q in sieve if q<=409]
A=prod(primes)
def start(r,ps=primes):
    a=prod(ps)
    return -sum(x*(a//q)*pow(a//q,-1,q) for q,x in zip(ps,r,strict=True))%a
def distance(a,b,m):
    return min((a-b)%m,(b-a)%m,(a+b)%m,(-a-b)%m)
def previous(root):
    old=defaultdict(set)
    for folder in ['aim','early359','expansion','frontier','cascade','staged9','sprint9','lift9']:
        for file in (root/folder/'cover').glob('custom.*'):
            p=int(file.suffix[1:])
            if p<359:continue
            ps=[q for q in primes if q<=p]
            for c,*r in cover(file):old[p].add(start(r,ps))
    sys.path.insert(0,str(root/'pursuit'))
    from review import expand
    for line in (root/'records/allgaps.sql').open():
        if not line.startswith('INSERT INTO gaps VALUES('):continue
        row=next(csv.reader([line.partition('(')[2].strip()[:-2]],quotechar="'"))
        if 164<=int(row[8])<=172:old[409].add(expand(row[9]))
    return [(p,prod(q for q in primes if q<=p),old[p]) for p in sorted(old)]

def limits(n):
    return [round(limit+(n-1050*408/409)*prod(1-1/q for q in sieve if 409<q<=depth))
            for depth,limit in zip([16384,32768,65536,196607],[629,584,544,490])]

def choose(root,out,rank,prior):
    src=cover(root/'covers8/cover/custom.15200.401')
    origins=[int(r['origin']) for r in table(root/'covers8/rows.tsv')]
    parents=[]
    for i,((_,*r),o) in enumerate(zip(src,origins,strict=True)):
        pattern=r+[o%409]
        for j,q in enumerate(primes):
            if 257<=q<=283 and pattern[j]==o%q:
                parents.append([i,q,*pattern])
    data=''.join(' '.join(map(str,values))+'\n' for values in parents)
    scores=subprocess.check_output([rank,'409'],input=data,text=True)
    pool=[]
    for i,q,x,n,s in map(str.split,scores.splitlines()):
        i,q,x,n=map(int,[i,q,x,n])
        if x!=origins[i]%q:pool.append((float(s),i,q,x,n))
    (out/'cover').mkdir(exist_ok=True,parents=True)
    seen=[]
    use=defaultdict(int)
    with (out/'cover/custom.15200.409').open('w') as f,(out/'rows.tsv').open('w') as t:
        write=csv.writer(t,delimiter='\t',lineterminator='\n').writerow
        write('row source origin change residue count score cut16 cut32 cut65 cut196'.split())
        for score,i,q,x,n in sorted(pool,reverse=True):
            if use[i,q]>=3:continue
            _,*r=src[i]
            r[primes.index(q)]=x
            r.append(origins[i]%409)
            b=start(r)
            if any(distance(b,z,A)<=10**6 for z in seen):continue
            if any(distance(b,z,m)<=10**6 for _,m,old in prior for z in old):continue
            seen.append(b)
            use[i,q]+=1
            print(n,*r,file=f)
            write([len(seen),i+1,origins[i],q,x,n,f'{score:.12g}',*limits(n)])
            if len(seen)>=ROWS:break
    assert len(seen)==ROWS

def audit(root,out,prior):
    from review import cutoff
    rows=table(out/'rows.tsv')
    src=cover(root/'covers8/cover/custom.15200.401')
    minima=[A]*(len(prior)+1)
    seen=[]
    for i,(row,(n,*r)) in enumerate(zip(rows,cover(out/'cover/custom.15200.409'),strict=True),1):
        b=start(r)
        assert int(row['row'])==i and n==int(row['count'])
        assert all((b+x)%q==0 and 0<=x<q for q,x in zip(primes,r,strict=True))
        assert sum(gcd(b+x,A)==1 for x in range(WIDTH))==n
        assert (b+(N+1)*A+WIDTH).bit_length()<=569
        assert (b+(N+1+BATCH)*A+WIDTH).bit_length()>569
        assert r[-1]==int(row['origin'])%409
        _,*old=src[int(row['source'])-1]
        assert [(q,t) for q,t,u in zip(primes,r,old) if t!=u]==[(int(row['change']),int(row['residue']))]
        assert limits(n)==[int(row[k]) for k in ['cut16','cut32','cut65','cut196']]
        d=[min(distance(b,z,m) for z in pool) for _,m,pool in prior]+[min((distance(b,z,A) for z in seen),default=A)]
        minima=list(map(min,minima,d))
        seen.append(b)
    assert min(minima)>10**6 and len(seen)==ROWS
    print('Wheel bits rows windows blocks',A.bit_length(),len(seen),len(seen)*N,BLOCKS)
    print('Strict targets at extreme windows',cutoff(A+min(seen))[0],cutoff(N*A+max(seen)+WIDTH-1)[0])
    for (q,m,pool),v in zip(prior,minima):print(q,len(pool),v)
    print('Smallest within-set distance',minima[-1])
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--root',type=Path,default=here.parent)
    p.add_argument('--output',type=Path,default=here)
    p.add_argument('--rank',type=Path)
    a=p.parse_args()
    prior=previous(a.root)
    if a.rank:choose(a.root,a.output,a.rank,prior)
    audit(a.root,a.output,prior)
