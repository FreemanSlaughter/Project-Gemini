"""Reconstruct and prove the best gap per wheel and method with PARI."""
from decimal import Decimal
import sys
from cypari2 import Pari
from replay import parse,groups,here
from summary import load
from validate import direct
from math import log

args=parse()
sys.path.insert(0,str(args.root/'pursuit'))
from review import cover

pari=Pari()
pari.allocatemem(64*1048576,512*1048576,silent=True)
records={int(k):v for k,v,*_ in map(str.split,(args.root/'records/merits.txt').read_text().splitlines())}
data=load(here/'paired.txt')
verified={}
print('wheel policy row m left right gap merit listed c16 c32 c65 c196 c262 base edge lower_prime')
for wheel in (379,401):
    for method in ('base','edge'):
        rows=[r for (p,i,name,rep),r in data.items() if (p,name,rep)==(wheel,method,1)]
        assert len(rows)==8
        best=max(rows,key=lambda r:Decimal(r['best']))
        i,m,g=map(int,(best['row'],best['m'],best['gap']))
        _,n,_,first,limits=next(group for group in groups() if (group[0],group[2])==(wheel,i))
        assert first==int(best['first']) and first<=m<first+16*16384
        A,B=cover(wheel,n,i,args.campaign)
        x=A*m+B
        mid=x+n//2
        if mid not in verified:
            lo,hi=int(pari.precprime(mid-1)),int(pari.nextprime(mid))
            assert lo<mid<=hi
            assert all(pari.primecertisvalid(pari.primecert(p)) for p in (lo,hi))
            assert all(not pari.isprime(a) for a in range(lo+1,hi))
            verified[mid]=(lo,hi)
        lo,hi=verified[mid]
        assert hi-lo==g
        merit=Decimal(g)/Decimal(lo).ln()
        assert abs(merit-Decimal(best['best']))<Decimal('1.e-9')
        counts,_=direct(wheel,n,x,log((first+8*16384)*A+B))
        assert all(r<=t for r,t in zip(counts[:3],limits[:3],strict=True))
        r,q=counts[-2:]
        d=limits[-1]
        base=int(r<=d)
        edge=int(r<=d-2 or (r<=d+1 and q<=(440*d+225)//450))
        assert {'base':base,'edge':edge}[method]
        print(wheel,method,i,m,lo-x,hi-x,g,f'{merit:.12f}',records[g],*counts,base,edge,lo,flush=True)
