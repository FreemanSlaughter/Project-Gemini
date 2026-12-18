"""Exact bounds on the infimum of the bilinear discrepancy in prime units.

For each odd grid, L is in decreasing partition order, x=n*w*a and z=n*w.
A split contributes its binomial multiplicity times x[L]-z[L]. The lower
dual v combines ordinary prefix rows and two signed rows per complement.
A uniform pad makes v+pad >= s*R on every nonprime column. Thus when
R.(x-z)=0, v.(x-z) >= z.(s*R-v-pad). Absolute dual coefficients at each
size are bounded by theta or 1-theta, so the full bilinear norm dominates
v.(x-z) by choosing either constant or parity independently at each size.
The upper witnesses mix an exact zero split law with a positive R law.
Run with --red to drop parity or --red-bit to refine the one-bit labels.
"""
from collections import Counter
from fractions import Fraction as Q
from math import prod,comb
from pathlib import Path
import sys,json
here=Path(__file__).resolve().parent
if not (here/'r23_caustic_verify.py').exists():sys.path.insert(0,str(here.parents[1]/'shared/tables'))
from r23_caustic_verify import partitions,cycle_weight,pi_bracket,exact_R1_intervals
assert __debug__
def setup(n):
 global L,I,P,z,R,band,H,split
 L=list(partitions(n)); I={l:i for i,l in enumerate(L)}
 z=[n*cycle_weight(l) for l in L]
 R=exact_R1_intervals(L,[Q(1,n)]*len(L),n,pi_bracket())
 band=range((5*n+18)//19,7*n//19+1)
 P=[]; split=[]; H=[0]*len(L)
 for k in list(range(n//2+1))+[n-b for b in band]:
  for c in partitions(k):
   row=Counter(); par=Counter()
   for b in partitions(n-k):
    l=tuple(sorted(c+b,reverse=True)); i=I[l]
    m=prod(comb(l.count(j),u) for j,u in Counter(c).items())
    row[i]=m;par[i]=m*(-1)**len(b)
    if k>n//2:H[i]+=m
   if k<=n//2:P.append(row)
   else:split.append((c,row,par))
def grouped(kind):
 G={}
 for c,row,par in split:
  k=sum(c)
  key={'full':c,'bit':(k,len(c),2*c[0]>=k),'max':(k,len(c),c[0])}[kind]
  pair=G.setdefault(key,[Counter(),Counter()])
  for r,t in zip(pair,(row,par)):r.update(t)
 return [(sum(c) if kind=='full' else c[0],side,r) for c,pair in G.items() for side,r in enumerate(pair)]
def dot(r,x):return sum(v*x[i] for i,v in r.items())
def read(a):return Q(a['num'],a['den'])
def verify(kind,doc,threshold):
 y=list(map(read,doc['coefficients']))
 s=read(doc['s']); theta=list(map(read,doc['theta']))
 assert s>=0 and len(theta)==len(band) and all(0<=t<=1 for t in theta)
 G=grouped(kind)
 assert len(y)==len(P)+len(G)
 v=[Q(0)]*len(L)
 for j,r in enumerate(P+[r for k,side,r in G]):
  if j>=len(P):
   k,side,_=G[j-len(P)]
   a=theta[band.index(n-k)]
   assert abs(y[j])<= (1-a if side else a)
   if '--red' in sys.argv and side:continue
  for i,m in r.items():v[i]+=m*y[j]
 pad=max([0]+[s*hi-u for (lo,hi),u in zip(R[1:],v[1:])])
 margin=sum(x*(s*lo-u-pad) for x,(lo,hi),u in zip(z,R,v))
 print(n,kind,'floor in millionths',margin*10**6//1)
 assert margin>Q(threshold,10**6),'insufficient signed discrepancy'
def freq(x):
 return [sum(min(d*a,d*b) for d,(a,b) in zip(diff,R)) for diff in ([u-v for u,v in zip(x,z)],[v-u for u,v in zip(x,z)])]
data=json.loads((here/'r26_bands.json').read_text())
for n,threshold in [(19,9212561),(21,3294843),(23,2119008)]:
 setup(n)
 row=data[str(n)]
 x=z.copy(); x[0]=0
 ix=[k for k in range(1,len(L)) if not H[k]]
 assert sum(z)==n and L[0]==(n,)
 assert len(ix)==len(row['zero'])
 for i,u in zip(ix,row['zero']):x[i]=read(u)
 assert min(x)>=0 and x[0]==0 and all(dot(r,x)==dot(r,z) for r in P)
 assert all(u==v for m,u,v in zip(H,x,z) if m)
 assert freq(x)[1]>0
 print(n,"exact zero without frequency")
 verify('full',row['full'],threshold)
 if n==19:verify('bit',row['bit'],791051)
 if n==23:
  xp=[Q(0)]*len(L)
  for j,val in row['bit_positive'].items():xp[int(j)]=read(val)
  assert xp[0]==0 and min(xp)>=0
  pools=grouped('max' if '--red-bit' in sys.argv else 'bit')
  for r in P+[r for k,side,r in pools]:
   assert dot(r,xp)==dot(r,z),'complement labels distinguish the witness'
  assert freq(xp)[0]>Q(15996,100000)
  print('23 pooled signs zero with R(1)=0 by mixing, positive drift millionths',freq(xp)[0]*10**6//1)
 xu=list(map(read,row['entry']))
 assert len(xu)==len(L) and min(xu)>=0 and xu[0]==0
 assert all(dot(r,xu)==dot(r,z) for r in P)
 assert freq(xu)[0]>0
 cost=sum(m*abs(u-v) for m,u,v in zip(H,xu,z))
 print('entrywise millionths ceiling',-((-cost*10**6)//1))
 assert cost<Q({19:19859,21:10313,23:9108}[n],1000)
 # For each size enumerate signs on the 12 largest rows. Charge all
 # remaining entries absolutely. Round costs upwards by a triangle bound.
 den=10**10
 upper=Q(0)
 for k in band:
  cols=[(c,r) for c,r,_ in split if sum(c)==n-k]
  M=[]
  for b in partitions(k):
   vals=[]
   for c,r in cols:
    i=I[tuple(sorted(c+b,reverse=True))]
    u=r[i]*(xu[i]-z[i])
    a=round(u*den)
    vals.append(a)
    upper+=abs(u-Q(a,den))
   M.append(vals)
  M.sort(key=lambda row:sum(map(abs,row)),reverse=True)
  upper+=Q(sum(sum(map(abs,row)) for row in M[12:]),den)
  def opt(j,v):
   if j==min(len(M),12):return sum(map(abs,v))
   return max(opt(j+1,[x+s*y for x,y in zip(v,M[j])]) for s in (-1,1))
  upper+=Q(opt(1,M[0]),den)
 print('bilinear millionths ceiling',-((-upper*10**6)//1))
 assert upper<=Q({19:14559093,21:7820940,23:6790717}[n],10**6)
