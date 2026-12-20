"""Create and independently audit disjoint 401# covers from earlier patterns."""
from pathlib import Path
from collections import defaultdict
from math import gcd,prod
import argparse,csv,sys,subprocess

here=Path(__file__).resolve().parent
p=argparse.ArgumentParser()
p.add_argument('--root',type=Path,default=here.parent)
p.add_argument('--rank',type=Path)
p.add_argument('--eval',type=Path)
p.add_argument('--out',type=Path,default=here)
a=p.parse_args()
root=a.root.resolve()
sys.path.insert(0,str(root/'pursuit'))
from review import PRIMES,expand,cutoff
primes=[q for q in PRIMES if q<=401]
A=prod(primes)
terms=[(A//q)*pow(A//q,-1,q) for q in primes]
def start(r):
    return -sum(x*t for x,t in zip(r,terms))%A
def distance(a,b,m):
    return min((a-b)%m,(b-a)%m,(a+b)%m,(-a-b)%m)

def previous():
    pools=defaultdict(set)
    for name in ('aim','early359','expansion','frontier','cascade','staged9','sprint9','lift9'):
        for path in (root/name/'cover').glob('custom.*'):
            bound=int(path.suffix[1:])
            if bound<359:continue
            m=prod(q for q in primes if q<=bound)
            for line in path.read_text().splitlines():
                b=start(map(int,line.split()[1:]))%m
                pools[bound].add(b)
    assert set(pools)=={359,367,379,397,401,409}
    assert len(pools[409])==56 and len(pools[401])==20
    cat=set()
    for line in (root/'records/allgaps.sql').open():
        if not line.startswith('INSERT INTO gaps VALUES('):continue
        row=next(csv.reader([line.partition('(')[2].strip()[:-2]],quotechar="'"))
        if 164<=int(row[8])<=172:cat.add(expand(row[9]))
    yield ('catalogue',A,cat)
    for bound in sorted(pools):
        yield (str(bound)+'#',prod(q for q in primes if q<=bound),pools[bound])

prior=list(previous())
size=33
cover=a.out/'cover/custom.15200.401'
table=a.out/'rows.tsv'
src=[list(map(int,l.split()[1:])) for l in (root/'covers8/cover/custom.15200.401').read_text().splitlines()]
with (root/'covers8/rows.tsv').open() as f:
    anchors=[int(r['origin']) for r in csv.DictReader(f,delimiter='\t')]
def gaps(b,seen):
    return [min((distance(b,z,m) for z in pool),default=m) for _,m,pool in prior+[('new',A,seen)]]

def choose():
    requests=[]
    for i,row in enumerate(src):
        for q,t in zip(primes,row,strict=True):
            if 307<=q<=367 and anchors[i]%q==t:
                requests.append(' '.join(map(str,[i,q,*row])))
    data=subprocess.check_output([a.rank,'401'],input='\n'.join(requests)+'\n',text=True)
    bins=defaultdict(list)
    for line in data.splitlines():
        i,q,t,c,v=line.split()
        i,q,t,c=map(int,(i,q,t,c))
        if t==anchors[i]%q:continue
        bins[i,q].append((float(v),c,t))
    candidates={}
    for (i,q),vs in bins.items():
        assert len(vs)==q-1
        for score,c,t in sorted(vs,reverse=True)[:4]:
            row=src[i].copy()
            row[primes.index(q)]=t
            b=start(row)
            if min(gaps(b,[]))<=10**6:continue
            candidates.setdefault(b,(i,q,t,c,row))
    cover.parent.mkdir(parents=True,exist_ok=True)
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        path=Path(tmp)/'batch'
        with path.open('w') as f:
            for _,_,_,c,row in candidates.values():print(c,*row,file=f)
        data=subprocess.check_output([a.eval,'15200','15200','56','42.540184521013998',path],text=True)
    entries=list(zip(candidates.items(),data.splitlines()[1:],strict=True))
    entries.sort(key=lambda pair:-float(pair[1].split()[-1]))
    seen=[]
    changes=set()
    with cover.open('w') as f,table.open('w') as tsv:
        w=csv.writer(tsv,delimiter='\t',lineterminator='\n').writerow
        w('row source change residue count cutoff limit16 limit32 limit65 limit196 rate'.split())
        for (b,(i,q,t,c,row)),score in entries:
            if (i,q) in changes or min(gaps(b,seen))<=10**6:continue
            _,n,count,mean,sd,raw,cut,frac,keep,sel,rate=score.split()
            assert c==int(count) and int(n)==15200
            cut=int(cut)
            seen.append(b)
            changes.add((i,q))
            print(c,*row,file=f)
            w([len(seen),i+1,q,t,c,cut,cut+12,cut-34,cut-74,cut-133,rate])
            if len(seen)==size:break
    assert len(seen)==size
    print('Models',len(requests),'candidate residues',sum(map(len,bins.values())),'reevaluated',len(entries),file=sys.stderr)

def audit():
    with (root/'boost9/limits.tsv').open() as f:
        old=list(csv.DictReader(f,delimiter='\t'))
    assert len(old)==20
    for row in old:
        assert [int(row[k])-int(row['base']) for k in ('coarse','c32','c65','c196')]==[12,-34,-74,-133]
    seen=[]
    mins=[A]*(len(prior)+1)
    with table.open() as f:
        rows=list(csv.DictReader(f,delimiter='\t'))
    for r,line in zip(rows,cover.read_text().splitlines(),strict=True):
        c,*vals=map(int,line.split())
        b=start(vals)
        i,q,t=int(r['source'])-1,int(r['change']),int(r['residue'])
        orig=src[i].copy()
        assert 307<=q<=367 and orig[primes.index(q)]==anchors[i]%q!=t
        orig[primes.index(q)]=t
        assert vals==orig and len(seen)+1==int(r['row'])
        assert all(0<=u<p and (b+u)%p==0 for p,u in zip(primes,vals,strict=True))
        assert c==int(r['count'])==sum(gcd(b+j,A)==1 for j in range(15200))
        cut=int(r['cutoff'])
        assert [int(r['limit'+s]) for s in ('16','32','65','196')]==[cut+12,cut-34,cut-74,cut-133]
        assert (b+(1+2891*16384)*A+15200).bit_length()<=569
        assert (b+(1+2892*16384)*A+15200).bit_length()>569
        mins=list(map(min,mins,gaps(b,seen)))
        seen.append(b)
    assert len(seen)==size and min(mins)>10**6
    print('401# bits, floor((2^569-1)/401#), complete blocks',A.bit_length(),(2**569-1)//A,2891)
    production=[b for i,b in enumerate(seen,1) if i!=2]
    print('Designed rows',size,'excluded row',2)
    print('Production rows, first and last m, distinct windows',len(production),1,2891*16384,len(production)*2891*16384)
    print('Winning gaps at outer window edges',cutoff(min(production)+A)[0],cutoff(max(production)+2891*16384*A+15199)[0])
    for (name,m,pool),v in zip(prior+[('new',A,seen)],mins,strict=True):
        print('Minimum distance vs',name,len(pool),'starts modulo gcd',v)
if a.rank:
    assert a.eval
    choose()
audit()
