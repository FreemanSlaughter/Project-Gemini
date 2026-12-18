"""Two-bead bound on the six-cell variation. Derived from r22_chord.py.
Use python-flint 0.9.0 with adjacent r22_h3_kapila_m3.json.
Run with --arithmetic to check only r23_beads.json and the rational controls."""
from pathlib import Path
import sys,hashlib,json,math,time
from fractions import Fraction as F
from collections import Counter
sys.path.insert(0,str(Path(__file__).parent/'lib'))
if "--arithmetic" not in sys.argv:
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

 offsets=[-3834,-3190,-2545,-1900,-1256,-945,-650,-310,-145,-48,0,10,34,80,144,244,390,546,753,925,1140,1323,1645,1968,2290,2613,3258,3902]
 changes=[-36,36,-48,48,-92,-53,0,49,110,175,365,576,-447,-320,-196,-100,-22,48,103,142,174,-61,-17,23,61,-29,29]
 Q=2**21
 bp=[Q-1951+u for u in offsets]
 assert len(bp)==len(changes)+1 and bp[-1]==edges[-1]*Q
 assert all(x<y for x,y in zip(bp,bp[1:]))
 if order!=1:
  from bisect import bisect_right
  new=sorted(set(edges+[F(u,Q) for u in bp]))
  for i,row in enumerate(profiles):
   profiles[i]=[]
   for x in new:
    j=bisect_right(bp,x*Q)-1
    add=R(changes[j])/10**6 if i==0 and 0<=j<len(changes) else R(0)
    profiles[i].append(row[bisect_right(edges,x)-1]+add)
  edges=new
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

 # Exact bin means and an upper bound for their within-bin oscillations.
 # A and B denote the first and second primitives, respectively.
 bins=math.ceil(N*tau)
 Q=2**21;stride=Q//N
 assert stride*N==Q
 A=[];B=[]
 for j in range(math.floor(float(T*Q))+2):
  y=R(j)/Q
  if y>=T:
   assert j==math.floor(float(T*Q))+1
   y=T
  v=(1+y/d).log()/b
  A.append(v+a*y)
  B.append((y+d)*v-y/b+a*y*y/2)
 last=len(A)-1
 assert R(last-1)/Q<T<R(last)/Q
 mean=[R(0)]*bins;osc=[R(0)]*bins
 # h changes by -z/10^6 at t=e/Q. Hence d(s)=sum z A(e/Q-s)/10^6.
 for e,z in zip(bp,[x-y for x,y in zip([0]+changes,changes+[0])]):
  if not z:continue
  for j in range(max(0,(e-last)//stride-1),min(bins,(e+stride-1)//stride)):
   l=e-stride*j;r=max(0,e-min(Q-1951,stride*(j+1)))
   if r>=last:continue
   a0,b0=A[r],B[r]
   if l<last:a1,b1=A[l],B[l]
   else:a1,b1=A[last],B[last]+(R(l)/Q-T)*A[last]
   mean[j]+=z*(b1-b0)
   osc[j]+=abs(z)*(a1-a0)
 # For steps wholly above the integration limit T the constant A(T)
 # contributions must also be included. Recompute by a prefix sum.
 prefix=[0]*(bins+1)
 for e,z in zip(bp,[x-y for x,y in zip([0]+changes,changes+[0])]):
  cnt=min(bins,max(0,(e-last)//stride))
  prefix[0]+=z;prefix[cnt]-=z
 running=0
 for j in range(bins):
  running+=prefix[j]
  width=min(stride,Q-1951-stride*j)
  assert width>0
  mean[j]=(mean[j]*N+running*A[last]*R(width)/stride)/1000000
  osc[j]=osc[j]/1000000
 msg("bin means")
 values=[R(0)]*bins
 for i,q in enumerate(basis):
  f=freq[q]
  dens=C.dft(f+[0]*(8*N-2*M-1)+[w.conjugate() for w in f[:0:-1]])

  err=tail/N+sum(abs(w)*pi*j/N for j,w in enumerate(f))

  for j in range(bins):
   density=dens[j].real+R(0,err)
   values[j]+=density*H[i][j]
   if not i:
    if not j:square=R(0);us=[]
    us.append(max(R(0),density.lower()))
    square+=max(R(0),density.lower())*mean[j]**2
 # Use an interval for the signed factor. Error from the product of
 # its deviation from centre with the deviation of d from its mean.
 res=R(0)
 beads=R(0)
 fallback=0
 relaxed=R(0)
 ceiling=R(0)
 for j,(v,y,w,u) in enumerate(zip(values,mean,osc,us)):
  res+=v*y+R(0,v.rad()*w.upper())
  if y.is_zero() and w.is_zero():continue
  p=R(min(stride,Q-1951-stride*j))/stride
  m=abs(y)/p
  r=v.rad()
  # For width 2h and mean magnitude m, the optimal penalty reduction is
  # (A-rm)_+^2/A with A=h(2r-uh), h=min(width/2,r/u).
  # If A cannot be separated from zero, use the bound loss >= f(m)-2rh.
  r=r.upper()
  he=w.upper()/2
  if u>0:he=he.min(r/u)
  loss=u*m*m-2*r*m
  amp=he*(2*r-u*he)
  if amp>0:
   loss-=(amp-r*m).max(0)**2/amp
  elif not (he.is_zero() or r.is_zero()):
   fallback+=1
   loss-=2*r*he
  beads+=2*v.mid()*y+p*loss
  h=m
  if not (m>=w):
   if w>0:h=m+(w-m).max(0)**2/(2*w)
   else:h=m+abs(w)/2
  z=(r/u).max(m).min(h) if u>0 else h
  relaxed+=2*v.mid()*y+p*(u*z**2-2*r*z)
  ceiling+=2*v.mid()*y+p*(u*m**2-2*r*m)
 msg('uncertain-zero fallback bins',fallback)
 for name,change in [('beads',beads*k/m2),('original',(2*res+square)*k/m2),('chord',relaxed*k/m2),('constant',ceiling*k/m2)]:
  num=k*R('1.75495584599945e-13')/R('0.000104646101528713')+change
  q=(num-R('1e-20'))/R('0.000016151322122')
  msg(name,change,q,(rho*q-3)/R('2.1222e-8'))
  if name=='beads':
   assert fallback==0 and change>R('5.38548815604e-10') and q>R('11.42892269521')
  if name=='constant':
   assert (rho*q-3)/R('2.1222e-8')<R('4237.293')

def arithmetic():
 rho=F(9457552011682609,2**55)
 k=110070
 numerator=F('1.75495584599945e-13')
 m2=F('0.000104646101528713')
 gain=F('5.38548815604e-10')
 debit=F('1e-20')
 norm=F('0.000016151322122')
 v=(k*numerator/m2+gain-debit)/norm
 q=F('11.42892269521')
 assert q<v<q+F('1e-11')
 vals=dict(rho=rho,k=k,numerator=numerator,m2=m2,gain=gain,debit=debit,norm=norm,
           raw=v,q=q,q_red=q+F('1e-11'),gate_limit=(rho*q-3)/4239)
 for name,c,b in [('old',F('2.1222e-8'),4237),('gate',F('2.12129e-8'),4239)]:
  delta=rho*q-3-b*c
  assert delta>0>delta-c
  vals.update({name+'_'+key:x for key,x in dict(price=c,b=b,margin=delta,red_b=b+1,red_margin=delta-c).items()})
 return vals

if __name__=='__main__':
 if '--arithmetic' not in sys.argv:run(1)
 vals=arithmetic()
 cert=Path(__file__).with_name("r23_beads.json")
 assert json.loads(cert.read_text())['rationals']=={k:dict(num=str(v.numerator),den=str(v.denominator)) for k,v in vals.items()}
 print("Arithmetic controls passed. Fine gate price is an input.")
