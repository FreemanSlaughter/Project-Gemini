"""Choose unused 367# rows after the width and 409# trials."""
import sys
from pathlib import Path
from math import gcd

root=Path(sys.argv[1]).resolve()
pool=Path(sys.argv[2])
sys.path.insert(0,str(root/'larger7'))
from rows import start,ps,A,distance,cat,old,width,blocks

prior=set()
smaller=set(old)
for name in ['expansion','next8','divisors8','beyond8','covers8','cascade','staged9','higher397','lift9','width9','sprint9']:
    for f in (root/name/'cover').glob('custom.*'):
        p=int(f.suffix[1:])
        if p<359:continue
        dest,primes=(smaller,ps[:-1]) if p==359 else (prior,ps)
        dest.update(start(map(int,line.split()[1:1+len(primes)]),primes) for line in f.read_text().splitlines())
scores=(pool/'scores.txt').read_text().splitlines()[1:]
raw=(pool/'raw.txt').read_text().splitlines()
assert len(scores)==len(raw)==768
ordered=sorted(zip(scores,raw,strict=True),key=lambda t:-float(t[0].split()[-1]))
Path('cover').mkdir(exist_ok=True)
i=0
with Path('cover/custom.13800.367').open('w') as file:
    print('row','pool_row','origin','offsets','cutoff','old_rate',sep='\t')
    for score,src in ordered:
        j,n,c,mean,sd,rawp,cut,frac,keep,sel,rate=score.split()
        origin,_,_,_,count,*values=src.split()
        assert count==c and int(n)==width
        vals=list(map(int,values))
        b=start(vals,ps)
        if any(distance(b,z,A)<=10**6 for z in prior):continue
        if any(distance(b,z,A)<=10**6 for z in cat):continue
        if any(distance(b,z,A//367)<=10**6 for z in smaller):continue
        assert (b+blocks*16384*A+width).bit_length()<=517
        assert sum(gcd(b+j,A)==1 for j in range(width))==int(count)
        i+=1
        prior.add(b)
        print(count,*vals,file=file)
        print(i,j,origin,count,cut,rate,sep='\t')
        if i==48:break
assert i==48
