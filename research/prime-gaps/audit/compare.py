"""Recompute the merits of the old and proposed pairs from their formulas."""
from decimal import Decimal as D, localcontext
import math
from pathlib import Path
from csv import DictReader,writer
import re,sys
here=Path(__file__).resolve().parent
merits={int(row[0]):row[1] for row in map(str.split,(here.parent/'records/merits.txt').read_text().splitlines())}
prime=bytearray([1])*40484
prime[0:2]=bytes(2)
for i in range(2,202):
    if prime[i]:
        prime[i*i::i]=bytes(len(prime[i*i::i]))
rows=DictReader((here.parent/'records/border_candidates.csv').open())
out=writer(sys.stdout,lineterminator='\n')
out.writerow('gap old_digits new_digits old_merit new_merit increase_percent'.split())
with localcontext() as ctx:
    ctx.prec=48
    for row in rows:
        if row['comparison']!='higher merit':
            continue
        k,p,d,x=map(int,re.fullmatch(r'(\d+) \* (\d+)# / (\d+) - *(\d+)',row['listed_lower']).groups())
        old=k*math.prod(i for i in range(p+1) if prime[i])//d-x
        n=int(row['n'])
        new=10**n-int(row['lower'].split()[-1])
        gap=int(row['gap'])
        assert new+gap==10**n+int(row['upper'].split()[-1])
        m1=D(gap)/D(old).ln()
        m2=D(gap)/D(new).ln()
        assert round(m1,4)==D(merits[gap]) and old>new and m2>m1
        out.writerow([gap,D(old).adjusted()+1,n,round(m1,15),round(m2,15),round((m2/m1-1)*100,7)])
