"""Reuse the 367# design pool after excluding all previous production classes."""
from pathlib import Path
import sys
from math import gcd

root = Path(sys.argv[1]).resolve()
pool = Path(sys.argv[2])
sys.path.insert(0,str(root/'larger7'))
from rows import start,ps,A,distance,cat,old,width,blocks

def starts(path,primes):
    return [start(map(int,line.split()[1:]),primes) for line in path.read_text().splitlines()]

prior = []
for name in ['expansion','next8','divisors8','beyond8','covers8','cascade']:
    for f in (root/name/'cover').glob('custom.*'):
        if int(f.suffix[1:])>=367:
            prior.extend(start(map(int,s.split()[1:1+len(ps)]),ps) for s in f.read_text().splitlines())
assert len(prior)==114
small = set(old)
for path in (root/'expansion/cover').glob('custom.*.359'):
    small.update(starts(path,ps[:-1]))
scores = (pool/'scores.txt').read_text().splitlines()[1:]
raw = (pool/'raw.txt').read_text().splitlines()
assert len(scores)==len(raw)==768
ordered = sorted(zip(scores,raw),key=lambda t:-float(t[0].split()[-1]))
seen = []
print('row','pool_row','origin','changes','offsets','cutoff','fraction','predicted','rate',sep='\t')
with Path('cover/custom.13800.367').open('w') as out:
    for score,src in ordered:
        i,n,c,mean,sd,rawp,cut,frac,keep,sel,rate = score.split()
        origin,_,_,_,count,*values = src.split()
        assert count==c and int(n)==width
        vals=list(map(int,values))
        b=start(vals,ps)
        if any(distance(b,z,A)<=10**6 for z in prior+seen+cat):continue
        if any(distance(b,z,A//367)<=10**6 for z in small):continue
        assert all(0<=r<p and (b+r)%p==0 for p,r in zip(ps,vals,strict=True))
        assert int(c)==sum(gcd(b+j,A)==1 for j in range(width))
        assert (b+blocks*16384*A+width).bit_length()<=517
        changes=[str(p) for p,r in zip(ps,vals) if p>7 and int(origin)%p!=r]
        seen.append(b)
        print(count,*vals,file=out)
        print(len(seen),i,origin,'+'.join(changes),count,cut,frac,sel,rate,sep='\t')
        if len(seen)==56:break
assert len(seen)==56
