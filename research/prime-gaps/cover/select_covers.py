from math import prod,isqrt
import sys
n,p=map(int,sys.argv[1:3])
ps=[i for i in range(2,p+1) if all(i%d for d in range(2,isqrt(i)+1))]
m=prod(ps)
basis=[(m//q)*pow(m//q,-1,q) for q in ps]
rows=[]
for line in sorted(set(open('pool.txt').read().splitlines()),key=lambda s:(int(s.split()[0]),s))[:5000]:
 score,*rr=map(int,line.split())
 y=sum(x*b for x,b in zip(rr,basis))%m
 if any(min(y%(m//d),(-y)%(m//d))<100*n for d in (210,42,30,6,2)):continue
 marks=bytearray(n)
 for q,x in zip(ps,rr):
  marks[x::q]=b'\x01'*((n-1-x)//q+1)
 assert marks.count(0)==score
 s1=marks[n//4:-n//4].count(0)
 s2=marks[n//8:-n//8].count(0)
 s3=marks[n//16:-n//16].count(0)
 rank=score+.25*s1+.2*s2+.22*s3
 rows.append((rank,score,s1,s2,s3,y,line))
taken=[]
for row in sorted(rows):
 rank,score,s1,s2,s3,y,line=row
 if any(min((y-z)%m,(z-y)%m,(y+z)%m,(-y-z)%m)<n*100 for z in taken):continue
 taken.append(y)
 print(line)
 print((score,s1,s2,s3,y),file=sys.stderr)
 if len(taken)>=6:break
