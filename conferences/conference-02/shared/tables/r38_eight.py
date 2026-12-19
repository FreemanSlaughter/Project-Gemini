from itertools import combinations
from math import gcd
from fractions import Fraction
from collections import Counter
# Vectors represent rays in descending order. A tight-constraint mask
# records the hyperplanes containing each ray of the current cone.
N=8
I=range(N)
def side(v,q):
    return sum(v)-2*sum(v[i] for i in q)
def score(v):
    return Fraction(sum((-1)**r*max(0,side(v,q)) for r in range(6) for q in combinations(I,r)), sum(v))
def cut(V,q,b):
    h={v:side(v,q) for v in V}
    P={v:V[v] for v in V if h[v]>0}
    M={v:V[v] for v in V if h[v]<0}
    if not P or not M:
        yield V
        return
    Z={v:V[v]|b for v in V if h[v]==0}
    for p in P:
        for m in M:
            a=V[p]&V[m]
            if a.bit_count()<N-2: continue
            if any(v!=p and v!=m and (c&a)==a for v,c in V.items()): continue
            w=tuple(h[p]*y-h[m]*x for x,y in zip(p,m))
            g=gcd(*w)
            Z[tuple(x//g for x in w)]=a|b
    yield P|Z
    yield M|Z

def vertices():
    cones=[{(1,)*j+(0,)*(N-j):((1<<N)-1)^(1<<(j-1)) for j in range(1,N+1)}]
    for i,q in enumerate([(0,)]+list(combinations(I,3))):
        cones=[W for V in cones for W in cut(V,q,1<<(i+N))]
    print('cones',len(cones))
    return set(v for V in cones for v in V)
if __name__=='__main__':
    V=vertices()
    print('vertices',len(V))
    values={v:score(v) for v in V}
    print(Counter(values.values()).most_common(15))
    print(sorted((a,v) for v,a in values.items())[-10:])

    peak=(3,1,1,1,1,1,1,1)
    def dist(v):
        return sum(abs(Fraction(a,sum(v))-Fraction(b,10)) for a,b in zip(v,peak))
    print('slope',min(((2-a)/dist(v),v) for v,a in values.items() if v!=peak))
    print('small',max((a*sum(v)/min(v),v) for v,a in values.items() if min(v)))
    assert len(V)==58
    for v,a in values.items():
        assert a<=min(Fraction(20*min(v),sum(v)),2-Fraction(20,9)*dist(v))
        full=a+Fraction(sum(max(0,side(v,q)) for q in combinations(I,6))-sum(max(0,side(v,q)) for q in combinations(I,7)),sum(v))
        assert full<=Fraction(20*min(v),sum(v)) and full<=2
        assert (full==2)==(v==peak)
