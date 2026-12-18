"""Direct two-coordinate trace upper bound, using Kapila's exact JSON trial."""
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
m,P=3,18
ctx.prec=180
N=1<<P
data=Path(__file__).with_name("r22_h3_kapila_m3.json").read_bytes()
assert hashlib.sha256(data).hexdigest()=="4430ce5cd58f1bd4a695b047d7263301c4541e8b6a000dc99691779d8ef61aa7"
trial=json.loads(data)
rho=R(9457552011682609)/36028797018963968
sigma=R(2099103)/2097152
k=trial['k'];b=k-1;n=k-2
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
d=c/b;pi=R.pi()/2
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
M=8192
V=math.ceil(float(4*(1/c+a)**2/m2/pi))+1
assert M<V and V*pi>4*(1/c+a)**2/m2 and R(4)/M<T
p=min(((R(4)/j)/(c+4*R(b)/j)**2/m2).lower() for j in [M,V])
tail=2*n**4*(V*(1-p)**(n-4)+(1+R(V)/(n-5))*R(2)**(4-n))
msg('Fourier tail',tail)
assert tail<R('1e-20')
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
# step interval for S+u+v, using three widths
J=math.ceil(edges[-1]*N)
first=last=0
coeff=[[] for _ in basis]
for j in range(J):
 while edges[first+1]*N<=j:first+=1
 while last+1<len(edges) and edges[last+1]*N<j+3:last+=1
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
for _ in range(2):
 Q=[Poly() for p in basis]
 for i,p in enumerate(basis):
  for mask in range(1<<len(p)):
   v=tuple(t for j,t in enumerate(p) if mask>>j&1)
   Q[basis.index(v)]+=(A[i]*kernels[sum(p)-sum(v)]).truncate(J)
 A=Q
H=[[f[J-j-1] for j in range(J)] for f in A]
msg('marginals done')
rad=[2*(rho/m2/(R(1)/2-rho*R(j+1)/N))**2 for j in range(J)]
res=R(0)
for q,indices in pairs.items():
 f=freq[q]
 dens=C.dft(f+[0]*(4*N-2*M-1)+[w.conjugate() for w in f[:0:-1]])
 val=sum(rad[j]*(dens[j].real+R(0,tail/N))*sum(H[i][j]*H[h][j]*(1 if i==h else 2) for i,h in indices) for j in range(J))
 res+=val
# These are assumptions from Kapila's verified_final/m3_final.json.
Dmin=R('0.00001615132')
delta=R('2.4e-52')
assert res.upper()<R('2.12213e-8')*Dmin
upper=(res.upper().sqrt()+delta.sqrt())**2/(Dmin-delta)
msg('cut pair upper assuming Dmin and delta',upper)
assert upper<R('2.12214e-8')
q=F('11.42888323139851')
for B in [3743,3749,3750]:
    margin=F(9457552011682609,36028797018963968)*q-3-B*F('2.12214e-8')
    msg('B, margin',B,margin)
    assert (margin>0)==(B<=3749)
