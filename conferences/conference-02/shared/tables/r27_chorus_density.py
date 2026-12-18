"""Upper envelopes of pair densities on five ordered simplices, CB26 030. numpy integer arrays."""
from r24_middle import *
from math import isqrt
from pathlib import Path
import sys,json
assert __debug__
root=Path(__file__).resolve().parent
if not (root/'cb26_routes.json').exists():root=root.parents[2]/'shared/tables'
routes=json.loads((root/'cb26_routes.json').read_text())['solved']
assert sorted(row['cell'] for row in routes)==[1,4,5,10,11]
V6=[V for V,F,g in shapes(6,15)]
def coefficients(row):
    i=row['cell']
    T=list(map(set,row['high_triples']))
    P=list(combinations(range(6),2))
    w={p:Q(a['num'],a['den']) for p,a in zip(P,row['weights'])}
    if i==10:w={p:Q(7,16) if p[1]==5 else Q(1,8) for p in P}
    assert all(sum(w[p] for p in P if set(p)<=t)==1 for t in T)
    for a,b in P:
        c=1-sum(w[p] for p in P if a not in p and b not in p)
        if c:yield (a,),(b,),c
    for p in P:
        for j in range(6):
            if j not in p and set(p)|{j} not in T and w[p]:yield p,(j,),-w[p]
def sqrtup(x):return Q(isqrt(x.numerator*10**24//x.denominator)+1,10**12)
def vertices(i):
    V=V6[i]
    assert len(V)==6
    return [[Q(a,sum(v)) for a in v] for v in V],Q(det(V),prod(map(sum,V))*120)

from math import lcm
import numpy as np
from functools import reduce
S=10**7
C=10**5
F=10**13
def up(a,b):return (a+b-1)//b
def grid(X,a,b,m):
    pts=[(15*sum(x[i] for i in a),15*sum(x[i] for i in b)) for x in X]
    M=lcm(*(t.denominator for p in pts for t in p))
    V=[(int(y*M),int(z*M)) for y,z in pts]
    assert M<=30 and 8<=m<=256 and all(0<x<7*M and 0<z<7*M and x+z<=7*M for x,z in V)
    I,J=np.mgrid[tuple(slice(min(x)*m//M,up(max(x)*m,M)) for x in zip(*V))]
    return M,V,I.flatten().astype(np.int64),J.flatten().astype(np.int64)
def project(X,a,b,m,w,h):
    M,V,I,J=grid(X,a,b,m)
    assert all(0<=x<=C for x in w+h)
    tri={}
    for t in combinations(range(6),3):
        (r,s),(p,q),(l,k)=[V[i] for i in t]
        det=(p-r)*(k-s)-(l-r)*(q-s)
        if not det:continue
        sign=1 if det>0 else -1
        det=abs(det)
        beta=[]
        for i in range(3):
            p,q=V[t[i-2]];l,k=V[t[i-1]]
            A=(q-k)*sign;B=(l-p)*sign
            val=A*(M*I-p*m)+B*(M*J-q*m)+M*(max(0,A)+max(0,B))
            beta.append(np.maximum(up(C*val,m*det),0))
        tri[t]=(det,beta,reduce(np.logical_and,[x>0 for x in beta]))
# All nonsingular 3-column minors give P <= S*M^2.
    out={}
    zero=np.zeros_like(I)
    for n in range(3,7):
        for Y in combinations(range(6),n):
            # use largest compatible triangle on each square
            T=[t for t in combinations(Y,3) if t in tri]
            if not T:continue
            if n==3:
                det,beta,ok=tri[Y]
                P=ok.astype(np.int64)*up(S*M*M,det)
                W=np.minimum(max(w[i] for i in Y),up(sum(w[i]*v for i,v in zip(Y,beta)),C))
                H=np.minimum(max(h[i] for i in Y),up(sum(h[i]*v for i,v in zip(Y,beta)),C))
                U=up(P*W,C);Vh=up(P*H,C)
                out[Y]=(P,U,Vh,up(U*H,C))
                continue
            sums=[zero.copy() for i in range(4)]
            W=zero.copy();H=zero.copy()
            free=np.ones_like(I,dtype=bool)
            for t in sorted(T,key=lambda t:-tri[t][0]):
                det,beta,ok=tri[t]
                mask=ok&free
                if not np.any(mask):continue
                free[mask]=False
                for i,v in zip(t,beta):
                    d=v[mask]
                    assert d.max()<=C*200
                    W[mask]+=w[i]*d
                    H[mask]+=h[i]*d
                    child=out.get(tuple(j for j in Y if j!=i))
                    if child is None:continue
                    for j in range(4):sums[j][mask]+=child[j][mask]*d
            W=up(W,C);H=up(H,C)
            P=up(sums[0],C*(n-3))
            P=np.minimum(P,up(S*M*M,max(tri[t][0] for t in T)*factorial(n-3)))
            U=np.minimum(P,up(sums[1]+W*P,C*(n-2)))
            Vh=np.minimum(P,up(sums[2]+H*P,C*(n-2)))
            Qw=np.minimum(P,up(sums[3]+H*U+W*Vh,C*(n-1)))
            out[Y]=(P,U,Vh,Qw)
    return I,J,out[tuple(range(6))][-1]
def solve(m):
    count=0
    A=np.zeros((2,7*m,7*m),dtype=np.int64)
    for row in routes:
        cell=row['cell'];X,vol=vertices(cell)
        def W(x):
            return -sum((-1)**j*(2*sum(x[i] for i in J)-1) for j in range(7) for J in combinations(range(6),j) if sum(x[i] for i in J)<Q(1,2))
        assert all(0<=W(x)<=2 for x in X)
        for j in range(7):
            for T in combinations(range(6),j):
                shares=[15*sum(x[i] for i in T) for x in X]
                assert max(shares)<=7 or min(shares)>=8
        w=[ceil(C*W(x)/2) for x in X]
        h=[ceil(C/prod(x)/110000) for x in X]
        for a,b,c in coefficients(row):
            count+=1
            I,J,Z=project(X,a,b,m,w,h)
            factor=abs(c)*vol*120*2*110000*F/S
            # exact rational product; avoid machine overflow
            vals=np.array([up(int(z)*factor.numerator,factor.denominator) for z in Z],dtype=np.int64)
            assert vals.max()<F and (I<7*m).all() and (J<7*m).all()
            A[int(c>0),I,J]+=vals
        print('cell',cell,flush=True)
    assert count==164
    assert A.max()<200*F and A.min()>=0
    P=(A+A.transpose(0,2,1)).max(axis=0)
    total=0
    for i,j in zip(*np.nonzero(P)):
        total+=int(P[i,j])**2*(int(i)+1)*(int(j)+1)*(15*m-int(i)-int(j))
    sq=Q(total,30*m**5*F**2)
    return dict(mesh=m,terms=count,squared=rat(sq),bound=rat(sqrtup(sq))),sqrtup(sq)
if __name__=='__main__':
    red='--red' in sys.argv
    coarse,x=solve(8)
    if red:assert x<Q(1,50),'mesh 1/8 misses even .020'
    fine,y=solve(256)
    assert y<Q(2778,10**6)<Q(1,50)<x
    data=dict(scope="Continuum fitted pair functional only. CB26 030 on five six-part cells. One common pair norm. No bound for that norm or other errors.",scales=[C,S,F],fine=fine,coarse=coarse)
    dest=Path(__file__).with_suffix('.json')
    if '--generate' in sys.argv:dest.write_text(json.dumps(data,indent=1)+'\n')
    assert data==json.loads(dest.read_text())
    print(y,x)
