"""Prime or three distinct factors on the one-fifth mesh. Exact rational lower bounds."""
from fractions import Fraction as Q
from functools import lru_cache
from collections import Counter,defaultdict
from math import factorial as fac,comb,prod
import json
from pathlib import Path
@lru_cache(None)
def parts(n,b):
    if n==0:return [()]
    return [(i,)+q for i in range(1,min(n,b)+1) for q in parts(n-i,i)]
def orbit(k,p):
    return fac(k)//fac(k-len(p))//prod(fac(c) for c in Counter(p).values())
@lru_cache(None)
def sub(p):
    if not p:return {():1}
    out=defaultdict(int)
    for l,v in sub(p[1:]).items():
        for j in range(p[0]+1):
            key=tuple(sorted(l+(j,),reverse=True)) if j else l
            out[key]+=v*comb(p[0],j)
    return out
def loglo(x):
    z=(x-1)/(x+1)
    assert 0<=z<1
    return 2*sum(z**j/j for j in range(1,121,2))

def mass3():
    # Integral of log(v-2)/(v-1) from 3 to 5. Upper tails at 1/2 and 1/3.
    l2=loglo(Q(2))+Q(1,3**120)
    return 1+(loglo(Q(4))**2-l2**2)/2+sum((Q(1,4**i)-Q(1,2**i))/i**2 for i in range(1,65))-Q(1,2**64)


from math import isqrt
def forms(k,d,knots):
    basis=[(i-s,p) for i in range(d+1) for s in range(i+1) for p in parts(s,s) if not p or (p[-1]>=2 and len(p)<=k)]
    n=len(basis)
    def pj(a,p):
        cnt=Counter(p)
        if len(p)<k:cnt[0]=1
        for c in cnt:
            rest=p if not c else p[:p.index(c)]+p[p.index(c)+1:]
            yield a+c+1,rest
    @lru_cache(None)
    def dot(t,p,q):
        return orbit(t,p)*sum(v*sub(q).get(l,0)*orbit(t,q)//orbit(t,l) for l,v in sub(p).items())
    # orbit division must be exact on second argument including sub weight

    assert all(len(row)==n for row in knots)
    def compress(M):
        # Contract columns and rows against the knot vectors.
        out=[[[0]*len(M) for _ in knots] for _ in knots]
        for l,A in enumerate(M):
            rows=[[(i,x) for i,x in enumerate(row) if x] for row in A]
            for i,ki in enumerate(knots):
                mid=[sum(ki[r]*x for r,x in row) for row in rows]
                for j,kj in enumerate(knots):
                    out[j][i][l]=sum(x*y for x,y in zip(kj,mid))
        return out
    def tensor(m):return [[[0]*n for _ in range(n)] for _ in range(m)]
    P=tensor(k+2*d+2)
    O=tensor(d+1)
    f=fac(k+2*d+1)
    for u,(a,p) in enumerate(basis):
        i=a+sum(p)
        for v,(b,q) in enumerate(basis):
            j=b+sum(q)
            for l in range(a+1):
                z=dot(k,p,q)*comb(a-l+b,b)*(f//(fac(k+i+j-l)*fac(l)))
                for r in range(i-l+1):
                    O[l+r][u][v]+=z*comb(i-l,r)*(-1)**r
            m=k+i+j+1
            for aa,pp in pj(a,p):
                for bb,qq in pj(b,q):
                    A=aa+bb
                    z=dot(k-1,pp,qq)*comb(A,aa)*k*(f//fac(m))
                    P[0][u][v]+=z
                    for l in range(A+1,m+1):
                        P[l][u][v]-=z*comb(m,l)*comb(l-1,A)*(-1)**(l-A-1)
    return compress(P),compress(O)

D=10**24
def prepare(knots,k,H,h,d,ep):
    n=h//5
    scale=h*10000
    step=n//(len(knots)-1)
    assert h%20==0 and len(H)==k+1 and sorted(set(H))==H and H[0]==0
    assert all(x%2==0 for x in H)
    for q in range(2,k+2): assert len({x%q for x in H})<q
    assert 0<ep<h//20 and step>=1 and step*(len(knots)-1)==n
    P,O=forms(k,d,knots)
    def interp(M,i,j):
        a,b=divmod(i-1,step)
        c,e=divmod(j-1,step)
        return [(step-b)*((step-e)*u+e*v)+b*((step-e)*w+e*x)
                for u,v,w,x in zip(M[a][c],M[a][c+1],M[a+1][c],M[a+1][c+1])]
    R=[(h//4-max(0,i-ep))*10000-1 for i in range(n+1)]
    Y=[(h//4-i-ep)*10000-1 for i in range(n+1)]
    full=max(R[i]+i*10000 for i in range(1,n+1))
    test=max(Y[i]+i*10000 for i in range(1,n+1))
    assert 2*max(R)<scale//2 and full+test<scale//2 and 2*full<scale
    bins=range(1,n+1)
    V=sum(interp(O,i,i)[0] for i in bins)
    assert V>0
    T=0
    for i in bins:
        z=Q(R[i]-Y[i],R[i])
        assert 0<z<1
        val=0
        for c in reversed(interp(P,i,i)):val=val*z+c
        assert val>0
        T+=(val*R[i]*D)//(V*scale)
    table=[[0]*(n+1) for _ in range(n+1)]
    for i in bins:
        for j in range(1,i+1):
            u,w=R[i],R[j]
            # Larger radius on the left. Evaluate in 1-u/w.
            z=0
            power=1
            for c in reversed(interp(O,j,i)):
                z=z*(w-u)+c*power
                power*=w
            assert z>0
            o=isqrt((D*z)**2*u**k//(V**2*w**(2*d+k)))
            table[i][j]=table[j][i]=table[i][j-1]+table[i-1][j]-table[i-1][j-1]+o
    return Q(T,D),table,dict(full=Q(full,scale),test=Q(test,scale),maxR=Q(max(R),scale))

def verify(T,table,j0,h):
    n=h//5
    A=mass3()*Q(table[n][n],D*h)
    B=C=0
    for i in range(j0,n):
        L=loglo(Q(h-i-1,n)-1)
        u=2*i+1
        s=table[i][i]+2*table[i][i+1]+table[i+1][i+1]
        B+=L*s//(u*(2*h-u))
        for j in range(j0,n):
            w=2*j+1
            terms=[(i,3),(i+1,3),(j,3),(j+1,3),(min(n,i+j),-1),
                   (min(n,i+j+1),-4),(min(n,i+j+2),-1)]
            sq=sum(c*b*table[l][r] for l,c in terms for r,b in terms)
            sq=max(0,sq-18**2*n**2)
            C+=sq//(18*u*w*(h-i-j-1))
    rounded=[Q(x*10**7//1,10**7) for x in [T,A,Q(B,D),Q(C,D)]]
    print(j0,[int(x*10**7) for x in rounded],int((sum(rounded)-1)*10**7))
    return dict(T=rounded[0],A=rounded[1],B=rounded[2],C=rounded[3],gap=sum(rounded)-1)

def run(row):
    k,h,d,ep,t,jred=(row[key] for key in ['k','mesh','degree','extension','rough_den','red_bin'])
    H=row['shifts']
    assert all(type(x) is int for x in [k,h,d,ep,t,jred]+H)
    assert h%t==0 and 0<h//t<jred<h//5
    knots=[list(map(int,r)) for r in row['knots']]
    T,table,limits=prepare(knots,k,H,h,d,ep)
    green=verify(T,table,h//t,h)
    red=verify(T,table,jred,h)
    assert green['gap']>0>red['gap']
    values={s+k:dict(num=str(x.numerator),den=str(x.denominator))
            for s,out in [('',limits),('green_',green),('red_',red)] for k,x in out.items()}
    return dict(k=k,shifts=H,mesh=h,degree=d,extension=ep,rough_den=t,red_bin=jred,
                knots=[list(map(str,r)) for r in knots],rationals=values)
if __name__=='__main__':
    import sys
    assert __debug__
    data=json.loads(Path(sys.argv[1]).read_text())
    result=dict(tier='Exact integer and rational calculation',framework='Paper 03, interval-specific symmetric polynomials with upper cutoff 1/5',
        note='Each row gives a fixed even forward shift at most the final entry in shifts. Green cutoff 1/rough_den, red cutoff red_bin/mesh. The second fails this bound only.',
        rows=[run(row) for row in data['rows']])
    if len(sys.argv)==3:Path(sys.argv[2]).write_text(json.dumps(result,indent=2)+'\n')
    else:assert result==data
