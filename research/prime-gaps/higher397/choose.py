"""Rank the 397# pool and verify separation from previous rows and listed starts."""
from pathlib import Path
from math import gcd,prod
import csv
import sys

root=Path(sys.argv[1]).resolve()
sys.path.insert(0,str(root/'pursuit'))
from review import PRIMES,cutoff,expand
width=15000
last=4096*16384
ps=[p for p in PRIMES if p<=397]
A=prod(ps)
def start(r,qs=ps):
    m=prod(qs)
    return -sum(x*(m//q)*pow(m//q,-1,q) for x,q in zip(r,qs,strict=True))%m
def near(x,y,m):
    return min((x-y)%m,(y-x)%m,(x+y)%m,(-x-y)%m)
def previous(wheel):
    qs=[p for p in ps if p<=wheel]
    paths=[path for folder in ('aim','early359','expansion','frontier','cascade')
           for path in (root/folder/'cover').glob('custom.*.'+str(wheel))]
    if wheel==367:
        paths.append(root/'staged9/cover/custom.13800.367')
    # A previously searched 401# row can also be projected down to 397#.
    return prod(qs),{start(map(int,l.split()[1:len(qs)+1]),qs) for f in paths for l in f.read_text().splitlines()}

cat=[]
for line in (root/'records/allgaps.sql').open():
    if line.startswith('INSERT INTO gaps VALUES('):
        r=next(csv.reader([line.partition('(')[2].strip()[:-2]],quotechar="'"))
        if 161<=int(r[8])<=170:cat.append(expand(r[9]))
prior=[(A,cat)]+[previous(p) for p in [359,367,379,401]]
scores=Path('build/scores.txt').read_text().splitlines()[1:]
pool=Path('build/raw.txt').read_text().splitlines()
assert len(pool)==len(scores)==640
ordered=sorted(zip(pool,scores),key=lambda t:-float(t[1].split()[-1]))
seen=[]
minimum=[A]*6
used=set()
with Path('cover/custom.15000.397').open('w') as out,Path('rows.tsv').open('w') as rows:
    print('row','source','anchor','changed','count','mean','sd','baseline','fraction','predicted','rate',sep='\t',file=rows)
    for line,score in ordered:
        i,n,c,mean,sd,_,base,frac,_,mass,rate=score.split()
        a,_,_,_,count,*r=line.split()
        assert int(n)==width and c==count
        vals=list(map(int,r))
        b=start(vals)
        changes=tuple(p for p,x in zip(ps,vals) if p>7 and int(a)%p!=x)
        if changes in used:continue
        d=[min((near(b,t,m) for t in prev),default=m) for m,prev in prior+[(A,seen)]]
        if min(d)<=10**6:continue
        assert all(0<=x<p and (b+x)%p==0 for p,x in zip(ps,vals))
        assert sum(gcd(b+j,A)==1 for j in range(width))==int(count)
        assert (b+(last+1)*A+width).bit_length()<=569
        minimum=list(map(min,minimum,d))
        seen.append(b)
        used.add(changes)
        print(count,*vals,file=out)
        print(len(seen),i,a,'+'.join(map(str,changes)),c,mean,sd,base,frac,mass,rate,sep='\t',file=rows)
        if len(seen)==8:break
assert len(seen)==8
print('Wheel bits, maximum checked bits',A.bit_length(),(A*(last+1)+max(seen)+width).bit_length())
print('Rows, width, first m, last m',len(seen),width,1,last)
print('Winning gaps at outer edges',cutoff(A+min(seen))[0],cutoff(A*last+max(seen)+width-1)[0])
for k,(_,q),m in zip(('catalogue','359#','367#','379#','401#','397#'),prior+[(A,seen)],minimum):
    print('Minimum separation from',len(q),k,'starts',m)
