"""Select 137# classes disjoint even after projection to 97#."""
from math import isqrt, prod
from pathlib import Path

ps=[i for i in range(2,138) if all(i%d for d in range(2,isqrt(i)+1))]
A=prod(q for q in ps if q<=97)
basis=[A//q*pow(A//q,-1,q) for q in ps if q<=97]
def start(r):
    return -sum(x*y for x,y in zip(r,basis))%A
def sep(x,y):
    return min((x-y)%A,(y-x)%A,(x+y)%A,(-x-y)%A)
def readprior(path):
    return [start(map(int,row.split()[1:])) for row in Path(path).read_text().splitlines()]
taken=readprior("prior.txt")
seen={}
for line in Path('ranked.txt').read_text().splitlines():
    fields=line.split()
    if len(fields)!=38:continue
    rate,raw,pick=map(float,fields[:3])
    cut,c,*r=map(int,fields[3:])
    if c<=320 or c>=384:continue
    b=start(r)
    # Reject all small shifts from known low-divisor constructions.
    if any(min(b%(A//d),-b%(A//d))<=1000000 for d in (2,6,10,30,42,210,2310,46410,30030)):continue
    delta=[q for q,v in zip(ps,r) if (1975-v)%q]
    if (b not in seen) or (rate>seen[b][0]):
        seen[b]=(rate,raw,pick,cut,c,r,delta)
def write(path,multi,skip,depth):
    used=set()
    with open(path,'w') as f:
        for b,row in sorted(seen.items(),key=lambda v:-v[1][0]):
            rate,raw,pick,cut,c,r,delta=row
            if len(delta)!=multi+3 or any(sep(b,y)<=1000000 for y in taken):continue
            signature=tuple(delta[3:])
            if signature in used:continue
            if skip and delta[2]==5:continue
            if not skip and delta[2]!=5:continue
            assert len(r)==len(ps) and c==sum(all(i%q!=x for q,x in zip(ps,r)) for i in range(3950))
            taken.append(b)
            used.add(signature)
            print(c,*r,file=f)
            print(path,len(used),f'{rate:.5g}',f'{raw:.5g}',f'{pick:.5g}',cut,c,delta)
            if len(used)==depth:break
write('double.3950.137',2,False,12)
write('single.3950.137',1,False,8)
write('other.3950.137',2,True,4)

# Shift the alignment center before testing triple mutations.
seen={}
for line in Path('refined.txt').read_text().splitlines():
    fields=line.split()
    assert len(fields)==39
    center=int(fields[0])
    rate,raw,pick=map(float,fields[1:4])
    cut,c,*r=map(int,fields[4:])
    if c<=320 or c>=384:continue
    b=start(r)
    if any(min(b%(A//d),-b%(A//d))<=1000000 for d in (2,6,10,30,42,210,2310,46410,30030)):continue
    delta=[q for q,v in zip(ps,r) if (center-v)%q]
    if len(delta)!=6 or sum(q<=97 for q in delta)<5:continue
    if (b not in seen) or (rate>seen[b][0]):
        seen[b]=(rate,raw,pick,cut,c,r,delta)
write('triple.3950.137',3,False,8)
