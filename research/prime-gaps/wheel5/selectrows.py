"""Filter prior catalogue starts and choose distinct /210 modifications."""
from math import prod,isqrt,gcd
from pathlib import Path
import csv,re
ps=[i for i in range(2,332) if all(i%d for d in range(2,isqrt(i)+1))]
P=prod(ps)
basis=[P//q*pow(P//q,-1,q) for q in ps]
def primorial(t):
    return prod(i for i in range(2,t+1) if all(i%d for d in range(2,isqrt(i)+1)))
def start(r):
    return -sum(x*y for x,y in zip(r,basis))%P
def distance(b,v):
    return min((b-v)%P,(v-b)%P,(v+b)%P,(-v-b)%P)
def excluded(path):
    prev=[]
    with Path(path).open() as f:
        for row in csv.reader((l[24:].strip()[:-2] for l in f if l.startswith("INSERT INTO gaps VALUES(")),quotechar="'"):
            if not 141<=int(row[8])<=144:continue
            m=re.fullmatch(r'(\d+)\*(\d+)#/(\d+)-(\d+)',row[9].replace(' ',''))
            assert m,row
            X=int(m[1])*primorial(int(m[2]))
            assert X%int(m[3])==0
            prev.append((X//int(m[3])-int(m[4]))%P)
    return prev
def priorclasses():
    rows=[17*(P//210),149*(P//210)]
    for line in Path('previous.txt').read_text().splitlines():
        c,*r=map(int,line.split())
        rows.append(start(r))
    return rows

def choose():
    prev=list(map(int,Path('excluded.txt').read_text().split()))+priorclasses()
    candidates=Path('candidates.txt').read_text().splitlines()
    estimates=Path('estimates.txt').read_text().splitlines()[1:]
    assert len(candidates)==len(estimates)==1000
    scores=[]
    for candidate,estimate in zip(candidates,estimates):
        origin,_,_,_,c,*r=candidate.split()
        origin=int(origin);c=int(c);r=list(map(int,r))
        n,count,_,_,_,raw,*_,cut,f,keep,h=estimate.split()
        assert c==int(count)
        rate=float(h)/(.58*c/1030+313*float(f))
        q=tuple(p for p,x in zip(ps,r) if p>7 and origin%p!=x)
        scores.append((rate,c,r,q,origin,cut,f,keep,h,raw))
    seen=set()
    with Path('cover/custom.12000.331').open('w') as f:
        for rate,c,r,q,origin,cut,frac,keep,h,raw in sorted(scores,reverse=True):
            if q in seen:continue
            B=start(r)
            sep=min(distance(B,z) for z in prev)
            if sep<=10**6:continue
            assert len(r)==len(ps) and c<=1200
            assert all((B+x)%p==0 for p,x in zip(ps,r))
            assert c==sum(gcd(B+i,P)==1 for i in range(12000))
            prev.append(B);seen.add(q)
            print(c,*r,file=f)
            print(len(seen),c,'+'.join(map(str,q)),origin,cut,frac,keep,raw,h,'%.7g'%(rate*1e6))
            if len(seen)==8:break
    assert len(seen)==8
if __name__=='__main__':choose()
