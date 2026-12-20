"""Rotate six non-anchor changes among six wider wheels, with balanced parents."""
from pathlib import Path
# Freeman Slaughter, University of South Florida, fslaughter@usf.edu
import argparse
import csv
import math
import subprocess
import sys
here=Path(__file__).resolve().parent
bounds=(419,421,431,433,439,443)
mutations=(227,229,233,239,241,251)
N=15200
sieve=bytearray([1])*196608
for i in range(2,444):
    if sieve[i]:sieve[i*i::i]=bytes(len(range(i*i,len(sieve),i)))
primes=[p for p in range(2,len(sieve)) if sieve[p]]
def wheel(q):return [p for p in primes if p<=q]
def start(r):
    a=math.prod(primes[:len(r)])
    return -sum(t*(a//p)*pow(a//p,-1,p) for t,p in zip(r,primes))%a

def blocks(q):return 4 if q==443 else 16

def rank_source(root):
    # Generalize the historical last-residue scorer to each larger wheel.
    s=(root/'lift9/rank.cpp').read_text()
    for a,b in [('wheel!=401 && wheel!=409','wheel<419 || wheel>443'),('log(7.*8192.+1)','log((wheel==443?4.:16.)*8192.+1)'),('q<=409','q<=wheel')]:
        assert s.count(a)==1
        s=s.replace(a,b)
    return s

def design(root,output,exe):
    with (root/'covers8/rows.tsv').open() as f:
        rows=list(csv.DictReader(f,delimiter='\t'))[:12]
    base=(root/'covers8/cover/custom.15200.401').read_text().splitlines()[:12]
    (output/'cover').mkdir(exist_ok=True,parents=True)
    with (output/'rows.tsv').open('w') as table:
        w=csv.writer(table,delimiter='\t',lineterminator='\n').writerow
        w('wheel row parent origin change residue offsets score cut16 cut32 cut65 cut196 blocks next_m'.split())
        for j,q in enumerate(bounds):
            mod=wheel(q)
            inputs=[]
            parents=[]
            for i,(line,row) in enumerate(zip(base,rows,strict=True)):
                pattern=list(map(int,line.split()[1:]))
                origin=int(row['origin'])
                pattern.extend(origin%p for p in mod if p>401)
                change=mutations[(i+j)%6]
                assert pattern[mod.index(change)]==origin%change
                parents.append((pattern,origin,change))
                inputs.append(' '.join(map(str,[i,change,*pattern])))
            data=subprocess.check_output([exe,str(q)],text=True,input='\n'.join(inputs)+'\n')
            ranked=[[] for _ in rows]
            for line in data.splitlines():
                i,c,r,n,mass=line.split()
                ranked[int(i)].append((float(mass),-int(r),int(n)))
            v=math.prod(1-1/p for p in mod if p>401)
            survival=[math.prod(1-1/p for p in primes if q<p<=level) for level in (16384,32768,65536,196607)]
            with (output/'cover'/f'custom.{N}.{q}').open('w') as f:
                for i,(pattern,origin,change) in enumerate(parents):
                    assert len(ranked[i])==change
                    mass,neg,n=max(x for x in ranked[i] if -x[1]!=origin%change)
                    pattern[mod.index(change)]=-neg
                    cuts=[round(t+(n-1050*v)*s) for t,s in zip((633,587,547,488),survival,strict=True)]
                    print(n,*pattern,file=f)
                    w([q,i+1,i+1,origin,change,-neg,n,f'{mass:.12g}',*cuts,blocks(q),1+16384*blocks(q)])

def audit(root,output,extra):
    old={}
    for d in [root/n for n in ('aim','early359','expansion','frontier','cascade','staged9','sprint9','lift9')]+extra:
        for path in (d/'cover').glob('custom.*'):
            p=int(path.suffix[1:])
            if p<359 or p>409:continue
            for row in path.read_text().splitlines():
                vals=list(map(int,row.split()[1:]))
                assert len(vals)==len(wheel(p))
                old.setdefault(p,set()).add(start(vals))
    assert sorted(old)==[359,367,379,397,401,409]
    mods={p:math.prod(wheel(p)) for p in old}
    minima={p:a for p,a in mods.items()}
    seen=[]
    def distance(a,b,m):return min((a-b)%m,(b-a)%m,(a+b)%m,(-a-b)%m)
    with (output/'rows.tsv').open() as f:rows=list(csv.DictReader(f,delimiter='\t'))
    print('wheel bits blocks windows first_target last_target next_m')
    sys.path.insert(0,str(root/'pursuit'))
    from review import cutoff
    for q in bounds:
        mod=wheel(q)
        A=math.prod(mod)
        starts=[]
        source=(output/'cover'/f'custom.{N}.{q}').read_text().splitlines()
        assert len(source)==12
        for i,line in enumerate(source,1):
            n,*r=map(int,line.split())
            t=next(v for v in rows if int(v['wheel'])==q and int(v['row'])==i)
            b=start(r)
            assert len(r)==len(mod)
            assert all(0<=u<p and (b+u)%p==0 for u,p in zip(r,mod,strict=True))
            assert n==int(t['offsets'])==sum(math.gcd(A,b+x)==1 for x in range(N))
            assert int(t['next_m'])==blocks(q)*16384+1
            assert (A*int(t['next_m'])+b+N).bit_length()<=621
            if q==443:assert (A*(5*16384+1)+b+N).bit_length()>621
            for p,pool in old.items():
                minima[p]=min(minima[p],*(distance(b,c,mods[p]) for c in pool))
            assert all(distance(b,c,mods[409])>10**6 for c in seen)
            starts.append(b);seen.append(b)
        print(q,A.bit_length(),blocks(q),12*blocks(q)*16384,cutoff(A+min(starts))[0],
              cutoff(A*blocks(q)*16384+max(starts)+N-1)[0],1+blocks(q)*16384)
    assert min(minima.values())>10**6
    assert len(rows)==len(seen)==72
    for p,v in sorted(minima.items()):print('Minimum separation from',len(old[p]),'classes at',p,v)
    print('Minimum pair distance modulo 409#',min(distance(b,c,mods[409]) for i,b in enumerate(seen) for c in seen[:i]))

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--root',type=Path,default=here.parent)
    parser.add_argument('--output',type=Path,default=here)
    parser.add_argument('--extra',nargs='*',type=Path,default=[])
    parser.add_argument('--generate',action='store_true')
    args=parser.parse_args()
    if args.generate:
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as tmp:
            exe=Path(tmp)/'rank'
            subprocess.run(['g++','-O3','-std=c++17','-x','c++','-','-o',exe],input=rank_source(args.root),text=True,check=True)
            design(args.root,args.output,exe)
    audit(args.root,args.output,args.extra)
