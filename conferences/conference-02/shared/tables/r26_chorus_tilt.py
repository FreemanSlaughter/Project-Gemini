"""Band and affine mark. Uses r24_middle and r26_chorus_polygon."""
from r24_middle import *
import sys,json
from pathlib import Path
assert __debug__
def cost(N,k,d):
    c=Q(2,2*N-3)
    alpha=2+3*c
    assert alpha*Q(N-1,2*N)-c<1 and alpha/N>c
    hi=cnt=0
    for V,F,_ in shapes(k,N):
        A=list(map(sum,zip(*V)))
        K=[0]*k
        g=0
        for j in range(k+1):
            for J in combinations(range(k),j):
                if 2*N*sum(A[i] for i in J)<(N-1)*sum(A):
                    g+=(-1)**j
                    for i in J:K[i]+=(-1)**j
        if k%2:assert all(2*x==g for x in K)
        else:assert g==0
        for T in tri(V,F,k):
            for P in bisect(T,d):
                vals=[alpha*Q(sum(x*y for x,y in zip(v,K)),sum(v))-g-c*sum(K) for v in P]
                L=[max(h,-3*h) for h in vals]
                H=[Q(sum(v)**k,prod(v)) for v in P]
                vol=Q(det(P),prod(sum(v) for v in P)*factorial(k-1))
                hi+=vol*(sum(L)*sum(H)+sum(l*h for l,h in zip(L,H)))/(k*(k+1))
                cnt+=1
    return ceil(hi*10**10),cnt
def minor(k,d):
    N=20
    for V,F,_ in shapes(k,N):
        A=list(map(sum,zip(*V)))
        K=[0]*k;g=0
        for j in range(k+1):
            for J in combinations(range(k),j):
                if 2*N*sum(A[i] for i in J)<(N-1)*sum(A):
                    g+=(-1)**j
                    for i in J:K[i]+=(-1)**j
        if k==6:assert g==0
        elif k==4:assert g==0 and sum(K)==2
        else:assert all(2*x==g for x in K)
        if k==3:assert g==-2
        for T in tri(V,F,k):
            for P in bisect(T,d):
                vol=Q(det(P),prod(sum(v) for v in P)*factorial(k-1))
                X=[[Q(x,sum(v)) for x in v] for v in P]
                C=[sum(col)/k for col in zip(*X)]
                h=[k+1-sum(x/y for x,y in zip(v,C)) for v in X]
                if min(h)<0:continue
                mass=vol/prod(C)
                D=sum((k+t)*sum(x*y for x,y in zip(v,K)) for v,t in zip(X,h))/(k*(k+1))
                yield mass,D,g if k!=6 else sum(K)
def dual(d3,d4,d5,d6):
    A=sum(m for m,D,g in minor(3,d3))
    B=sum(m*max(3*g,-g) for m,D,g in minor(5,d5))
    L=sorted((D,m) for m,D,g in minor(4,d4))
    H0=sum(m*D for D,m in L)
    C0=B+sum(m*(3*D-2) for D,m in L)
    H6=C6=0
    if d6>=0:
        for m,D,W in minor(6,d6):
            z=1 if 20*D+3*D-W>=0 else -3
            H6+=z*m*D
            C6+=z*m*(3*D-W)
    H=H0+H6;C=C0+C6
    assert C<0 and all(2-3*D>0 for D,m in L)
    for i,(D,m) in enumerate(L):
        f=min(4*m,-C/(2-3*D))
        H-=f*D;C+=f*(2-3*D)
        if C==0:break
    assert C==0 and -3*A<=H-B/2<=A
    print('dual',d4,d5,len(L),i,*map(float,[A,B,H0,C0,H6,C6,H,2*H,D,(H-B/2)/A]),flush=True)
    return A,B,H0,C0,H6,C6,H,D,i
def high(N,k):
    # Convex chord over the entire ordered simplex and a pivotal antichain.
    mean=sum(Q((k-i)**(k-i),(N-i)**(k-i)) for i in range(k))/k
    C=3*comb(k-1,k//2)*Q(k-3,2*N-3) if k%2 else 3*2**(k-1)
    return ceil(10**10*C*N*mean*Q((N-k)**(k-1),factorial(k)*factorial(k-1)))
def enclosure(x):
    return dict(lo=rat(Q(x*10**12//1,10**12)),hi=rat(Q(ceil(x*10**12),10**12)))
def cert(depth,dsix):
    A,B,H0,C0,H6,C6,H,D,i=dual(3,depth,depth-1,dsix)
    return dict(depths=[3,depth,depth-1,dsix],partial_row_index=i,
        values={k:enclosure(v) for k,v in dict(A=A,B=B,H0=H0,C0=C0,H6=H6,C6=C6,H=H,D=D,z3=(H-B/2)/A,bound=2*H).items()})
if __name__=='__main__':
    flags=sys.argv
    sys.argv=flags[:1]
    from r26_chorus_polygon import H,S,hi,level
    sys.argv=flags
    N=19;t=126
    a=t*(level-Q(9,19))
    assert Q(9,19)<Q(10,21) and 1<a<10
    fee=ceil(10**10*(2*t*Q(hi[int(a*H)],S)+(t*level-10)*2*t*Q(hi[9*H],S)/10))
    parts={}
    for k in range(3,N):
        if k<=10:
            d={4:9,5:7,6:3}.get(k,0)
            v,n=cost(N,k,d)
            parts[str(k)]=dict(depth=d,count=n,upper=v)
        else:parts[str(k)]=dict(upper=high(N,k))
    free=sum(row['upper'] for row in parts.values())
    print('free, fee, sum',free,fee,free+fee,flush=True)
    assert free+fee<1400000000
    z=cert(9,5);control=cert(9,-1)
    def get(obj,side):
        v=obj['values']['bound'][side]
        return Q(v['num'],v['den'])
    assert get(z,'lo')>Q(14156,100000)>Q(14,100)>get(control,'hi')
    doc=dict(scope='Cap four and independent free prices for one additive affine mark. No signed estimate.',N=N,t=t,alpha=rat(Q(76,35)),c=rat(Q(2,35)),
        units=rat(Q(1,10**10)),parts=parts,free=free,fee=fee,margin=rat(Q(1400000000-free-fee,10**10)),dual20=z,omit6=control)
    dest=Path(__file__).with_suffix('.json')
    if '--generate' in flags:dest.write_text(json.dumps(doc,indent=1)+'\n')
    assert doc==json.loads(dest.read_text())
    if '--red' in flags:assert get(control,'lo')>Q(14,100),'dropping length six loses this dual'
