"""Prime or three distinct factors within 56. Exact rational lower bounds."""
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
def transform(k,d):
    prev={():1}
    rows=[]
    for i in range(d+1):
        cur={}
        T=[defaultdict(int) for _ in range(i+1)]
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
k=14
H=[0, 6, 8, 14, 20, 24, 26, 30, 36, 38, 44, 48, 50, 54, 56]
v=[-31607664971662445356341511, 1411549067906755946233556839, -18450737856246559656456025292, 110787263715440830940582411695, -369347166467728809824177454971, 754950720877313571307654980342, -1000000000000000000000000000000, 883383195364456448471709012244, -524635701718961070051639114838, 206740643322409599035625741722, -51798016595738103941080308350, 7465042976963120934813588012, -470927993257381365488595494]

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

def verify(exponent):
    h,j0=2800,20
    assert h%28==0 and len(H)==k+1 and sorted(set(H))==H and H[0]==0 and H[-1]==56
    for q in range(2,k+2): assert len({x%q for x in H})<q
    M,p=krylov()
    n=h//7
    D=10**16
    a=[0]+[10000*(1400-i)**exponent//1400**exponent for i in range(1,n+1)]
    assert min(a)>=0
    R=[(h//4-i)*10000-1 for i in range(n+1)]
    V=sum(x*x for x in a)
    T=M*Q(sum(x*x*y for x,y in zip(a,R)),V*h*10000)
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
                rayleigh=M,energy=Q(V,h),max_radius=Q(R[1],h*10000),support=Q(R[1]+10000,h*10000))

def run():
    green=verify(9)
    red=verify(8)
    assert green['gap']>0>red['gap']
    assert green['support']<Q(1,4)
    values={s+k:dict(num=str(x.numerator),den=str(x.denominator))
            for s,out in [('green_',green),('red_',red)] for k,x in out.items()}
    return dict(tier='Exact integer and rational calculation',framework='Paper 03, Selberg weight with 400 different radii',
        shifts=H,k=k,coeff=v,mesh=2800,upper_bin=400,lower_bin=20,rough_den=140,green_exponent=9,red_exponent=8,
        note='T+A+B+C-1. Red fails this lower bound only. Prime or squarefree triple at a fixed forward distance <=56.',
        rationals=values)

if __name__=='__main__':
    import sys
    data=run()
    if len(sys.argv)>1:
        Path(sys.argv[1]).write_text(json.dumps(data,indent=2)+'\n')
