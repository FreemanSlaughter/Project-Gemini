"""Binary width tests. Run with Python 3.10+ and assertions enabled."""
from fractions import Fraction as Q
from itertools import combinations
from math import lcm
def product(x,y):
 return sum(a*b for a,b in zip(x,y))
def waves(n):
 for t in sorted(set(Q(i,j) for j in range(2,n+1) for i in range(1,j//2+1))):
  yield tuple(2*abs(k*t-round(k*t)) for k in range(1,n+1))
def word(bits,n):
 return tuple(Q(sum(a!=b for a,b in zip(bits,bits[j%len(bits):]+bits[:j%len(bits)])),len(bits)) for j in range(1,n+1))
def vertices(n,extra):
 rows=[tuple(int(i==j) for i in range(n))+(0,) for j in range(n)]
 for p in list(waves(n))+[word(w,n) for w in extra]:
  row=p[1:]+(1,p[0])
  scale=lcm(*(Q(v).denominator for v in row))
  rows.append(tuple(int(v*scale) for v in row))
 corners=set()
 for active in combinations(rows,n):
  mat=list(active)
  for j in range(n):
   k=next((k for k in range(j,n) if mat[k][j]),None)
   if k is None:break
   mat[j],mat[k]=mat[k],mat[j]
   r=mat[j]
   for k in range(j+1,n):
    if mat[k][j]:
     a=mat[k]
     mat[k]=tuple(x*r[j]-a[j]*y for x,y in zip(a,r))
  else:
   val=[]
   for j in reversed(range(n)):
    x=Q(mat[j][-1]-product(mat[j][j+1:-1],val),mat[j][j])
    if x<0:break
    val.insert(0,x)
   else:
    if all(product(row,val)>=row[-1] for row in rows):
     corners.add(tuple(val))
 return corners
def check(n,p):
 scale=lcm(*(x.denominator for x in p))
 a=[int(v*scale) for v in p]
 mask=(1<<n)-1
 edges=[(v,(2*v+b)&mask,scale*((v&1)^b)-a[-1]-sum(a[j-1]*(((v>>j)&1)^b) for j in range(1,n))) for v in range(mask+1) for b in range(2)]
 d=[0]*(mask+1)
 for _ in range(mask+1):
  change=False
  for u,v,c in edges:
   if d[v]<d[u]+c:
    change=True
    d[v]=d[u]+c
  if not change:return True
 return False
if __name__=='__main__':
 for n,extra in [(6,[]),(7,['1001000'])]:
  prices=vertices(n,extra)
  failed=[p for p in prices if not check(n,p)]
  print(n, len(prices), len(failed),failed[:4],flush=True)
  assert not failed and len(prices)==(10 if n==6 else 25)
def example():
 def spectra(t):
  return tuple(2*abs(i*t-round(i*t)) for i in [1,2,3,7])
 caps=(Q(22,35),Q(26,35),Q(94,105))
 widths=(2,3,7)
 def weighted(pairs):
  return tuple(sum(k*d[i] for k,d in pairs) for i in range(4))
 def target(u):
  f=caps[0]+u
  return (f,)+tuple(r*(f+(r-1)*(k+u-1)) for r,k in zip(widths,caps))
 def bits(s):
  return tuple(word(s,7)[i-1] for i in (1,2,3,7))
 assert weighted([(Q(4,5),bits('1001000')),(Q(1,5),bits('1010100'))])==target(0)
 for s in range(128):
  b=format(s,'07b')
  f,x,y,z=bits(b)
  assert 3*f<=x+4*y
  if 3*f==x+4*y:
   assert b in [r[i:]+r[:i] for t in ['0000000','1001000','1010100'] for r in (t,t.translate(str.maketrans('01','10'))) for i in range(7)]
 for r in (1,2,3,7):
  for j in range(r+1):
   f,x,y,z=spectra(Q(j,2*r))
   assert 5*f<=x+7*y+4*z
 f,x,y,z=target(0)
 assert 5*f-x-7*y-4*z==Q(8,35)
 assert weighted([(Q(k,215),spectra(t)) for k,t in zip([24,90,14,87],[Q(0),Q(2,7),Q(1,3),Q(3,7)])])==target(Q(4,4515))
if __name__=='__main__':
 example()
