"""Select twelve new 367# classes and transform them to an alternative width."""
from align import root,here,transform,qs,cover
import csv,sys
from pathlib import Path
from math import gcd,prod
sys.path.insert(0,str(root/'larger7'))
from rows import A,start,ps,distance,cat,old
pool=Path(sys.argv[2])
prior=set()
smaller=set(old)
for name in ['expansion','next8','divisors8','beyond8','covers8','cascade','staged9','higher397','lift9']:
    for f in (root/name/'cover').glob('custom.*'):
        if name=='staged9' and f.name!='custom.13800.367':continue
        p=int(f.suffix[1:])
        if p<359:continue
        dest,primes=(smaller,ps[:-1]) if p==359 else (prior,ps)
        dest.update(start(map(int,line.split()[1:1+len(primes)]),primes) for line in f.read_text().splitlines())
with (here/'summary.tsv').open() as f:
    widths=list(csv.DictReader(f,delimiter='\t'))
n=int(max((r for r in widths if r['width']!='13800'),key=lambda r:float(r['rate']))['width'])
raw=(pool/'raw.txt').read_text().splitlines()
scores=(pool/'scores.txt').read_text().splitlines()[1:]
ordered=sorted(zip(scores,raw,strict=True),key=lambda t:-float(t[0].split()[-1]))
Path('cover').mkdir(exist_ok=True)
i=0
with Path(f'cover/custom.{n}.367').open('w') as file:
    print('row','pool_row','width','baseline','limit16','limit32','limit65','limit196',sep='\t')
    for score,src in ordered:
        k,_,_,_,_,_,cut,*_=score.split()
        text,b0,limits=transform(' '.join(src.split()[4:]),n,int(cut))
        count,*r=map(int,text.split())
        b=start(r,ps)
        if any(distance(b,z,A)<=10**6 for z in prior):continue
        if any(distance(b,z,A)<=10**6 for z in cat):continue
        if any(distance(b,z,A//367)<=10**6 for z in smaller):continue
        assert (b+(2152*16384+1)*A+n).bit_length()<=517
        assert sum(gcd(b+j,A)==1 for j in range(n))==count
        i+=1
        prior.add(b)
        print(text,file=file)
        print(i,k,n,b0,*limits,sep='\t')
        if i==12:break
assert i==12
