"""One-cell variation, python-flint 0.9.0, run with the original Kapila m3 data."""
from pathlib import Path
import sys,hashlib,json,math,time
from fractions import Fraction as F
from collections import Counter
sys.path.insert(0,str(Path(__file__).parent/'lib'))
from flint import arb as R,acb as C,arb_poly as Poly,ctx
assert __debug__
start=time.time()
def msg(*args):print(round(time.time()-start,2),*args,flush=True)
# Exact original data. A. Kapila, Hexagon 2610.00419v2, CC BY 4.0.
# https://github.com/a-kapila/maths-proofs/blob/main/prime-gaps/prime_gap_verified_certificates.zip
# prime_gap_verified/mpfr_runs/m3.json copied without changes.
# python-flint 0.9.0. See the accompanying paper for the derivation.
def run(order):
 m,P=3,18
 ctx.prec=180
 N=1<<P
 data=Path(__file__).with_name("r22_h3_kapila_m3.json").read_bytes()
 assert hashlib.sha256(data).hexdigest()=="4430ce5cd58f1bd4a695b047d7263301c4541e8b6a000dc99691779d8ef61aa7"
 trial=json.loads(data)
 rho=R(9457552011682609)/36028797018963968
 sigma=R(2099103)/2097152
 k=trial['k'];b=k-1;n=k-order
 assert k==110070
 T=R(trial['beta'])/R(k).log()
 c=R(trial['theta'])/R(k).log()
 a=R(trial['relative_shift'])/(c+b*T)
 basis=list(map(tuple,trial['basis']))
 edges=[F(u)*F(trial['delta']) for u in trial['E']]
 assert R(float(edges[-1]))==sigma
 assert all(u<v for u,v in zip(edges,edges[1:])) and edges[0]==0
 profiles=[[R(x) for x in row]+[R(0)] for row in trial['profiles']]
 assert all(len(row)==len(edges) for row in profiles) and len(profiles)==len(basis)
 tau=F(1)-F(1951,2**21)
 offsets=[34,134,334,863,1323]
 changes=[-370,-160,0,150]
 assert sum(x*(v-u) for x,u,v in zip(changes,offsets,offsets[1:]))==0
 assert edges[598]==tau+F(34,2**21) and edges[599]==tau+F(1323,2**21)
 if order!=1:
  edges[598:600]=[tau+F(i,2**21) for i in offsets]
  for i,row in enumerate(profiles):
   row[598:599]=[row[598]+(R(v)/1000000 if i==0 else 0) for v in changes]
 period=4 if order==2 else 8
 pi=R.pi()*2/period;d=c/b
 def moments(j):
  w=pi*j;z=C(0,w);e=(T*z).exp()
  if j:
   u=(e-1)/z
   v=(((T+d)*z).ei()-(d*z).ei())*(-d*z).exp()/b
  else:
   u=T;v=((c+b*T)/c).log()/b
  h=(1/c-e/(c+b*T)+z*v)/b
  out=[]
  for i in range(11):
   out.append((h+2*a*v+a*a*u)/(T**i))
   u,v,h=((e*T**(i+1)-(i+1)*u)/z if j else T**(i+2)/(i+2)),(u-c*v)/b,(v-c*h)/b
  return out
 m2=moments(0)[0].real
 def parts(q):
  if not q:yield ();return
  for p in parts(q[1:]):
   yield (q[0],)+p
   for j,t in enumerate(p):yield p[:j]+(t+q[0],)+p[j+1:]
 pairs={}
 for i,q in enumerate(basis):
  for h in range(i+1):
   pairs.setdefault(tuple(sorted(q+basis[h])),[]).append((i,h))
 plan={q:[(p,mult*math.prod(range(n-len(p)+1,n+1))) for p,mult in Counter(tuple(sorted(p)) for p in parts(q)).items()] for q in pairs}
 # Uniform minorant of one complete oscillation and integration by parts.
 M=2048*period
 V=math.ceil(float(4*(1/c+a)**2/m2/pi))+1
 assert M<V and V*pi>4*(1/c+a)**2/m2 and R(period)/M<T
 p=min(((R(period)/j)/(c+period*R(b)/j)**2/m2).lower() for j in [M,V])
 tail=2*n**4*(V*(1-p)**(n-4)+(1+R(V)/(n-5))*R(2)**(4-n))
 msg('Fourier tail',tail)
 assert tail<R('2e-50')

 # A Chernoff bound controls the signed periodization error.
 assert T>R("0.37") and T<R("0.4")
 assert ((c+b*T)/c).log()/b+a*T<R('0.001')
 assert R("0.0001")<m2<R("0.000104646101528713")
 assert sum(max(abs(x) for x in row)/T**len(q) for q,row in zip(basis,profiles))<14
 z=R(12);e=(T*z).exp()
 v=(((T+d)*z).ei()-(d*z).ei())*(-d*z).exp()/b
 h=(1/c-e/(c+b*T)+z*v)/b
 assert ((h+2*a*v+a*a*(e-1)/z)/m2)**k<R('1.6e10')
 if order==0:
  from flint import acb_poly
  freq={q:[] for q in pairs}
  for j in range(M+1):
   mus=[v/m2 for v in moments(j)]
   ph=[mus[0]**(n-i) for i in range(5)]
   for q,terms in plan.items():
    freq[q].append(sum(mult*ph[len(p)]*math.prod(mus[i] for i in p) for p,mult in terms))
  msg('transforms done')
  ctx.prec=150
  def rat(t):return R(t.numerator)/t.denominator
  E=[rat(u) for u in edges]
  X=[C(0,-pi*u).exp() for u in E]
  Y=[C(0,-64*pi*u).exp() for u in E]
  res=R(0)
  for q,indices in pairs.items():
   w=freq[q]
   u=[0]+[w[j]*C(0,1)/(4*pi*j) for j in range(1,M+1)]
   L=[C(0)]*len(E)
   for l in range(M,-1,-64):
    L=[x+y*v for x,y,v in zip(acb_poly(u[l:l+64]).evaluate(X,algorithm='iter'),Y,L)]
   for j in range(len(E)-1):
    u=E[j+1]-E[j]
    mass=(L[j+1]-L[j]).real+w[0].real*u/8+R(0,tail*u)
    res+=mass*sum(profiles[i][j]*profiles[h][j]*(1 if i==h else 2) for i,h in indices)
  msg('D upper',res)

  return res
 if order==1:
  freq={q:[] for q in basis}
  for j in range(M+1):
   mus=[v/m2 for v in moments(j)]
   u=pi*j/(2*N)
   fac=(-C(0,u)).exp()/(8*N)
   ph=[mus[0]**(n-i)*fac for i in range(5)]
   for q in basis:
    terms=plan[q]
    freq[q].append(sum(mult*ph[len(p)]*math.prod(mus[i] for i in p) for p,mult in terms))
  msg('transforms done')
 else:
  freq={q:[] for q in pairs}
  for j in range(M+1):
   mus=[v/m2 for v in moments(j)]
   u=pi*j/(2*N)
   fac=(-C(0,u)).exp()*u.sinc()/(4*N)
   ph=[mus[0]**(n-i)*fac for i in range(5)]
   for q,terms in plan.items():
    freq[q].append(sum(mult*ph[len(p)]*math.prod(mus[i] for i in p) for p,mult in terms))
  msg('transforms done')
 ctx.prec=82
 # step interval for S+u+v, using order+1 widths
 J=math.ceil(edges[-1]*N)
 first=last=0
 coeff=[[] for _ in basis]
 for j in range(J):
  while edges[first+1]*N<=j:first+=1
  while last+1<len(edges) and edges[last+1]*N<j+order+1:last+=1
  for i,row in enumerate(profiles):
   value=row[first]
   for h in range(first+1,last+1):value=value.union(row[h])
   coeff[i].append(value)
 A=[Poly(row[::-1]) for row in coeff]
 del coeff
 ker=[[] for _ in range(6)]
 for j in range(math.floor(float(T*N))+1):
  l=R(j)/N;r=R(j+1)/N
  if r>T:
   assert l<T
   r=T
  t=l.union(r)/T
  g=((c+b*r)/(c+b*l)).log()/b+a*(r-l)
  for i in range(6):ker[i].append(g*t**i)
 assert r.overlaps(T)
 kernels=list(map(Poly,ker))
 for _ in range(order):
  Q=[Poly() for p in basis]
  for i,p in enumerate(basis):
   for mask in range(1<<len(p)):
    v=tuple(t for j,t in enumerate(p) if mask>>j&1)
    Q[basis.index(v)]+=(A[i]*kernels[sum(p)-sum(v)]).truncate(J)
  A=Q
 H=[[f[J-j-1] for j in range(J)] for f in A]
 msg('marginals done')
 if order==2:
  rad=[2*(rho/m2/(R(1)/2-rho*R(j+1)/N))**2 for j in range(J)]
  res=R(0)
  for q,indices in pairs.items():
   f=freq[q]
   dens=C.dft(f+[0]*(4*N-2*M-1)+[w.conjugate() for w in f[:0:-1]])
   val=sum(rad[j]*(dens[j].real+R(0,tail/N))*sum(H[i][j]*H[h][j]*(1 if i==h else 2) for i,h in indices) for j in range(J))
   res+=val
  msg("trace",res.upper())
  return res.upper()
 step=[R(2**21-1951+v)/2**21 for v in offsets]
 def difference(s):
  if s+T<=step[0]:return R(0)
  if s+T<step[-1]:return R(0,R(370)/1000000*(step[-1]-step[0])*(1/(c+b*(T-R(1)/1000))+a))
  return sum(R(v)*((c+b*(hi-s))/(c+b*(lo-s))).log()/b/1000000 for v,lo,hi in zip(changes,step,step[1:]))
 msg('start')
 bins=math.ceil(N*tau)
 prev=C(0).real
 mult=[]
 for j in range(bins):
  s=R(j+1)/N
  if (j+1)>N*tau:s=R(2**21-1951)/2**21
  x=difference(s)
  v=x.union(prev)
  if j+1>N*tau:v=v.union(R(0))
  mult.append(v)
  prev=x
 msg('diff')
 values=[R(0)]*bins
 for i,q in enumerate(basis):
  f=freq[q]
  dens=C.dft(f+[0]*(8*N-2*M-1)+[w.conjugate() for w in f[:0:-1]])

  err=tail/N+sum(abs(w)*pi*j/N for j,w in enumerate(f))
  for j in range(bins):
   density=dens[j].real+R(0,err)
   values[j]+=density*H[i][j]
   if not i:values[j]+=density*mult[j]/2
 res=sum(x*y for x,y in zip(mult,values))*2*k/m2
 msg('scaled change',res.lower(),res.upper())
 return res.lower()

# Separate the computed enclosures from the assumed source inputs.
norm=run(0)
assert R('0.00001615136094')<norm<R('0.00001615136095')
change=run(1)
assert change>R('6.9721e-10')
trace=run(2)
assert trace<R('3.427518e-13')
ctx.prec=100
# Assume the source single marginal lower bound and pbad <= 4e-54.
k0=110070
num=k0*R('1.75495584599945e-13')/R('0.000104646101528713')+R('6.972e-10')
loss=R('1e-20')
lo=R('0.00001615136093')
q=(num-loss)/R('0.00001615136095')
cost=(R('3.427518e-13').sqrt()+R('1e-51').sqrt())**2/lo
msg("q lower and cost upper",q,cost)
assert q>R('11.42890502') and cost<R('2.12214e-8')
for B in [4018,4019]:
 margin=F(9457552011682609,2**55)*F("11.42890502")-3-B*F("2.12214e-8")
 msg("pairs and surplus",B,margin)
 assert margin>F("1.4372e-8") if B==4018 else margin<0

# The sweep checker verifies admissibility. Here we reconstruct the list
# and verify the two additional distances and the tuple hash.
from bisect import bisect_left
data=json.loads(Path(__file__).with_name("r22_sweep.json").read_bytes())
lo,hi=data['lo'],data['hi']
a=bytearray([1])*(hi-lo+1)
ps=[i for i in range(2,k0+1) if all(i%j for j in range(2,math.isqrt(i)+1))]
assert len(ps)==len(data['residues'])
for p,r in zip(ps,data['residues']):
 a[(r-lo)%p::p]=bytes(len(range((r-lo)%p,len(a),p)))
t=[lo+i for i,v in enumerate(a) if v]
assert len(t)==k0
assert hashlib.sha256("".join("%d\n"%x for x in t).encode()).hexdigest()==data["tuple_sha256"]
for D,B in [(1357514,4018),(1357512,4028)]:
 assert sum(bisect_left(t,x-D) for x in t)==B
 msg('span and pair count',D,B)
