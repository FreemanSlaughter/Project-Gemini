"""Fine pair trace only for the wide trial, python-flint 0.9.0, run with r23_wide_m3.json."""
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
# prime_gap_verified/mpfr_runs/m3.json with additional step boundaries and changed heights for 1, Z2, Z3.
# python-flint 0.9.0. See the accompanying paper for the derivation.
def run(order):
 m,P=3,20
 assert order==2
 ctx.prec=180
 N=1<<P
 data=Path(__file__).with_name("r23_wide_m3.json").read_bytes()
 assert hashlib.sha256(data).hexdigest()=="869a895977dce1cde74dfa70cf70e4ea55ddc8a0ff3b9068b423a7dacd7d43b9"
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
 if order==2:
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

if __name__=='__main__':
 trace=run(2)
 m,e=trace.upper().man_exp()
 out=dict(num=str(int(m)<<max(0,int(e))),den=str(1<<max(0,-int(e))))
 print(out,flush=True)
 if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(out,indent=2)+'\n')
