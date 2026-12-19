import math
ps=[q for q in range(2,138) if all(q%d for d in range(2,math.isqrt(q)+1))]
rows=[]
for l in open("rank137.txt"):
 s,p,a,q,t,x,cut,c,*r=l.split()
 rows.append((float(s)*float(p)/(1+0.004*(int(c)-350)),int(q),int(a),l))
s=set();out=[]
for _,q,a,l in sorted(rows,reverse=True):
 if q in s or (not q and -a in s):continue
 s.add(q if q else -a)
 out.append(l)
with open('primorial.3950.137','w') as f:
 for l in [z for z in out if z.split()[3]=='0'][:4]+[z for z in out if z.split()[3]!='0'][:4]:
  row=l.split()
  print(*row[:8])
  c,*r=map(int,row[7:])
  assert len(r)==len(ps) and c==sum(all(i%q!=x for q,x in zip(ps,r)) for i in range(3950))
  print(c,*r,file=f)
