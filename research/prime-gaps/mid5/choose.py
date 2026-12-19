import math
from pathlib import Path
from collections import Counter,defaultdict
ps=[p for p in range(2,138) if all(p%d for d in range(2,math.isqrt(p)+1))]
a=math.prod(ps)
def residue(r):
    return sum(-x*(a//p)*pow(a//p,-1,p) for p,x in zip(ps,r))%a
def distance(b,c):
    return min((b-c)%a,(c-b)%a,(b+c)%a,(-b-c)%a)
def earlier():
    old=[]
    for line in Path('prior.txt').read_text().splitlines():
        _,*r=map(int,line.split())
        if len(r)>=len(ps):old.append(residue(r))
    return old
def main():
    v=defaultdict(list)
    for line in Path('aligned.txt').read_text().splitlines():
        n,x,w,hi,sel,lo,c,*r=line.split()
        n,x,c,r=int(n),int(x),int(c),tuple(map(int,r))
        delta=tuple(q for q,y in zip(ps,r) if (x-y)%q)
        v[n].append((-float(w),x,delta,c,r))
    for n,rows in sorted(v.items()):
        old=earlier()
        used=Counter()
        out=Path('cover/custom.'+str(n)+'.137')
        with out.open('w') as f:
            for nw,x,delta,c,r in sorted(rows):
                b=residue(r)
                if used[delta]>0 or min(distance(b,q) for q in old)<=1000000:continue
                assert c==sum(math.gcd(a,b+i)==1 for i in range(n))
                print(c,*r,file=f)
                old.append(b)
                used[delta]+=1
                print(n,sum(used.values()),x,delta,c,-nw)
                if sum(used.values())>=8:break
if __name__=='__main__':main()
