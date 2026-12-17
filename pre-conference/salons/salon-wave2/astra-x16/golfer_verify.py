"""Round 2 exact checks. No filesystem writes."""
from fractions import Fraction as Q
from itertools import product
from concurrent.futures import ThreadPoolExecutor
from random import Random
from sys import argv
from binary import mul, div, inv, split, deg

RED = "--red" in argv


def gcd(a,b):
    while b:
        a,b=b,div(a,b)[1]
    return a


def rank(rows):
    basis={}
    for x in rows:
        while x:
            j=deg(x)
            if j in basis:
                x ^= basis[j]
            else:
                basis[j]=x
                break
    return len(basis)


def cramer():
    total = lifts = 0
    polys=range(2,16)
    mods=range(2,8)
    for f1,f2 in product(polys,repeat=2):
        u1,v1,u2,v2=split(f1,0),split(f1,1),split(f2,0),split(f2,1)
        delta=mul(u1,v2)^mul(u2,v1)
        derivative=(mul(f1,f2) >> 1)&0x555555555555
        assert mul(delta,delta)==derivative
        if not delta:
            continue
        for p1,p2 in product(mods,repeat=2):
            if gcd(delta,mul(p1,p2)) != 1:
                continue
            nx=max(deg(p1)+deg(u2),deg(p2)+deg(u1),1)
            ny=max(deg(p1)+deg(v2),deg(p2)+deg(v1),1)
            # The rectangular version also allows unequal input lengths.
            rows=[div(mul(v1,1<<i),p1)[1] |
                  (div(mul(v2,1<<i),p2)[1] << deg(p1)) for i in range(nx)]
            rows += [div(mul(u1,1<<i),p1)[1] |
                     (div(mul(u2,1<<i),p2)[1] << deg(p1)) for i in range(ny)]
            assert rank(rows)==deg(p1)+deg(p2)
            for a,b in [(0,0),(1,1),((1<<deg(p1))-1,(1<<deg(p2))-1)]:
                z1=div(mul(a,inv(delta,p1)),p1)[1]
                z2=div(mul(b,inv(delta,p2)),p2)[1]
                x=mul(u2,z1)^mul(u1,z2)
                y=mul(v2,z1)^mul(v1,z2)
                assert deg(x)<nx and deg(y)<ny
                assert div(mul(v1,x)^mul(u1,y),p1)[1]==a
                assert div(mul(v2,x)^mul(u2,y),p2)[1]==b
                lifts += 1
            total += 1
    # f1=T^2,f2=T^2+T, and both moduli T share the determinant T.
    assert rank([2,0]) == (2 if RED else 1), "determinant coprimality"
    return f"Cramer ranks {total}, constructive lifts {lifts}, singular control rank 1"


def cubes():
    rng=Random(16)
    phase=[(-1)**(((x&1)*((x>>1)&1))^(((x>>3)&1)*((x>>2)&1))) for x in range(16)]
    tests=0
    for g in [phase,[-1 if x&1 else 1 for x in range(16)],
              [rng.choice([-1,0,1]) for _ in range(16)]]:
        f=[phase[x]*(x<8 or g is phase) for x in range(16)]
        steps=2 if RED else 3
        total=0
        for x in range(16):
            for hs in product(range(8),repeat=steps):
                cube=[x]
                for h in hs:
                    cube += [a^h for a in cube]
                z=1
                for a in cube:
                    z *= g[a]
                total += z
        exponent=2**steps
        assert abs(sum(a*b for a,b in zip(f,g)))**exponent*(16*8**steps) <= total*16**exponent, "relative Gowers removal"
        tests += 1
    return f"relative cube tests {tests}, three differences suffice"


def logs(x,N=12):
    t=(x-1)/(x+1)
    assert 0<=t<1
    lo=sum(2*t**(2*j+1)/(2*j+1) for j in range(N))
    return lo,lo+2*t**(2*N+1)/((2*N+1)*(1-t*t))


def numerical():
    theta,l,r=Q(499,1000),Q(21,100),Q(209,500)
    w=r-l
    epsilon=l-r/2
    assert 3*l<1 and 2*l<1-r and 2*w>l
    J=epsilon**2/w**3
    tail=logs((1-r)/r)[1]
    margin=1-J-(2/theta-1)*tail
    assert margin>Q(42,10000)
    # Bound the small triple region by its upper rectangle.
    b=Q(997,3000)
    pair=logs((1-b)/b)[1]
    triple=(Q(1,3)-b)*logs((1-2*b)/b)[1]/(b*(1-b))
    assert pair+triple<Q(697692,1000000)
    # Log derivative of the one-parameter strip floor is monotone.
    # Bracket the root by rational log bounds.
    c=theta/(2-theta)
    assert logs((1-Q(41764582,10**8))/Q(41764582,10**8))[0]>c
    assert logs((1-Q(41764584,10**8))/Q(41764584,10**8))[1]<c
    return (f"strip margin > {margin.numerator*10**8//margin.denominator}/10^8, "
            f"modulus ratio {2*r/(1+r)}, old restricted parity < 0.697692, "
            "upper-endpoint infimum in (0.41764582,0.41764584)")


def jets():
    # Canonical antiderivatives give a uniform distribution on derivative space.
    from sympy.polys.rings import ring
    from sympy import GF
    tests=0
    for p,M,g in [(3,4,3),(5,3,2)]:
        R,T=ring("T",GF(p))
        derivative=lambda f:R.from_dict({m:c for m,c in f.diff(T).items() if c})
        powers=[i for i in range(1,M+2) if i%p]
        derivatives=[sum(c*i*T**(i-1) for c,i in zip(cs,powers))
                     for cs in product(range(p),repeat=len(powers))]
        for cs in product(range(p),repeat=g):
            G=T**g+sum(c*T**i for i,c in enumerate(cs))
            if G.gcd(derivative(G)) != 1:
                continue
            hist={}
            for E in derivatives:
                key=str(E%G)
                hist[key]=hist.get(key,0)+1
            assert len(hist)==p**g and len(set(hist.values()))==1
            tests += 1
    return f"derivative jet uniformity {tests}, including 2g=M+2"


def frozen():
    from sympy.polys.rings import ring
    from sympy import GF
    count=0
    for p in [2,3,5]:
        R,T=ring("T",GF(p))
        derivative=lambda f:R.from_dict({m:c for m,c in f.diff(T).items() if c})
        for D,G,A0,h in product([T,T+1,T*T+T+1],
                                  [T*T+1,T*T+T],
                                  [T,T*T,T*T+T],
                                  [R.one,T+1,T**4+T+1]):
            if D.gcd(derivative(D)*h) != 1:
                continue
            F=D*(G**p+A0)+h
            W=D*D*derivative(A0)-derivative(D)*h+D*derivative(h)
            assert D*derivative(F)-derivative(D)*F==W
            assert derivative(D**(p-1)*F)==D**(p-2)*W
            assert W and D.gcd(W)==1
            count += 1
    return f"frozen identities {count} in characteristics 2,3,5"


if __name__=="__main__":
    with ThreadPoolExecutor(max_workers=2) as pool:
        for result in pool.map(lambda f:f(),[cramer,cubes,numerical,jets,frozen]):
            print(result)
