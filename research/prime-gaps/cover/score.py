from math import prod,isqrt,log,exp
import sys,bisect
n,p=map(int,sys.argv[1:3])
ps=[i for i in range(2,p+1) if all(i%d for d in range(2,isqrt(i)+1))]
m=prod(ps)
basis=[(m//q)*pow(m//q,-1,q) for q in ps]
mu=float(sys.argv[3])
ln=log(m)+mu
pr=prod(q/(q-1) for q in ps)/ln
f=[pr*pr*(1-pr)**i for i in range(n)]
mx=round(ln*33);mn=mx
eligible=[False]*(mx+1)
for l in open('../records/merits.txt'):
 z=l.split()
 if (g:=int(z[0]))>mx:break
 if g/float(z[1])>ln:
  eligible[g]=True
  mn=min(mn,g)
print(ln,pr,mn,mx,file=sys.stderr)
rows=[]
for line in sorted(set(sys.stdin.read().splitlines()),key=lambda s:(int(s.split()[0]),s))[:800]:
 score,*rr=map(int,line.split())
 y=sum(x*b for x,b in zip(rr,basis))%m
 if any(min(y%(m//d),(-y)%(m//d))<100*n for d in (210,42,30,6,2)):continue
 length=mx*2+1
 marks=bytearray(length)
 for q,x in zip(ps,rr):
  a=(x+mx-n//2)%q
  marks[a::q]=b'\x01'*((length-1-a)//q+1)
 assert marks[mx-n//2:mx-n//2+n].count(0)==score
 xs=[i for i,c in enumerate(marks) if c==0]
 mid=bisect.bisect_left(xs,mx)
 prob=0
 for i in range(mid):
  for j in range(max(mid,bisect.bisect_left(xs,xs[i]+mn)),bisect.bisect_right(xs,xs[i]+mx)):
   if eligible[xs[j]-xs[i]]:
    prob+=f[j-i-1]
 rows.append((-prob,score,y,line))
taken=[]
for rank,score,y,line in sorted(rows):
 if any(min((y-z)%m,(z-y)%m,(y+z)%m,(-y-z)%m)<n*100 for z in taken):continue
 taken.append(y)
 print(line)
 print((score,-rank,y),file=sys.stderr)
 if len(taken)>=6:break
