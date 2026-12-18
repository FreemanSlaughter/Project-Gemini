"""Triangle adaptation of r28_c5.py. Run beside r28_c5.py."""
from pathlib import Path
import runpy,sys,json
from math import factorial,comb,prod
from fractions import Fraction as F
assert __debug__
base=Path(__file__).resolve()
m=runpy.run_path(str(base.with_name('r28_c5.py')))
p,q,c,elem,idx,rat=[m[t] for t in ['pi0','pi1','c','elem','idx','rat']]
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
assert ub<F(6916235,10**6)
if '--red' in sys.argv:assert ub<=F(64223,10000),'mean signed price fails as upper bound'
data=dict(balanced=rat(b),giant=rat(g),error=rat(err),upper=rat(ub))
path=base.with_suffix('.json')
if '--write' in sys.argv:path.write_text(json.dumps(data,indent=1)+'\n')
assert data==json.loads(path.read_text())
