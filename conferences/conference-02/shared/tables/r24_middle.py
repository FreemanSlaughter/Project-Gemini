from itertools import combinations
from math import ceil,gcd,prod,factorial,comb
from fractions import Fraction as Q
def prim(v):
    g=gcd(*v)
    return tuple(x//g for x in v)
def ray(a,b,x,y):
    return prim(tuple(x*j-y*i for i,j in zip(a,b)))
def dim(V):
    W=list(V);n=0
    while W:
        a=W.pop()
        if not any(a):continue
        j=next(i for i,t in enumerate(a) if t)
        n+=1
        W=[tuple(a[j]*t-x[j]*u for t,u in zip(x,a)) if x[j] else x for x in W]
    return n
def trim(V,F):
    k=len(V[0])
    return V,[A for A in F if len(A)>=k-1 and dim(A)==k-1]
def clip(V,F,h):
    assert all((2*h(v))%1==0 for v in V)
    m={v:int(2*h(v)) for v in V}
    if max(m.values())<=0:return None
    if min(m.values())>=0:return V,F
    H=[set(f) for f in F]
    bel={v:{j for j,f in enumerate(H) if v in f} for v in V}
    P={v for v in V if m[v]>=0}
    G=[f&P for f in H]+[{v for v in V if not m[v]}]
    for a in V:
        if m[a]<=0:continue
        for b in V:
            if m[b]>=0:continue
            common=bel[a]&bel[b]
            if len(common)<len(a)-2:continue
            if len(set.intersection(*(H[j] for j in common)))>2:continue
            c=ray(a,b,m[a],m[b]); P.add(c)
            G[-1].add(c)
            for i in common:G[i].add(c)
    return trim(sorted(P),[sorted(g) for g in G])
def shapes(k,N):
    t=Q(N-1,2)
    # sizes in units of N, primal vertices x=1,...,1,(N-i)/(k-i),...
    V=[prim([k-i]*i+[N-i]*(k-i)) for i in range(k)]
    F=[V[:i]+V[i+1:] for i in range(k)]
    V,F=clip(V,F,lambda v:t*sum(v)-N*v[-1])
    queries=sorted((J for d in range(2,k//2+1) for J in combinations(range(k),d)),key=lambda J:(len(J),sum(J)),reverse=True)
    def rec(V,F,g,j):
        while j<len(queries):
            J=queries[j]; j+=1
            u=lambda v: N*sum(v[i] for i in J)
            if all(u(v)<=t*sum(v) for v in V):continue
            h=g-2*(-1)**len(J)
            if all(u(v)>=(t+1)*sum(v) for v in V):g=h;continue
            for w,p in ((lambda v:u(v)-(t+1)*sum(v),h),(lambda v:t*sum(v)-u(v),g)):
                out=clip(V,F,w)
                if out:yield from rec(*out,p,j)
            return
        yield V,F,g
    yield from rec(V,F,(-1)**(k//2)*comb(k-1,k//2),0)
def tri(V,F,k):
    if len(V)==k:yield V;return
    assert len(V)>k
    a=max(V,key=lambda v:sum(v in f for f in F))
    for f in F:
        if a in f:continue
        G=set()
        for B in F:
            if f==B:continue
            A=tuple(sorted(set(f)&set(B)))
            if len(A)>=k-2 and dim(A)==k-2:G.add(A)
        for T in tri(tuple(f),sorted(G),k-1):yield (a,)+tuple(T)
def det(A):
    W=[list(row) for row in A];z=1
    for i in range(len(W)):
        if not W[i][i]:
            j=next(j for j in range(i+1,len(W)) if W[j][i])
            W[i],W[j]=W[j],W[i];W[i]=[-a for a in W[i]]
        for j in range(i+1,len(W)):
            for l in range(i+1,len(W)):
                W[j][l]=(W[j][l]*W[i][i]-W[i][l]*W[j][i])//z
        z=W[i][i]
    return abs(z)
def price(T,N,g,method):
    k=len(T)
    vol=Q(det(T)*N**(k-1),prod(sum(v) for v in T)*factorial(k-1))
    def f(v):
        c=Q(sum(v),N)
        return c**k/prod(v)*((4*N*c/v[-1] if method==0 else 3) if g>0 else 1)
    return N*vol*abs(g)*sum(f(v) for v in T)/k
def subdiv(T,d):
    if not d:
        yield T
    else:
        assert len(T)==3
        def midpoint(a,b):
            return prim([sum(a)*y+sum(b)*x for x,y in zip(a,b)])
        m=[midpoint(T[i-1],T[i]) for i in range(3)]
        for t in [m]+[[T[i],m[i],m[(i+1)%3]] for i in range(3)]:
            yield from subdiv(t,d-1)
def rat(a):
    return dict(num=a.numerator,den=a.denominator)
def bisect(T,j):
    if not j:yield T;return
    x,y=max(combinations(range(len(T)),2),key=lambda pair:sum((Q(a,sum(T[pair[0]]))-Q(b,sum(T[pair[1]])))**2 for a,b in zip(T[pair[0]],T[pair[1]])))
    a,b=T[x],T[y]
    for i in (x,y):
        sub=list(T)
        sub[i]=prim([sum(a)*v+sum(b)*u for u,v in zip(a,b)])
        yield from bisect(sub,j-1)
def run(N,d,method):
    rows=[]
    byk={}
    for k in range(3,N,2):
        byk[k]=Q(0)
        for V,F,g in shapes(k,N):
            # independent sign check on the cell barycenter using unnormalized rays
            A=[sum(z) for z in zip(*V)]
            t=Q(N-1,2)
            for v in V:
                assert sorted(v)==list(v) and N*v[0]>=sum(v) and N*v[-1]<=t*sum(v)
            check=0
            for h in range(k+1):
                for J in combinations(range(k),h):
                    value=lambda v:N*sum(v[j] for j in J)
                    if value(A)<t*sum(A):
                        assert all(value(v)<=t*sum(v) for v in V)
                        check+=(-1)**h
                    else:
                        assert value(A)>(t+1)*sum(A) and all(value(v)>=(t+1)*sum(v) for v in V)
            assert g==check
            S=list(tri(V,F,k))
            cost=sum(price(P,N,g,method) for T in S for P in (bisect(T,d if k<=5 else 0) if method else subdiv(T,d if k==3 else 0)))
            byk[k]+=cost
            rows.append(dict(k=k,g=g,rays=V,simplices=[[V.index(v) for v in T] for T in S],cost=rat(cost)))
    return rows,byk
if __name__=='__main__':
    import sys,json
    data=dict(tier='Exact rational geometry',framework='Ordered sizes, primitive rays x=N*v/sum(v). Upper price g+ by 4/x_last in unit-sum convention or by 3 with convolution BV and wheel subtraction.',rationals={})
    for N,d,method in [(11,1,0),(13,2,0),(13,7,1),(14,7,1),(15,7,1)]:
        rows,byk=run(N,d,method)
        name=str(N)+('_direct' if not method else '_convolution')
        data[name]=dict(rows=rows,midpoint_depth=d,outward_millionths=[ceil(10**6*v) for v in byk.values()])
        loss=sum(byk.values())
        for k,v in byk.items():data['rationals'][name+'_'+str(k)]=rat(v)
        data['rationals'][name+'_total']=rat(loss)
        print(name,'loss',float(loss),'by k',[float(v) for v in byk.values()],file=sys.stderr)
        if N==11:assert loss<Q(93,100)
        elif N==15:assert loss>1
        elif N==14:assert loss<Q(981,1000)
        elif method or '--red' in sys.argv:assert loss<Q(9,10),name
        else:assert loss>1
    data['red']='--red requires the direct 13 bound to pass 9/10'
    print(json.dumps(data,indent=1))
