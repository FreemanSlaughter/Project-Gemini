"""Exact simplex and arithmetic checks for the middle ninth. --red omits the separated pair row."""
from fractions import Fraction as Q
from math import factorial,prod
from itertools import combinations
import json,sys
def rat(x):
    return {'num':x.numerator,'den':x.denominator}
def solve(A,y):
    a=[[Q(t) for t in row]+[Q(b)] for row,b in zip(A,y)]
    n=len(a)
    det=1
    for j in range(n):
        i=next(i for i in range(j,n) if a[i][j])
        if i!=j:
            det=-det
            a[i],a[j]=a[j],a[i]
        q=a[j][j]
        det*=q
        a[j]=[v/q for v in a[j]]
        for i in range(n):
            if i!=j:a[i]=[v-a[i][j]*w for v,w in zip(a[i],a[j])]
    return tuple(r[-1] for r in a),det
def simplex(k,b):
    # inequalities v.x >= c, intersect sum x_i=9
    st=[([int(j==i+1)-int(j==i) for j in range(k)],0) for i in range(k-1)]
    if b==0:
        d=k//2
        st.append(([0]*(k-d)+[-1]*d,-4))
    elif b==1:
        del st[2]
        st.extend([([0,0,0,1,1],5),([0,0,-1,0,-1],-4)])
    elif b==4:
        del st[3]
        st.extend([([1,0,0,0,1],5),([0,0,0,0,-1],-4)])
    V=[]
    for i in range(k):
        rows=[([1]*k,9)]+st[:i]+st[i+1:]
        X,_=solve(*zip(*rows))
        assert sum(X)==9 and 1<=min(X)<=max(X)<=4 and list(X)==sorted(X)
        assert sum(t*s for t,s in zip(st[i][0],X))>st[i][1]
        V.append(X)
    # The omitted slack at the opposite vertex is strictly positive.
    # Affineness makes the normalized slacks the barycentric coordinates.
    _,det=solve([[1]+list(v[:-1]) for v in V],[0]*k)
    vol=abs(det)/factorial(k-1)
    g={3:-2,5:6-2*b,7:-20}[k]
    # log convexity of reciprocal product, extra 4/a_k for actual shifted prime
    price=9*vol*abs(g)*sum((36/v[-1] if g>0 else 1)/prod(v) for v in V)/k
    if k==3:
        mid=[tuple((x+y)/2 for x,y in zip(V[i],V[i-1])) for i in range(3)]
        price=9*vol*abs(g)*(sum(1/prod(v) for v in V)+3*sum(1/prod(v) for v in mid))/12
    return dict(k=k,b=b,g=g,facets=st,vertices=[[rat(t) for t in v] for v in V],volume=rat(vol)),price
rows=[]; vals={}
for k,b in [(3,0),(5,0),(5,1),(5,4),(7,0)]:
    row,p=simplex(k,b)
    rows.append(row)
    vals[f'price{k}_{b}']=p
loss=sum(vals.values())
assert loss<Q(16,25)
vals['loss']=loss
vals['surplus']=1-loss
def parts(n,m=1):
    if n==0:
        yield ()
    for i in range(m,n+1):
        for rest in parts(n-i,i):yield (i,)+rest
counts={}
# labelled atoms of equal length still represent different primes
for N in range(2,41):
    for xs in parts(N):
        c=[1]+[0]*N
        mask=1
        for x in xs:
            mask|=mask<<x
            for j in range(N,x-1,-1):c[j]-=c[j-x]
        if any((mask>>j)&1 and 4*N<=9*j<=5*N for j in range(N+1)):continue
        k=len(xs)
        if k==1:g=1
        elif 9*xs[-1]>5*N or 9*xs[0]<=N or k%2==0:g=0
        else:
            assert k in (3,5,7)
            b=sum(9*(a+d)>5*N for a,d in combinations(xs,2)) if k==5 else 0
            assert b in (0,1,4)
            counts[str((k,b))]=counts.get(str((k,b)),0)+1
            g={3:-2,5:6-2*b,7:-20}[k]
            if '--red' in sys.argv and b==1:g=6
        assert sum(c[:4*N//9+1])==g,(N,xs,g,sum(c[:4*N//9+1]))
assert len(counts)==5
print(json.dumps(dict(tier='Elementary rational geometry',framework='Middle ninth, labelled atoms, only the finite price and shape checks',rows=rows,counts=counts,triple='four midpoint triangles',red='--red forgets the one high pair',rationals={k:rat(v) for k,v in vals.items()}),indent=1))
