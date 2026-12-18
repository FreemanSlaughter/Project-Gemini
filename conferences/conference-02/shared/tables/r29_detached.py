"""Connected positive triple region and critical ratio for 6*g4+g2.
Run the r29_detached_c5.py tables before this gate. See r29_detached.md.
"""
from fractions import Fraction as F
from pathlib import Path
from math import factorial,comb,prod
import runpy,sys,json
assert __debug__
base=Path(__file__).resolve()
def module(name):
    saved=sys.argv
    try:
        sys.argv=saved[:1]
        return runpy.run_path(str(base.with_name(name+'.py')))
    finally:sys.argv=saved
def read(name):return json.loads(base.with_name(name+'.json').read_text())
def frac(d):return F(d['num'],d['den'])
u=10**8
def up(x):return F(-((-x*u)//1),u)
def down(x):return -up(-x)
g=module('r29_triple_regions')
generate,lower,diff,value=(g[i] for i in ('generate','lower','derivative','evaluate'))
A=[19,-21,4,-2]
D2=[1,-1,0,0]
c=[6*i+j for i,j in zip(A,D2)]
assert c==[115,-127,24,-12] and sum(c)==0
P4=generate(A,34)[0]
P2=generate(D2,2)[0]
def mix(n):return {k:n*P4.get(k,0)+P2.get(k,0) for k in P4.keys()|P2.keys()}
P=mix(6)
if '--red' in sys.argv:P=mix(7)
signs=[]
for a,b in [(0,40),(40,55),(55,65),(65,75),(75,100),(100,250),(250,300),(300,415)]:
    poly=diff(P,0) if a==250 else P
    if a<250:poly={k:-v for k,v in P.items()}
    z=down(lower(poly,F(a,1000),F(b,1000),0,F(1,4)))
    assert z>0,('strip failed',a,b)
    signs.append(z)
# More g4, namely 7*g4+g2, retains the extra sign.
peak=value(mix(7),F(7,100),F(1,4))
print('7:1 diagonal',peak*u//1,flush=True)
assert peak>0
# Sharp birth of the three detached components over the full ray.
for poly in (P4,P2):
    for a,b in ((25,30),(30,32)):
        assert lower(diff(poly,0),F(a,100),F(b,100),0,F(1,4))>0
for poly in (P,P4):
    assert lower(diff(poly,1),F(4,100),F(1,10),0,F(1,4))>0
    assert lower({k:-v for k,v in diff(diff(poly,0),0).items()},F(4,100),F(1,10),0,F(1,4))>0
rlo=F(6221381888,10**9)
rhi=F(6221381889,10**9)
T=F(697344194696,10**13)
rad=F(1,10**6)
def at(poly,t=T):return value(poly,t,F(1,4))
assert F(4,100)<T-rad<T+rad<F(1,10)
Dlo=diff(mix(rlo),0)
assert at(Dlo,T-rad)>0>at(Dlo,T+rad)
top=at(mix(rlo))+abs(at(Dlo))*rad
bottom=at(mix(rhi))
assert top<=F(-140,10**12) and bottom>F(5,10**9)
m=module('r28_c5')
p,q,elem,idx,rat=(m[t] for t in ('pi0','pi1','elem','idx','rat'))
# Triangle replay from r28_triangle.py, with c above
N,D,L=256,32,2
S=10**10
T=[]
W=10**100
for j in range(2,D+1,2):
    f=F((-1)**(j//2)*sum(co*(2*i+1)**j for i,co in enumerate(c)),factorial(j)*comb(N,j)*(4*L)**j)
    l,h=sorted([f*p**j,f*q**j])
    T.append((l*W//1,-((-h*W)//1)))
def test(V):
    # The empty set and the three singletons
    terms=[(1,(2,2,2))]
    den={(0,0,0):1}
    for v in zip(*V):
        z=tuple(2-2*i for i in v)
        assert min(z)>=0 or max(z)<=0
        terms.append((1 if min(z)<0 else -1,tuple(map(abs,z))))
        new={}
        for k,d in den.items():
            for i,r in enumerate(v):
                a=k[:i]+(k[i]+1,)+k[i+1:]
                if r:new[a]=new.get(a,0)+r*d
        den=new
    req={}
    for a in idx(N,3):
        # z values only 0 and 2
        h=sum(max(t*l,t*u) for (l,u),t in zip(T,(
           sum(s*comb(sum(r for r,w in zip(a,z) if w),j)*2**j for s,z in terms)
           for j in range(2,D+1,2))))
        if h>0:req[a]=-((-h*S*8*N*(N-1)*(N-2))//(12*W))
    basis=idx(N-3,3)
    covers={a:[] for a in req}
    for i,b in enumerate(basis):
        for k,d in den.items():
            a=tuple(r+t for r,t in zip(b,k))
            if a in req:covers[a].append((i,d*prod(factorial(r)//factorial(t) for r,t in zip(a,b))))
    out=[0]*len(basis)
    for _ in range(8):
        inc=[-x for x in out]
        for a,v in covers.items():
            up=-((sum(d*out[i] for i,d in v)-req[a])//sum(d for _,d in v))
            for i,d in v:inc[i]=max(inc[i],up)
        out=[x+d for x,d in zip(out,inc)]
    assert min(out)>=0 and all(sum(d*out[i] for i,d in v)>=req[a] for a,v in covers.items())
    return F(sum(out),len(out)*S)
b=test([(1,1,0),(1,0,1),(0,1,1)])
g=test([(2,0,0),(1,1,0),(1,0,1)])
err=sum(abs(co)*(F(11,14)*(2*i+1))**(D+2) for i,co in enumerate(c))/(3*factorial(D-1))
ub=(b+3*g)/4+err
print('C3 upper, in 1e-8',-((-ub*10**8)//1))
c3=up(ub)
assert c3<=F(4161857051,u)
m=module('r28_signed')
m['c'][:]=c
s3,s5=[F(m['charge'](j)[0],u) for j in (1,2)]
s,t=m['s'],m['t']
assert s**2<2<t**2
assert sum(i*j for i,j in zip(c,[1,-1,-1,1]))==206
assert sum(i*j for i,j in zip(c,[1,3,-5,-7]))==-302
elo=down(151*m['p']/(2*t))
ehi=up(151*m['q']/(2*s))
s7=up(ehi-103*s-s3-s5)
print('E',elo,ehi,'signed',s3,s5,s7,flush=True)
m=module('r28_samples')
M,U,K=16,400,71
S=m['S']
weights=[abs(F(32*i,(4*i*i-1)*(4*i*i-9)))/m['P'] for i in range(1,2*U+1)]
w=[m['upper'](price*i/2) for i,price in enumerate(weights,1)]
prices={str(k):F(sum(i*j for i,j in zip(w,v,strict=True)),S*S) for k,v in m['generate'](M,U,K)}
assert sum(F(6)**i/factorial(i) for i in range(40))>U
assert 2*m['Q']+4/m['P']*7<16
omitted=up(2*F(16**K,factorial(K))/(1-F(16,K+1))*sum(weights))
mid=up(sum(prices.values()))
x=F(153,10000)
assert F(5,4*U)<=F(1,60) and x**500>F(5,4*U)**363
assert (1-F(1,16*U**2))*(1-F(9,16*U**2))*F(1001,1000)>1
far=up(F(1001,1000)/(4*s)*(1+F(1,4*U))**3*F(96,10)*x*(F(500,363)+F(36,25)))
b2=mid+omitted+far
b4=frac(read('r28_tight')['absolute_tail'])
assert b4==F(750893737,u)
B=6*b4+b2
def five(suffix,coeff):
    d=read('r29_detached_c5'+suffix)
    assert d['degree']==40 and d['c']==coeff
    return up(frac(d['upper']))
c5=five('',c)
C=c3+c5+(B+s7)/2
ratio=elo/C
print('B2',mid,omitted,far,b2,'C',C,'ratio',ratio,ratio*u//1,flush=True)
assert ratio>F(21307119,10**7)
if '--red-ratio' in sys.argv:assert ratio>F(22,10),'unsupported 2.2'
orig=five('_original',A)
C0=F(687074156,u)+orig+(b4+F(674578,10**6))/2
ratio0=F(27768018,10**6)/C0
floor=(elo-2*C)/(103*t)
assert frac(read('r28_triangle')['upper'])<F(687074156,u)
assert frac(read('r28_tight')['numerator'])==F(27768018,10**6)
assert 25*p/(2*t)>F(27768018,10**6)
assert ratio0>F(21375190,10**7)>ratio
assert floor>F(7063503,10**8)
data=dict(c=c,birth=[rat(rlo),rat(rhi)],tangent_check=[rat(-((-top*10**12)//1)/F(10**12)),rat((bottom*10**12//1)/F(10**12))],strip_lower=list(map(rat,signs)),peak7=rat(down(peak)),M=M,U=U,K=K,prices={k:rat(v) for k,v in prices.items()},
          bounds={k:rat(globals()[k]) for k in 'c3 c5 elo ehi s3 s5 s7 mid omitted far b2 b4 B C ratio floor orig C0 ratio0'.split()})
dst=base.with_suffix('.json')
if '--write' in sys.argv:dst.write_text(json.dumps(data,indent=1)+'\n')
assert data==read('r29_detached')
print('PASS',ratio*u//1,ratio0*u//1,floor*u//1)
