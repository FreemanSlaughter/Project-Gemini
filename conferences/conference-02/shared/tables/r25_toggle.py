"""Exact CB24 032 control. --generate writes the table. --red drops prime powers."""
from math import isqrt,prod
from fractions import Fraction as F
from functools import lru_cache
from array import array
from pathlib import Path
import json,sys
assert __debug__
D=10**17
def rat(x):
    x=F(x)
    return dict(num=x.numerator,den=x.denominator)
def box(a,b):
    assert a<=b
    return [rat(a),rat(b)]
def factors(n):
    a=[]
    p=2
    while p*p<=n:
        if n%p==0:
            a.append(p)
            while n%p==0:n//=p
        p+=1 if p==2 else 2
    return a+([n] if n>1 else [])
def kernel(n):
    """Odd strip vs direct divisor sum. Log of n is a distinct formal variable."""
    ps=factors(n)
    assert n%2==0 and n>2**15
    full=[0]*(1+len(ps))
    strip=full.copy()
    kept=[]
    for bits in range(1<<len(ps)):
        q=[p for i,p in enumerate(ps) if bits>>i&1]
        d=prod(q)
        if d**15>=n**7:continue
        s=(-1)**len(q)
        v=[-s]+[2*s*int(p in q and p**15>=n) for p in ps]
        full=[a+b for a,b in zip(full,v)]
        if d%2 and (2*d)**15>=n**7:
            assert (2*d)**15<=n**8
            kept.append(d)
            strip=[a+b for a,b in zip(strip,v)]
    assert full==strip
    return dict(n=n,primes=ps,strip=sorted(kept),coeff=full)
def logbase(a,b):
    u=F(a-b,a+b)
    assert 0<=u<=F(1,3)
    v=2*sum((u**i/i for i in range(1,43,2)),F(0))
    w=v+2*u**43/(43*(1-u*u))
    return int(v*D),int(w*D)+1
L,U=logbase(2,1)
@lru_cache(None)
def block(a):
    k=a.bit_length()-1
    l,u=logbase(a,1<<k)
    return l+k*L,u+k*U
def lg(n):
    # write n = a 2^k exp(2 atanh(x)), x < 1/2048
    k=max(0,n.bit_length()-11)
    a=n>>k
    l,h=block(a)
    b=a<<k
    r=n-b
    s=n+b
    assert 2048*r<s
    # omitted tail <= 2*x^5/(5*(1-x^2)) < 2/D
    z=2*D*r*(3*s*s+r*r)//(3*s**3)
    return l+k*L+z,h+k*U+z+3
assert 2*D<2*5*2048**3*(2048**2-1)
def point(r):
    n=r["n"]
    a=b=0
    for p,v in zip(r["primes"],r["coeff"][1:]):
        l,h=lg(p)
        a+=min(v*l,v*h)
        b+=max(v*l,v*h)
    l,h=lg(n)
    c=r["coeff"][0]
    return box(c+F(a,h if a>=0 else l),c+F(b,l if b>=0 else h))
def run():
    powers=[kernel((1<<j)+2) for j in range(16,27)]
    first=next(p for p in powers if any(p["coeff"]))
    assert first["n"]==2**26+2
    assert first["strip"]==[2761,4051] and first["coeff"]==[0,0,0,2,2,-2]
    assert 2761<4051
    if '--red' in sys.argv:
        assert not any(first["coeff"]), "shifted powers of two cannot be discarded"
    control=kernel(512*101)
    assert control["coeff"]==[1,0,-2] and control["strip"]==[101]
    Xs=[3180000,3190000,3200000,3300000,3350000,3400000]
    start,end=min(Xs)//4+1,max(Xs)//2
    # n = 2i. On the union 2 is the only unmarked prime.
    assert 2**15<2*start<=2*end<3**15
    size=end-start+1
    sq=bytearray(size)
    for p in range(2,isqrt(2*end)+1):
        if factors(p)!=[p]:continue
        step=2 if p==2 else p*p
        i=(-start)%step
        sq[i::step]=bytes([1])*len(range(i,size,step))
    # Independent integer contributions of each odd d and its double.
    c=array('i',[0])*size
    a=[0]*size
    b=[0]*size
    def first_index(d):
        lo,hi=start,end+1
        while lo<hi:
            i=(lo+hi)//2
            if (2*i)**7>d**15:hi=i
            else:lo=i+1
        return lo
    for d in range(1,isqrt(2*end)+1,2):
        if first_index(d)>end:break
        ps=factors(d)
        if prod(ps)!=d:continue
        mu=(-1)**len(ps)
        l,h=lg(d)
        for div,sign in ((d,mu),(2*d,-mu)):
            u,v=sorted((2*sign*l,2*sign*h))
            i=first_index(div)
            for k in range(i+(-i)%d-start,size,d):
                c[k]-=sign
                a[k]+=u
                b[k]+=v
    # Remove the symmetric interval error from opposite signs on shared multiples.
    for d in range(1,isqrt(2*end)+1,2):
        i=first_index(2*d)
        if i>end:break
        if prod(factors(d))!=d:continue
        l,h=lg(d)
        for k in range(i+(-i)%d-start,size,d):
            a[k]+=2*(h-l)
            b[k]-=2*(h-l)
    # Direct strip computation must agree in constants and both endpoints.
    for d in range(1,isqrt(2*end)+1,2):
        i=first_index(d)
        if i>end:break
        ps=factors(d)
        if prod(ps)!=d:continue
        mu=(-1)**len(ps)
        l,h=lg(d)
        u,v=sorted((2*mu*l,2*mu*h))
        for k in range(i+(-i)%d-start,first_index(2*d)-start,d):
            c[k]+=mu
            a[k]-=u
            b[k]-=v
    assert not any(c) and not any(a) and not any(b)
    # Recompute direct K totals using only the strip, on all n and on nonsquarefree n.
    for d in range(1,isqrt(2*end)+1,2):
        i=first_index(d)
        if i>end:break
        ps=factors(d)
        if prod(ps)!=d:continue
        mu=(-1)**len(ps)
        l,h=lg(d)
        u,v=sorted((2*mu*l,2*mu*h))
        for k in range(i+(-i)%d-start,first_index(2*d)-start,d):
            c[k]-=mu
            a[k]+=u
            b[k]+=v
    cuts={x//4 for x in Xs}|{x//2 for x in Xs}
    low=high=lostlo=losthi=0
    pref={start-1:(0,0,0,0)}
    for k in range(size):
        i=k+start
        if a[k] or b[k] or c[k]:
            l,h=lg(2*i)
            u=D*c[k]+D*a[k]//(h if a[k]>=0 else l)
            v=D*c[k]-((-D*b[k])//(l if b[k]>=0 else h))
            low+=u
            high+=v
            if sq[k]:
                lostlo+=u
                losthi+=v
        if i in cuts:pref[i]=(low,high,lostlo,losthi)
    rows=[]
    for x in Xs:
        only=[p for p in powers if x//2<p['n']<=x]
        assert len(only)==1 and only[0]['n']==2**21+2 and not any(only[0]['coeff'])
        l,h,u,v=[F(i-j,D) for i,j in zip(pref[x//2],pref[x//4])]
        assert h-l<F(1,10**9) and v-u<F(1,10**9)
        assert v<0 and l-v>0
        assert h<0 if x==3180000 else l>0
        # U_* = S X/(2 log X) so the singular series cancels here.
        delta=[2*t*w/(D*x) for t in (l,h) for w in lg(x)]
        rows.append(dict(X=x,even_K=box(l,h),nonsquarefree_K=box(u,v),squarefree_K=box(l-v,h-u),change_C=box(min(delta),max(delta))))
        print(x,float(l),float(u),float(min(delta)))
    return dict(tier="Exact rational enclosures",framework="CB24 032 forced lower cutoff from just below 2 to 2, not the asymptotic signed estimate",rows=rows,shifted_powers=powers,first_K=point(first),repeat=control,repeat_K=point(control))
doc=run()
path=Path(__file__).with_suffix('.json')
if '--generate' in sys.argv:path.write_text(json.dumps(doc,indent=2)+'\n')
assert doc==json.loads(path.read_text())
