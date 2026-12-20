"""Check disjointness from the same campaign's larger pilots and production searches."""
import argparse
from pathlib import Path
from math import prod,gcd
from design import A,here,cover,start,sieve,WIDTH,N,BATCH,table,distance

p=argparse.ArgumentParser()
p.add_argument('--production',type=Path,default=here.parent/'accelerated10')
p.add_argument('--larger',type=Path,default=here.parent/'beyond10')
a=p.parse_args()
starts=[start(r) for c,*r in cover(here/'cover/custom.15200.409')]

def coordinates(file):
    n,p=map(int,file.name.split('.')[1:])
    ps=[q for q in sieve if q<=p]
    return n,prod(ps),[start(r,ps) for _,*r in cover(file)]

def verify():
    plan=table(a.production/'plan.tsv')
    sources={file.name:coordinates(file) for file in (a.production/'cover').glob('custom.*')}
    shared=0
    for r in plan:
        n,c,data=sources['custom.'+r['width']+'.'+r['wheel']]
        d=data[int(r['row'])-1]
        first=int(r['first'])
        last=first+BATCH*int(r['blocks'])-1
        m=gcd(A,c)
        for b in starts:
            if distance(b,d,m)>10**6:continue
            if N*A+b+WIDTH<=c*first+d or A+b>=c*last+d+n:
                shared+=1
                continue
            raise ValueError(f'Possible overlap on {r["group"]}{r["row"]}')
    n,c,data=sources['custom.15200.401']
    assert all(int(r['row'])!=2 for r in plan if r['wheel']=='401')
    assert starts[0]==data[1]+105*c
    print('Production rows checked',len(plan))
    print('Shared classes with disjoint ranges',shared)
    print('The sole overlapping 401# design b2 was excluded from production')
    other=0
    for file in sorted((a.larger/'cover').glob('custom.*')):
        n,c,data=coordinates(file)
        assert c%A==0
        for d in data:
            assert min(distance(b,d,A) for b in starts)>10**6
            other+=1
    assert other
    print('Larger pilot rows checked',other)
if __name__=='__main__':verify()
