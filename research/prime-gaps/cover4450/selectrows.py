"""Distinct even when both old and new starts are projected to 97#."""
from math import prod,isqrt,sqrt
from pathlib import Path
from collections import Counter
ps=[q for q in range(2,138) if all(q%d for d in range(2,isqrt(q)+1))]
A=prod(q for q in ps if q<=97)
basis=[A//q*pow(A//q,-1,q) for q in ps if q<=97]
def project(r):
    return -sum(x*y for x,y in zip(basis,r))%A
def dist(b,v):
    return min((b-v)%A,(v-b)%A,(b+v)%A,(-b-v)%A)
def priors():
    return [project(map(int,line.split()[1:])) for line in Path('prior.txt').read_text().splitlines()]
def main():
    events=[]
    for row in Path('aligned.txt').read_text().splitlines():
        x,rate,p,sel,low,c,*r=row.split()
        x,c=int(x),int(c)
        r=list(map(int,r))
        b=project(r)
        delta=tuple(q for q,v in zip(ps,r) if (x-v)%q)
        if sum(11<=q<=97 for q in delta)<1:continue
        if not 2<=sum(q>7 for q in delta)<=3:continue
        if any(min(b%(A//d),-b%(A//d))<10**6 for d in [2,6,30,42,210,2310,30030,46410]):continue
        events.append((-float(rate),p,sel,low,c,r,b,x,delta))
    taken=priors()
    sig=Counter()
    with Path('cover/custom.4450.137').open('w') as f:
        j=0
        for error,p,sel,low,c,r,b,x,delta in sorted(events):
            if j>=8 and sum(q>7 for q in delta)<3:continue
            if sig[delta]>=1 or min(dist(b,v) for v in taken)<=10**6:continue
            assert c==sum(all(i%q!=z for q,z in zip(ps,r)) for i in range(4450))
            taken.append(b)
            sig[delta]+=1
            print(c,*r,file=f)
            j+=1
            print(j,c,round(.564391*c-2.1*sqrt(.199*c)-.5),p,sel,low,x,delta)
            if j>=12:break
if __name__=='__main__':main()
