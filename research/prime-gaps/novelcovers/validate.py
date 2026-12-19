"""Audit disjointness of the new classes modulo 97#."""
import csv
import math
import re
from pathlib import Path

def primorial(n):
    return math.prod(p for p in range(2,n+1) if all(p%d for d in range(2, math.isqrt(p)+1)))
ps=[i for i in range(2,138) if all(i%d for d in range(2,math.isqrt(i)+1))]
A=primorial(97)
def project(r):
    y=0
    for p,a in zip(ps,r):
        if p>97:break
        q=A//p
        y-=a*q*pow(q,-1,p)
    return y%A

def sep(a,b):
    return min((a+b)%A,(-a-b)%A,(a-b)%A,(b-a)%A)

def start(t):
    t=t.replace(' ','')
    if t.isdecimal():return int(t)
    m=re.fullmatch(r'(\d+)\*(\d+)#(?:/(\d+))?([+-]\d+)',t)
    assert m, t
    x=int(m[1])*primorial(int(m[2]))
    d=int(m[3] or '1')
    assert x%d==0
    return x//d+int(m[4])

def catalogue():
    sql=Path('../records/allgaps.sql')
    with sql.open() as f:
        rows=csv.reader((s[24:].strip()[:-2] for s in f if s.startswith('INSERT INTO gaps VALUES(')),quotechar="'")
        for row in rows:
            if 53<=int(row[8])<=62:
                yield start(row[9])%A

def read(path):
    for line in Path(path).read_text().splitlines():
        c,*r=map(int,line.split())
        assert len(r)==33 and 320<c<384
        assert all(0<=a<q for q,a in zip(ps,r))
        assert c==sum(all(i%p!=a for p,a in zip(ps,r)) for i in range(3950))
        yield project(r)

def main():
    old=[project(map(int,line.split()[1:])) for line in Path('prior.txt').read_text().splitlines()]
    cat=list(catalogue())
    gen=[]
    for name in ('double','single','other','triple'):
        if Path(name+'.3950.137').exists():gen+=list(read(name+'.3950.137'))
    print('Rows in exclusion file',len(old),'catalogue entries with 53 to 62 digits',len(cat),'new classes',len(gen))
    for label,orig in [('prior',old),('catalogue',cat),('new classes',gen)]:
        if orig is gen:
            dist=min(sep(a,b) for k,a in enumerate(gen) for b in gen[:k])
        else:
            dist=min(sep(a,b) for a in gen for b in orig)
        print('minimum modular separation from',label,dist)
        assert dist>1_000_000
if __name__=='__main__':main()
