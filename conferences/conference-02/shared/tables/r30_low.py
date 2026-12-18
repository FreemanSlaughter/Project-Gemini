"""Integer Bernstein low lengths via multi-affine recurrence. See r30_low.md."""
from fractions import Fraction as F
from math import comb, factorial as fac, prod
from pathlib import Path
from functools import lru_cache
import sys, json, runpy, hashlib
assert __debug__
path=Path(__file__).resolve()
def src(name):
    f=path.with_name(name+'.py')
    if not f.exists():f=path.parents[3]/'shared'/'tables'/f.name
    return str(f)
old=runpy.run_path(src('r28_c5'))
rat,idx,form,ceil=[old[key] for key in ('rat','idx','form','ceil')]
old['verify_cells']()
vectors={6:[885,-1000,279,-185,48,-27],8:[1000,-959,38,-14,-39,-26,14,-14]}
S=10**12
W=10**150
p=F(old['pi0']*10**40//1,10**40)
q=p+F(1,10**40)
assert p<old['pi0']<old['pi1']<q
def triangle(giant):
    V=[(2,0,0),(1,1,0),(1,0,1)] if giant else [(1,1,0),(1,0,1),(0,1,1)]
    den={(0,0,0):1}
    terms={(2,2,2):1}
    for col in zip(*V):
        z=tuple(2-2*i for i in col)
        terms[tuple(map(abs,z))]=1 if min(z)<0 else -1
        out={}
        for a,d in den.items():
            for i,w in enumerate(col):
                if w:
                    key=a[:i]+(a[i]+1,)+a[i+1:]
                    out[key]=out.get(key,0)+d*w
        den=out
    return 2,terms,den
def endpoints(c,N,d):
    # Intervals for degree-N Bernstein coefficients on [0,1].
    poly=[]
    for j in range(2,d+1,2):
        a=F((-1)**(j//2)*sum(v*(2*i+1)**j for i,v in enumerate(c)),4**j*fac(j)*comb(N,j))
        l,h=sorted((a*p**j,a*q**j))
        poly.append((l*W//1,ceil(h*W)))
    return [[sum(t[s]*comb(i,2*j+2) for j,t in enumerate(poly)) for i in range(N+1)] for s in range(2)]
def cell(k,N,ends,cellid):
    L,terms,den=triangle(cellid) if k==3 else form(old['cells'][cellid])
    # Encode the multi-index as base N+1 digits.  Addition has no carries up to degree N.
    units=[(N+1)**i for i in range(k)]
    def code(a):return sum(t*u for t,u in zip(a,units))
    alphas=idx(N,k)
    values=[0]*len(alphas)
    for z,m in terms.items():
        # A row contracts one interior vertex at a time. Remaining vertices are endpoints.
        bot,top=min(z),max(z)
        def step(v,t,l):
            off=l-1 if m>0 else 0
            return [(x*(l-t)+y*t+off)//l for x,y in zip(v,v[1:])]
        def restrict(v):
            # Cut first at top/L, then keep the right segment from bot/top.
            w=[]
            for _ in range(N+1):
                w.append(v[0])
                v=step(v,top,L)
            if not bot:return w
            y=[]
            for _ in range(N+1):
                y.append(w[-1])
                w=step(w,bot,top)
            return y[::-1]
        initial=restrict(ends[m>0])
        groups=sorted(set(z)-{bot,top})
        @lru_cache(None)
        def row(key):
            if not any(key):return initial
            i=next(i for i,t in enumerate(key) if t)
            v=row(key[:i]+(key[i]-1,)+key[i+1:])
            return step(v,groups[i]-bot,top-bot)
        groupidx=[[i for i,x in enumerate(z) if x==t] for t in groups+[top]]
        # Merge equal arguments with direct field additions.
        def part(ix):
            if len(ix)==0:return lambda a:0
            if len(ix)==1:return lambda a:a[ix[0]]
            return lambda a:sum(a[i] for i in ix)
        fs=list(map(part,groupidx))
        head=fs[:-1]
        b=fs[-1]

        for i,a in enumerate(alphas):
            key=tuple(f(a) for f in head)
            values[i]+=m*row(key)[b(a)]
        row.cache_clear()

    scale=L**k*prod(range(N-k+1,N+1))*S
    divisor=fac(k)*fac(k-1)*W
    basis=idx(N-k,k)
    rank={code(a):i for i,a in enumerate(basis)}
    factorials=[fac(i) for i in range(N+1)]
    sf=[prod(factorials[i] for i in a) for a in basis]
    shifts=[(code(g),w) for g,w in den.items()]
    cons=[]
    for a,h in zip(alphas,values):
        if h<=0:continue
        key=code(a)
        af=prod(factorials[i] for i in a)
        pairs=[(i,w*af//sf[i]) for shift,w in shifts if (i:=rank.get(key-shift)) is not None]
        # A vanishing coordinate on the supported face forces the alternating polynomial to vanish.
        if not pairs:
            if k==5 and any(all(not a[i] or not v[j] for i,v in enumerate(old['cells'][cellid])) for j in range(k)):continue
            exact=[0]*(N+1)
            for z,m in terms.items():
                e=[1]+[0]*N
                for t,count in zip(z,a):
                    for _ in range(count):
                        e=[1]+[y+t*x for x,y in zip(e,e[1:])]
                exact=[x+m*y for x,y in zip(exact,e)]
            assert not any(exact[2::2])
            continue
        cons.append((pairs,sum(w for _,w in pairs),-((-h*scale)//divisor)))
    out=[0]*len(basis)
    for _ in range(8):
        inc=[-x for x in out]
        for v,d,h in cons:
            t=-((sum(w*out[i] for i,w in v)-h)//d)
            for i,w in v:
                if t>inc[i]:inc[i]=t
        out=[x+y for x,y in zip(out,inc)]
    assert min(out)>=0 and all(sum(w*out[i] for i,w in v)>=h for v,d,h in cons)
    return F(sum(out),S*len(out)),hashlib.sha256(str(out).encode()).hexdigest()
def giant(k,N,ends):
    # All smaller barycentric counts must be positive by exact cancellation.
    # At fixed first count b, integrate 1/(1+y_0) under Beta(b+1,N-b).
    total=0
    profile=[]
    for b in range(N-k+2):
        r=F(1)
        multiplier=F()
        for j in range(36):
            multiplier+=r/2
            r*=F(N-b+j,2*(N+1+j))
        multiplier+=r
        val=0
        def walk(left,depth,last,prefix):
            nonlocal val
            if depth==1:
                if left<last:return
                a=prefix+(left,)
                count=fac(k-1)//prod(fac(a.count(t)) for t in set(a))
                masks=[(N,1)]
                for t in a:masks+=[(x-t,-s) for x,s in masks]
                h=sum(s*ends[s>0][x] for x,s in masks)
                if h>0:val+=count*ceil(F(h,prod(a)))
                return
            for t in range(last,left//depth+1):walk(left-t,depth-1,t,prefix+(t,))
        walk(N-b,k-1,1,())
        profile.append(ceil(multiplier*val))
        total+=profile[-1]
    return F(total*2**k,fac(k)*W),hashlib.sha256(str(profile).encode()).hexdigest()
def price(c,k,N,d):
    assert sum(c)==0 and N>=d>=k and d%2==0
    ends=endpoints(c,N,d)
    bound=F(0)
    rows=[]
    for i,w in enumerate([1,3] if k==3 else old['weights']):
        if i==(1 if k==3 else 6):
            g=N if k==3 else 80
            value,digest=giant(k,g,endpoints(c,g,d))
        else:value,digest=cell(k,N,ends,i)
        value*=F(w,4 if k==3 else 96)
        rows.append(dict(cost=rat(value),sha=digest))
        print(len(c),k,i,ceil(value*10**8),flush=True)
        bound+=value
    err=F(2**(k-1),fac(k)*fac(k-1))*sum(abs(v)*(F(11,14)*(2*i+1))**(d+2) for i,v in enumerate(c))/fac(d+2-k)
    return dict(k=k,N=N,d=d,rows=rows,error=rat(err),upper=rat(F(ceil((bound+err)*10**8),10**8)))

from math import isqrt
@lru_cache(None)
def moments(j,nmax):
    a=b=c=u=v=F()
    for n in range(nmax):
        w=F(1,j+n)
        a+=w
        b+=w*w
        c+=w**3
        u+=w*a/2**(j+n)
        v+=w*(a**3+3*a*b+2*c)/2**(j+n)
    return u,v
def mul(x,y):
    z=[a*b for a in x for b in y]
    return min(z),max(z)
def signed(c):
    K,N=84,160
    root=F(isqrt(2*10**80),10**40)
    r=root+F(1,10**40)
    cos=[1,1,-1,-1,-1,-1,1,1]
    def coeff(j):
        a=F(sum(co*(2*i+1)**j*cos[(2*i+1-2*j)%8] for i,co in enumerate(c)),2**(j+1)*fac(j))
        return mul((root*p**j,r*q**j),(a,a))
    e0=-F(sum(co*(2*i+1)*cos[(2*i-1)%8] for i,co in enumerate(c)),8)
    assert e0>0
    E=[e0*root*p,e0*r*q]
    U=sum(abs(co)*(F(11,7)*(2*i+1))**(K+1) for i,co in enumerate(c))/(2**K*fac(K+1))
    result={}
    def interval(l,h):return [rat(F(l*10**8//1,10**8)),rat(F(ceil(h*10**8),10**8))]
    result['E']=interval(*E)
    result['G']=interval(*coeff(0))
    for m in [1,2]:
        z=F((-1)**m,fac(2*m+1))
        lo,hi=mul(coeff(0),mul((z,z),(p**(2*m),q**(2*m))))
        norm=0
        for j in range(1,K+1):
            u,v=moments(j,N)
            l,h=coeff(j)
            norm+=max(abs(l),abs(h))
            term=(-u,-u) if m==1 else ((p*p*u-v)/6,(q*q*u-v)/6)
            low,up=mul((l,h),term)
            lo+=low
            hi+=up
        assert F(N+2,N+1)**3/2<F(2,3)
        err=3*U+9*norm*(N+1)**3/2**N
        result[str(2*m+1)]=interval(lo-err,hi+err)
    return result

def val(x):return F(x['num'],x['den'])
def assemble(c,C3,C5,s):
    lo,hi=map(val,s['E'])
    S=hi-sum(val(s[j][0]) for j in ('G','3','5'))
    L=val(C3['upper'])+val(C5['upper'])+S/2
    print('J',len(c),'E,S,L,room-at-two in 1e-8',*[x*10**8//1 for x in (lo,S,L,lo-2*L)],flush=True)
    assert lo>2*L
    return dict(c=c,C3=C3,C5=C5,signed=s,S7=rat(S),L=rat(L),room=rat(lo-2*L))
def certify(c,n):
    return assemble(c,price(c,3,256,max(n,32)),price(c,5,n,n),signed(c))
if __name__=='__main__':
    cert={}
    for j,n in [(4,24),(6,36),(8,44)]:
        c=[19,-21,4,-2] if j==4 else vectors[j]
        cert[str(j)]=certify(c,n)
        if '--red' in sys.argv:assert val(cert[str(j)]['C5']['upper'])<2,'C5 exceeds two at J=4'
    dest=path.with_suffix('.json')
    if '--write' in sys.argv:dest.write_text(json.dumps(cert,indent=1)+'\n')
    assert json.loads(dest.read_text())==cert
    print('PASS')
