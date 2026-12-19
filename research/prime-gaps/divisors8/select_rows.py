"""Choose the strongest distinct small-denominator patterns and verify each CRT origin."""
from math import gcd
from pathlib import Path
from collections import defaultdict
import sys

root=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(root/'larger7'))
from rows import A,ps,start,distance,cat,old,blocks

def previous(folder,suffix,primes):
    return [start(map(int,line.split()[1:len(primes)+1]),primes)
            for path in (root/folder/'cover').glob('custom.*.'+suffix)
            for line in path.read_text().splitlines()]

small=set(old+previous('expansion','359',ps[:-1]))
prior=previous('expansion','367',ps)+previous('next8','367',ps)
prior+=previous('beyond8','379',ps)+previous('covers8','401',ps)
assert len(prior)==84 and len(small)==32
raw=Path('build/raw.txt').read_text().splitlines()
profiles=[Path('build/'+name+'.txt').read_text().splitlines()[1:] for name in ('scores','long')]
allrows=[s.split() for s in Path('build/all.txt').read_text().splitlines()]
assert len(allrows)==128 and sum(int(r[1]) for r in allrows)==255256
finalists=defaultdict(list)
for i,(source,short,long) in enumerate(zip(raw,*profiles,strict=True),1):
    d,a,h,*_=source.split()
    assert int(short.split()[0])==int(long.split()[0])==i
    finalists[int(d)].append((float(long.split()[-1]),i,short.split(),long.split()))
with Path('denominators.tsv').open('w') as f:
    print('d','origins','best_a_initial','initial_score','initial_count','finalists',
          'best_rate13800','best_rate14000',sep='\t',file=f)
    for row in allrows:
        pool=finalists[int(row[0])]
        rates=[max((r[k][-1] for r in pool),key=float,default='-') for k in (2,3)]
        print(*row,len(pool),*rates,sep='\t',file=f)

ordered=sorted((item for pool in finalists.values() for item in pool),reverse=True)
chosen=[]
denoms=set()
with Path('rows.tsv').open('w') as table,Path('cover/custom.14000.367').open('w') as out:
    print('row','d','a','origin','offsets','cutoff','fraction','predicted','rate13800','rate14000',
          sep='\t',file=table)
    for standard in (True,False):
        for rate,i,short,long in ordered:
            d,a,h,_,_,_,_,*rs=raw[i-1].split()
            d,a,h=int(d),int(a),int(h)+100
            if (d==210)!=standard or (not standard and d in denoms):continue
            vals=[(int(r)+100)%p for p,r in zip(ps,rs,strict=True)]
            b=start(vals,ps)
            if any(distance(b,z,A)<=10**6 for z in cat+prior+chosen):continue
            if any(distance(b,z,A//367)<=10**6 for z in small):continue
            assert d==510510//gcd(a,510510) and (b+h)%510510==a
            assert all((b+h)%p==0 for p in ps if p>17)
            assert gcd(b+h,A)*d==A
            assert sum(gcd(b+x,A)==1 for x in range(14000))==int(long[2])
            assert (b+(blocks*16384+1)*A+14000).bit_length()<=517
            denoms.add(d)
            chosen.append(b)
            print(long[2],*vals,file=out)
            print(len(chosen),d,a,h,long[2],long[6],long[7],long[9],short[-1],long[-1],
                  sep='\t',file=table)
            if len(chosen)==(8 if standard else 12):break
        assert len(chosen)==(8 if standard else 12)
