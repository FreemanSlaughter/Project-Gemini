"""Prime or three distinct factors within 48. Exact rational lower bounds."""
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
def transform(k,d,project=False):
    prev={():1}
    rows=[]
    for i in range(d+1):
        cur={}
        T=[defaultdict(int) for _ in range(i+1+int(project))]
        for a in range(i+1):
            for p in parts(i-a,i-a):
                if len(p)>k: continue
                cnt=Counter(p)
                cnt[0]=k-len(p)
                val=int(i==0)
                for c,freq in cnt.items():
                    if not freq or a+c==0:continue
                    rest=p if not c else p[:p.index(c)]+p[p.index(c)+1:]
                    val+=freq*(prev[rest]+sum(prev[tuple(sorted(rest+(z,),reverse=True))] for z in range(1,a+c)))
                cur[p]=val
                if project:
                    for c,r in cnt.items():
                        if not r: continue
                        rest=p if not c else p[:p.index(c)]+p[p.index(c)+1:]
                        t=val*orbit(k-1,rest)
                        for l,w in sub(rest).items():
                            T[a+c+1][l]+=w*t
                else:
                    tot=val*orbit(k,p)
                    for l,w in sub(p).items():
                        T[a][l]+=w*tot
        prev=cur
        rows.append(T)
    return rows
def matrix(k,d):
    T=transform(k,d)
    # D[i][j][r] integral with r-fold slack derivative of left.
    D=[]
    for i in range(d+1):
        row=[]
        for j in range(d+1):
            ss=[0]*(i+1)
            for a,U in enumerate(T[i]):
                for b,V in enumerate(T[j]):
                    dot=sum(v*(V.get(l,0)//orbit(k,l)) for l,v in U.items()) if len(U)<len(V) else sum(v*(U.get(l,0)//orbit(k,l)) for l,v in V.items())
                    for r in range(a+1):
                        ss[r]+=dot*comb(a-r+b,b)
            row.append(ss)
        D.append(row)
    return D
def overlap(k,v,D):
    d=len(v)-1
    F=fac(k+2*d)
    poly=[0]*(d+1)
    for i,x in enumerate(v):
        for j,y in enumerate(v):
            for r,z in enumerate(D[i][j]):
                w=F//(fac(k+i+j-r)*fac(r))*x*y*z
                for m in range(r+1):
                    poly[i-r+m]+=w*comb(r,m)*(-1)**m
    return poly
def projected(k,v):
    d=len(v)-1
    T=transform(k,d,True)
    K=k+2*d+1
    S=[0]*(K+1)
    for i,x in enumerate(v):
        for j,y in enumerate(v[:i+1]):
            n=k+i+j+1
            V=fac(K)//fac(n)*x*y*k*(1+(i!=j))
            for a,U in enumerate(T[i]):
                for b,W in enumerate(T[j]):
                    if not U or not W:continue
                    dot=sum(u*(W.get(l,0)//orbit(k-1,l)) for l,u in U.items())
                    z=dot*comb(a+b,b)*V
                    # survival 1-I_{1-s}(a+b+1,n-a-b) in 1-s
                    S[0]+=z
                    for l in range(a+b+1,n+1):
                        S[l]-=z*comb(n,l)*comb(l-1,a+b)*(-1)**(l-a-b-1)
    return S
k=12
H=[0, 2, 12, 14, 18, 20, 24, 30, 32, 38, 42, 44, 48]
v=[-18701480827900443846248867, 971564819841132321658557219, -14623711138452014050745340389, 97844379899399807738490256091, -346956337361458779087634192796, 735943923631886263604965852416, -1000000000000000000000000000000, 902061336204242542389458408255, -546544004853547882017781218633, 219918637505056410598472083952, -56360095732969348955952052068, 8325265282629212743406315159, -539410117489092173568280209]
knots=[10000, 9856, 9156, 8171, 7191, 6319, 5543, 4852, 4238, 3691, 3204, 2772, 2387, 2046, 1744, 1477, 1241, 1034, 853, 694, 557]
def krylov():
    d=len(v)-1
    D=matrix(k,d+1)
    m=[Q(D[i//2][(i+1)//2][0],fac(k+i)) for i in range(2*d+2)]
    for i,row in enumerate(D):
        for j,z in enumerate(row):
            if i+j<len(m): assert m[i+j]==Q(z[0],fac(k+i+j))
    I,J=[sum(x*y*m[i+j+l] for i,x in enumerate(v) for j,y in enumerate(v)) for l in (0,1)]
    p=overlap(k,v,D)
    assert I>0 and sum(p)==I*fac(k+2*d)
    return J/I,p

def loglo(x):
    z=(x-1)/(x+1)
    assert 0<=z<1
    return 2*sum(z**j/j for j in range(1,121,2))

def mass3():
    # Integral of log(v-2)/(v-1) from 3 to 7. Upper tails at 1/2 and 1/3.
    l2=loglo(Q(2))+Q(1,3**120)
    return 1+(loglo(Q(6))**2-l2**2)/2+sum((Q(1,6**i)-Q(1,2**i))/i**2 for i in range(1,65))-Q(1,2**64)


def height(i):
    b,r=divmod(i-1,20)
    return (19-r)*knots[b]+(1+r)*knots[b+1]

def prime_term(a,R,Y,p,M):
    # Project one slot. Tail at slack ratio z=(R-Y)/R.
    coeff=projected(k,v)
    scale=sum(p)*(k+2*(len(v)-1)+1)
    assert Q(coeff[0],scale)==M
    T=Q(0)
    for i in range(1,len(a)):
        z=Q(R[i]-Y[i],R[i])
        assert 0<z<1
        value=0
        for c in reversed(coeff):
            value=value*z+c
        assert 0<value<=coeff[0]
        # Round normalized projected moment down to 14 decimal places.
        T+=R[i]*a[i]**2*((value*10**14)//scale)
    return T/(scaleR*sum(x*x for x in a)*10**14)

scaleR=2800*10000
def verify(j0):
    h=2800
    assert len(H)==k+1 and sorted(set(H))==H and H[0]==0 and H[-1]==48
    for q in range(2,k+2): assert len({x%q for x in H})<q
    M,p=krylov()
    n=h//7
    D=10**16
    a=[0]+[height(i) for i in range(1,n+1)]
    assert min(a)>=0
    R=[(700-max(0,i-50))*10000-1 for i in range(n+1)]
    Y=[(650-i)*10000-1 for i in range(n+1)]
    full=max(R[i]+i*10000 for i in range(1,n+1))
    test=max(Y[i]+i*10000 for i in range(1,n+1))
    assert 2*max(R)<scaleR//2 and full+test<scaleR//2 and 2*full<scaleR
    V=sum(x*x for x in a)
    T=prime_term(a,R,Y,p,M)
    # Prefix dot products scaled by D, rounding each overlap down.
    table=[[0]*(n+1) for i in range(n+1)]
    for i in range(1,n+1):
        for j in range(1,i+1):
            u,w=R[i],R[j]
            z=sum(c*u**l*w**(len(p)-1-l) for l,c in enumerate(p))
            o=D*z*u**(k//2)//(sum(p)*w**(len(p)-1+k//2))
            assert 0<o<=D
            table[i][j]=table[j][i]=table[i][j-1]+table[i-1][j]-table[i-1][j-1]+o*a[i]*a[j]
    A=mass3()*Q(table[n][n],D*h*V)
    B=C=0
    for i in range(j0,n):
        L=loglo(Q(h-i-1,n)-1)
        u=2*i+1
        s=table[i][i]+2*table[i][i+1]+table[i+1][i+1]
        B+=(L*s//(u*(2*h-u)*V))
        for j in range(j0,n):
            w=2*j+1
            # Six times the mean second difference on a unit grid square
            terms=[(i,3),(i+1,3),(j,3),(j+1,3),(min(n,i+j),-1),
                   (min(n,i+j+1),-4),(min(n,i+j+2),-1)]
            sq=sum(c*b*table[l][r] for l,c in terms for r,b in terms)
            sq=max(0,sq-18**2*sum(a)**2)
            C+=sq//(18*u*w*(h-i-j-1)*V)
    B,C=Q(B,D),Q(C,D)
    scores=[T,A,B,C]
    print('M',float(M),'scores',list(map(float,scores)),'gap',float(sum(scores)-1))
    rounded=[Q(x*10**7//1,10**7) for x in scores]
    return dict(T=rounded[0],A=rounded[1],B=rounded[2],C=rounded[3],gap=sum(rounded)-1,

                rayleigh=M,energy=Q(V,h),full=Q(full,scaleR),test=Q(test,scaleR),maxR=Q(max(R),scaleR))

def run():
    green=verify(25)
    red=verify(28)
    assert green['gap']>0>red['gap']
    values={s+k:dict(num=str(x.numerator),den=str(x.denominator))
            for s,out in [('green_',green),('red_',red)] for k,x in out.items()}
    return dict(tier='Exact integer and rational calculation',framework='Paper 03, enlarged support with restricted projections',
        shifts=H,k=k,coeff=v,knots=knots,mesh=2800,upper_bin=400,lower_bin=25,rough_den=112,red_lower_bin=28,
        note='T+A+B+C-1. Red cutoff 1/100 fails this lower bound only. Prime or squarefree triple at fixed forward distance <=48.',
        rationals=values)
if __name__=='__main__':
    import sys
    data=run()
    if len(sys.argv)>1:
        Path(sys.argv[1]).write_text(json.dumps(data,indent=2)+'\n')
