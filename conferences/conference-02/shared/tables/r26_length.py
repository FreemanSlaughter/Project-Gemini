"""R26 I2: ordinary prefix in total length, for the strip incidence relaxation.
Directed integer integration. --red tries the length-13 lower gate at 14.
"""
import sys,json
from fractions import Fraction as Q
from pathlib import Path
from array import array
assert __debug__
H=2400
S=10**12
J,Z=40,600
assert H%(30*J)==H%Z==0
def up(a,b):return -(-a//b)
def rat(x):
 x=Q(x)
 return dict(num=x.numerator,den=x.denominator)
# H_k = x omega_k(x), scaled by H*S. The integral of omega_k
# over [(i-1)/H,i/H] is enclosed by the opposite corners / H.
D=68*H
def extend(a,upper):
 b=array('q',[0])*(D+1)
 for i in range(H+1,D+1-H):
  t=a[i-1]//i if not upper else up(a[i],i-1)
  b[i+H]=b[i+H-1]+t
 return b
def total(upper):
 a=array('q',[0])*H+array('q',[H*S])*(D+1-H)
 for i in range(H+1,D+1-H):
  t=a[i-1]//i if not upper else up(a[i],i-1)
  a[i+H]=a[i+H-1]+t
 return a
one=array('q',[0])*H+array('q',[H*S])*(D+1-H)
lo=[None,one];hi=[None,one]
tl=[None,total(False)];th=[None,total(True)]
for k in range(2,14):
 lo.append(extend(lo[-1],False));hi.append(extend(hi[-1],True))
 tl.append(extend(tl[-1],False));th.append(extend(th[-1],True))
# Ordinary Buchstab enclosure, CB24 031, verified here.
def buchstab():
 h=300000
 a=[0]*h;b=[0]*h
 low=high=h*S
 w=W=S
 for i in range(h,10*h):
  j=i%h
  nl=low+(a[j] if i>=2*h else 0)
  nh=high+(b[j] if i>=2*h else 0)
  a[j]=low//(i+1);b[j]=up(nh,i)
  if i>=9*h:
   w=min(w,a[j])
   if i==9*h:W=0
   W=max(W,b[j])
  low,high=nl,nh
 return w,W
w,W=buchstab()
assert 56145*S//100000<=w<=W<=56147*S//100000
# K[m] majorizes omega_{>=m} on [30,68].
K=[0]+[max(up(a[i+1],i) for i in range(30*H,68*H)) for a in th[1:]]
def gaps(x,y):
 # parity sums for normalized l,u, 2<=x/H<=y/H<5
 assert 2*H<=x<=y<5*H
 return (w-up(2*(hi[2][y]+hi[4][y]),y),2*(lo[1][y]+lo[3][y])//y-W), (W-2*(lo[2][x]+lo[4][x])//x,up(2*(hi[1][x]+hi[3][x]),x)-w)
def run():
 lower=[0]*11
 upper=[0]*12
 red=[0]*11
 raw=[0]*11; plain=[0]*11; free=[0]*11
 for i in range(J):
  r=125*H+i*(H//J);R=r+H//J
  for j in range(Z):
   z=j*(H//Z);zz=z+H//Z
   v=7*r//15-H+z;V=7*R//15-H+zz
   s=r//30-zz;t=R//30-z
   T=8*r//15-zz;U=8*R//15-z
   assert 2*T>=31*t and U<68*H and T>65*H
   g,G=gaps(s,t)
   a,_=gaps(s-H,t-H)
   assert min(g+a)>0
   for k in range(1,12):
    # k=11 sums every k>=11 for upper only.
    l,h=(lo[k],hi[k]) if k<=10 else (tl[k],th[k])
    # 1-2v/r=1/15+2(1-z)/r, marked integral H_k(v)-H_k(v-r/15+1).
    d=v-r//15+H;e=V-R//15+H
    wt=up((R+30*(H-z))*h[V],15*r*v)+up(2*(h[V]-l[d]),r)
    if k==11:
     upper[k]+=wt*max(G)
     continue
    wl=(r+30*(H-zz))*l[v]//(15*R*V)+max(0,2*(l[v]-h[e])//R)
    assert wt>=wl>=0
    parity=k%2
    c=1+2*parity
    upper[k]+=wt*min(G[parity],up(c*th[14-k][U],T))
    free[k]+=wl*g[parity]
    raw[k]+=wt*up(c*th[14-k][U],T)
    plain[k]+=wt*G[parity]
    for L,acc in [(13,lower),(14,red)]:
     m=L-k
     # constant rescaling throughout, or rescaling only above b=s/2
     cap=min(c* S,a[parity]*S//K[m-1])
     full=cap*tl[m][T]//(U*S)
     rough=c*tl[m][2*T*H//t]//U
     acc[k]+=wl*min(g[parity],max(full,rough))
 return lower,upper,red,raw,plain,free
l,u,d,raw,plain,free=run()
N=J*Z*S*S
P=10**10
def floor(a):return [x*P//N for x in a[1:]]
def ceil(a):return [up(x*P,N) for x in a[1:]]
ll,uu,rr=floor(l),ceil(u),floor(d)
fr=floor(free)
tri=ceil(plain)[:2]+ceil(raw)[2:5]+ceil(plain)[5:]+uu[-1:]
prices=[x-y for x,y in zip(fr,rr)]
top=sorted(prices,reverse=True)[:2]
two=sum(fr)-sum(top)
gap=16738492-sum(tri)
print(fr,prices,two,tri,gap)
assert gap>0 and two>16738492 and min(prices)>=0
print('units 1e-10',ll,sum(ll),uu,sum(uu),rr,sum(rr))
assert sum(uu)<16738492<sum(ll)
assert all(x<=y for x,y in zip(rr,uu))
doc=dict(model='Second-prime incidence relaxation, cap 4. Ordinary weight on every list through total length L including p. Independent beyond L. Neither half-level consistency nor arithmetic asserted.',
 mesh=H,scale=S,r_cells=J,z_cells=Z,buchstab=[w,W],K=K[1:],den=P,lower13=ll,upper14_last_is_tail=uu,red_lower14=rr,
 free_lower=fr,losses=prices,any_two_floor=rat(Q(two,P)),three_upper_excluding_short=tri,required_signed_short=rat(Q(gap,P)),floor13=rat(Q(sum(ll),P)),ceiling14=rat(Q(sum(uu),P)),target=rat(Q(16738492,P)))
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:path.write_text(json.dumps(doc,indent=1)+'\n')
assert doc==json.loads(path.read_text())
assert sum(rr if '--red' in sys.argv else ll)>16738492,'length 14 misses'
