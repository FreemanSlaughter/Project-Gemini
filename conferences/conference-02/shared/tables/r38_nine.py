"""Certificate for the cost of six residual cycles at the quarter boundary.
Requires r38_cone.py in the same directory. All arithmetic is exact.
"""
from r38_cone import cut, combinations
from fractions import Fraction as F

def faces(k=6):
    C=[{(1,)*j+(0,)*(k-j):((1<<k)-1)^(1<<(j-1)) for j in range(1,k+1)}]
    subsets=[q for i in range(k) for q in combinations(range(k),i)]
    def f(v,t,q):
        return t*sum(v)-5*sum(v[i] for i in q)
    def K(v,t):
        return sum((-1)**len(q)*max(0,f(v,t,q)) for q in subsets)
    b=1<<k
    for q in subsets[1:]:
        for t in [1,2]:
            C=[W for V in C for W in cut(V,lambda v:f(v,t,q),b)]
            b*=2
    C=[W for V in C for W in cut(V,lambda v:K(v,2)-3*K(v,1),b)]
    b*=2
    C=[W for V in C for W in cut(V,lambda v:K(v,1),b)]
    C=[{v:w for v,w in V.items() if K(v,2)==3*K(v,1)} for V in C]
    C=[V for V in C if any(K(v,1)>0 for v in V)]
    return C,K

def check():
 C,K=faces()
 def vec(v):
    return [F(5*j,sum(v)) for j in v[::-1]]+[F(K(v,1),sum(v))]
 def gap(v):return 10*sum(v[3:])-sum(v)
 B=1<<500
 D=[]
 for V in C:
    assert all(10*v[3]<=sum(v) and 5*sum(v[2:])>=sum(v) and 5*v[1]>=sum(v) for v in V)
    for U in cut(V,gap,B):
        if min(gap(v) for v in U)<0:
            if not all(3*K(v,1)<=5*v[-1] for v in U):
                raise ValueError('triple bound')
        else:D.append(U)
 print('after triple',len(D))
 B*=2
 def half(v):return 10*v[2]-sum(v)
 # faces have lower dimensions; cut requires rank facets. using V filtered from subdivision.
 D=[W for V in D for W in cut(V,half,B)]
 for i,j in combinations(range(4),2):
    k=next(k for k in range(4) if k not in (i,j))
    B*=2
    D=[W for V in D for W in cut(V,lambda v:5*(2*v[-1-k]+v[-1-i]+v[-1-j])-sum(v),B)]
 print('after half',len(D))
 for V in D:
    n=4 if max(half(v) for v in V)<=0 else 3
    P=[vec(v) for v in V]
    assert all(p[2]<=F(1,2) and sum(p[:4])>=1 and p[4]>=1 for p in P)
    triples=[(i,j,next(k for k in range(4) if k not in (i,j))) for i,j in combinations(range(n),2)]
    for i,j,k in triples:
        H=[2*p[k]+p[i]+p[j]-1 for p in P]
        assert max(H)<=0 or min(H)>=0
    assert verify(P,triples,0)
 print('ok')
def verify(P,triples,depth):
    # Tangent to C^2/T at the ratio u chosen below.
    L=[F(0)]*len(P)
    Z=[]
    for i,j,k in triples:
        T=[(1-p[i]-p[j])/2 for p in P]
        C=[min(p[k],t) for p,t in zip(P,T)]
        Z.append((T,C))
    def score(h):
        return sum(C[h]**2/T[h] if T[h] else 0 for T,C in Z)-F(3,5)*(P[h][-1]/P[h][0] if P[h][0] else max(p[-1]/p[0] for p in P if p[0]))
    h=min(range(len(P)),key=score)
    for T,C in Z:
        u=C[h]/T[h] if T[h] else (sum(C)/sum(T) if sum(T)>0 else 0)
        L=[a+2*u*c-u*u*t for a,c,t in zip(L,C,T)]
    # Polarized quadratic on all pairs of vertices, including the diagonal.
    if all(5*(p[0]*b+q[0]*a)>=F(3,1)*(p[-1]+q[-1]) for p,a in zip(P,L) for q,b in zip(P,L)):return True
    return split(P,triples,depth,L)
def split(P,triples,depth,L):
    if depth>=16:
        print('fail',[[round(float(x),5)for x in p]+[round(float(a),5)]for p,a in zip(P,L)])
        return False
    _,i,j=max((sum((a-b)**2 for a,b in zip(P[i],P[j])),i,j)for i,j in combinations(range(len(P)),2))
    r=[(a+b)/2 for a,b in zip(P[i],P[j])]
    return all(verify(P[:h]+[r]+P[h+1:],triples,depth+1)for h in (i,j))
check()

# Integral of 1/(1+y+xy) over the unit square. Upper left sums
# rounded upwards in millionths. For the other integral bound
# the decreasing numerator and the increasing reciprocal separately.
n=512
I=F(sum(1+(10**6*n*n)//(n*n+j*n+i*j)
    for i in range(n) for j in range(n)),10**6*n*n)
def phi(s):
    return max(0,F(1,3)-10*s*s/(3*(3-2*s)))
J=sum(phi(F(j,n))/(n-j-1) for j in range(n//2))
assert I<F(617,1000) and J<F(133,1000)
assert F(5,3)*F(5001,10000)+2*I*J<F(998,1000)
print('pair plus triple cost below .998')
