"""Freeze every part above Y, then match by the final small part.
--red increases the local gap at Y=25/3 until this upper bound misses.
"""
from fractions import Fraction as Q
from pathlib import Path
import sys,json
assert __debug__
def rat(q):return dict(num=q.numerator,den=q.denominator)
def up(x,y):return -(-x//y)
def qceil(x):return up(x.numerator,x.denominator)
def read(name):
 p=Path(__file__).with_name(name)
 return json.loads((p if p.exists() else Path('../../shared/tables')/name).read_text())
split=read('r26_split.json')
H=6000;S=10**14
# Integer upper bound for omega on grid cells through ten.
b=[0]*H
v=H*S
for i in range(H,10*H):
 v+=b[i-H]
 b.append(up(v,i))
# The bound on [9,10] propagates by the delay equation.
# Integer upper bound for rho(i/H), left rectangles.
rho=[S]*(H+1)
a=H*S
for i in range(H+1,9*H+1):
 rho.append(up(a,i))
 a+=rho[i]-rho[i-H]
# V(x) needed x>=49, weighted small-part first moment only x>=57.
def estimate(Y):
 m=int(Y*H)
 assert m==Y*H and 2<=Y<=Q(25,3)
 u=[0]*H;acc=0
 for i in range(H,59*H):
  if i<m:
   u.append(up(H*rho[i-H],i))
  else:
   if i==m:acc=sum(u[:i-H])
   else:acc-=u[i-m-1]
   acc+=u[i-H]
   u.append(up(acc,i))
 # u[i] bounds unmatched density on (i/H,(i+1)/H)
 # Convolve with the atom + Y-rough Buchstab density.
 def conv(X,t):
  direct=max(u[X*H:])
  if t:direct*=59
  bd=0 if t else H*H*S*max(b[min(9,X*H//m)*H:])
  # Bucket the remaining Buchstab argument into integer ranges [j,j+1].
  for j in range(1,10):
   l=0 if j==9 else X*H-(j+1)*m
   l=max(0,l)
   r=(59*H if j==1 else X*H-j*m)
   r=max(0,r)
   if r<=l:continue
   w=max(b[j*H:])
   bd+=w*sum(u[i]*((i+1) if t else H) for i in range(l,r))
  return direct+up(bd,m*H*S)
 V=conv(49,False);T=conv(57,True)
 assert (Y-1)*V>=T
 cap=Q(V,S)-Q(10,121)*((Y-1)*V-T)/S
 return dict(Y=rat(Y),V=V,T=T,cap=rat(cap))
rows=[estimate(Y) for Y in [Q(4),Q(9,2),Q(5),Q(6),Q(7),Q(8),Q(25,3)]]
U=Q(split['full_upper'],split['den'])
assert U==Q(316530149,10**11)
target=Q(16738492,10**10)
err=Q(1,10**12)
def score(row,f):
 cap=Q(row['cap']['num'],row['cap']['den'])
 return qceil((U*(f+(1-f)*cap*10**6/561461)+err)*10**11)
for row,gap in zip(rows,[0,58,177,307,376,419,430]):
 row['gap']=rat(Q(gap,1000))
 row['upper']=score(row,Q(gap,1000))
 assert (row['upper']<target*10**11)==(gap>0)
red=score(rows[-1],Q(431,1000))
assert red>target*10**11
doc=dict(model='Continuum incidence model. Freeze all sizes above Y, one oriented split bound among remaining sizes. Reference unmatched mass bounds only.',H=H,S=S,full_upper=rat(U),target=rat(target),error=rat(err),price_scale=10**11,rows=rows,red431=red)
p=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:p.write_text(json.dumps(doc,indent=2)+'\n')
assert doc==json.loads(p.read_text())
print([r['upper'] for r in rows],red)
if '--red' in sys.argv:assert red<target*10**11,'431/1000 misses'
