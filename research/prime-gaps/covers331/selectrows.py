"""Filter prior catalogue starts and choose distinct /210 modifications."""
from math import prod,isqrt,gcd
from pathlib import Path
from collections import Counter
import csv,re,sys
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
def choose():
    prev=list(map(int,Path('excluded.txt').read_text().split()))
    seen=set()
    with Path('cover/custom.13900.331').open('w') as f:
        for row in sorted(Path('aligned.txt').read_text().splitlines(),key=lambda row:-float(row.split()[1])):
            origin,rate,p30,s30,score,p42,s42,c,*r=row.split()
            c=int(c);r=list(map(int,r));origin=int(origin)
            unique=[q for q,x in zip(ps,r) if q>7 and origin%q!=x]
            if len(unique)!=1 or unique[0] in seen:continue
            B=start(r)
            sep=min(distance(B,z) for z in prev)
            if sep<=10**6:continue
            assert len(r)==len(ps) and c<=1200
            assert all((B+x)%q==0 for q,x in zip(ps,r))
            assert c==sum(gcd(B+i,P)==1 for i in range(13900))
            mid=sum(gcd(B+i,P)==1 for i in range(2000,11900))
            prev.append(B);seen.add(unique[0])
            print(c,*r,file=f)
            print(len(seen),c,mid,unique[0],origin,p42,p30,sep)
            if len(seen)==8:break
    assert len(seen)==8
if __name__=='__main__':
    if len(sys.argv)>1:
        with open('excluded.txt','w') as f:
            for x in excluded(sys.argv[1]):print(x,file=f)
    choose()
