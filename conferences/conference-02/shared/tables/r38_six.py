"""Lower bound for the positive sixth-order half-tent mass by negative chambers."""
from math import prod, gcd, lcm
from itertools import product
from functools import lru_cache
from fractions import Fraction as Q

planes = [(1,)+s for s in product((1,-1),repeat=5)]
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

@lru_cache(None)
def tent(v):
    return sum(prod(s)*abs(dot(s,v)) for s in planes)

def replace(V,i,u):
    return V[:i]+(u,)+V[i+1:]

def negative(V,det,h=0):
    # V are primitive ray generators. det is their absolute determinant.
    for idx in range(h,33):
        w=[dot(planes[idx],v) if idx<32 else tent(v) for v in V]
        a,b=max(w),-min(w)
        if min(a,b)>0:
            i,j=w.index(a),w.index(-b)
            ray=tuple(b*x+a*y for x,y in zip(V[i],V[j]))
            g=gcd(*ray)
            u=tuple(x//g for x in ray)
            assert det*b%g==det*a%g==0
            yield from negative(replace(V,i,u),det*b//g,idx)
            yield from negative(replace(V,j,u),det*a//g,idx)
            return
    if b>0:
        yield V,det

def debit(V,D,det,den,depth):
    # Vertices V/D; volume det/(120*den).
    if depth:
        col=[x[-1] for x in V]
        i,j=col.index(min(col)),col.index(max(col))
        assert i!=j
        mid=tuple((x+y)//2 for x,y in zip(V[i],V[j]))
        return sum(debit(replace(V,k,mid),D,det,den*2,depth-1) for k in (i,j))
    f=[-tent(v) for v in V]
    S=sum(f)
    assert min(f)>=0 and S>0
    # E_{-F} x_j = c_j/(7*D*S), E(-F)=S/(6*D).
    c=[sum((S+t)*x for t,x in zip(f,col)) for col in zip(*V)]
    return 10**12*det*S*(7*D*S)**6//(720*den*D*prod(c))

def main():
    start=tuple(tuple(int(i<=j) for i in range(6)) for j in range(6))
    tot=count=0
    for V,det in negative(start,1):
        count+=1
        sums=list(map(sum,V))
        D=4*lcm(*sums)
        A=tuple(tuple(x*(D//s) for x in v) for v,s in zip(V,sums))
        tot+=debit(A,D,det,prod(sums),2)
    print(count,tot,'trillionths')
    assert tot>84*10**9
    # sin^(-2)(t) >= 1+(pi/2-t)^2
    pi=Q(314,100)
    signed=pi**6/10080*(1+pi**2/144)
    assert signed>Q(101,1000)
    assert Q(10,3)*Q(185,1000)+2*Q(693,1000)>2
if __name__=='__main__':
    main()
