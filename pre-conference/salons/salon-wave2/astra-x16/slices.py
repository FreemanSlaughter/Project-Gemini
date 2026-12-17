"""Small-field checks for spacing, reciprocal fibers and mixed conditions."""
from concurrent.futures import ProcessPoolExecutor
from itertools import product, combinations
from sys import argv
from sympy.polys.rings import ring
from sympy import GF
from binary import split, div, mul, deg

red = "--red" in argv
R,T = ring("T",GF(3))


def monics(d):
    for c in product(range(3),repeat=d):
        yield T**d+sum(x*T**i for i,x in enumerate(c))


def root(x,D):
    y = x % D
    while y**3 % D != x % D:
        y = y**3 % D
    return y


def spacing(repeat):
    F = T**10+T**2+T if not repeat else T**10+2*T**8+T**4
    D = F.diff(T)
    fac = D.factor_list()[1]
    M = R.one
    w = 0
    for P,e in fac:
        M *= P
        w += min(3,e+1)*P.degree()
    S = root(F,M)
    pairs = common = collisions = 0
    for d in range(1,5):
        rows = []
        for Q in monics(d):
            if Q.gcd(Q.diff(T)*D) != 1:
                continue
            g = root(-F,Q)
            u,v,h = Q.gcdex(M)
            assert h == 1
            rows.append((Q,g,((g+S)*u)%M))
        for (P,g,x),(Q,h,y) in combinations(rows,2):
            pairs += 1
            common += P.gcd(Q) != 1
            B = (y-x)%M
            if red:
                B = R.zero
            if B.degree() >= 5-d:
                continue
            collisions += 1
            Z = (Q*g-P*h+P*Q*B)**3+(Q-P)**3*F
            assert Z and Z%(P*Q*M**2)==0, "collision divisor"
            assert w+2*d <= 3*(4+d)
    return ("spacing",M.degree(),w,pairs,common,collisions)


def mu(f):
    fac = f.factor_list()[1]
    return 0 if any(e>1 for p,e in fac) else (-1)**len(fac)


def fibers():
    V = T**3+T
    signs = {}
    count = 0
    for W,c in product(monics(2),range(3)):
        U = W*V+1
        G = W**2*V+2*W
        F = G**3+T*U**3+T**2*V**3
        D,H = F.diff(T),c*V-1
        assert V**3*(F+c)==D**2+H**3
        value = 1
        for P,e in H.factor_list()[1]:
            Z = root((1-T*V**3)*V.gcdex(P)[0]**3,P)
            a = ((W+Z)**((3**P.degree()-1)//2))%P
            value *= (0 if not a else 1 if a==1 else -1)**e
        s = mu(F+c)
        assert bool(s)==bool(value)
        if s:
            assert signs.setdefault(c,s*value)==s*value
        count += 1
    return "fiber",count,len(signs)


def mixed():
    V = 7
    X = [f for f in range(4096,8192) if deg(split(f,1))<5
         and not div(split(f,1),V)[1]]
    assert len(X)==512
    for f in X:
        assert f^20 in X
        assert div(f,V)[1] or not div(f,mul(V,V))[1]
    for i in range(1,7):
        for Q in range(1<<i,2<<i):
            if any(not div(Q,mul(P,P))[1] for P in range(2,2<<(i//2))):
                continue
            counts = [0]*(1<<i)
            for f in X:
                counts[div(f,Q)[1]] += 1
            assert set(counts)=={512 >> i}
    return "mixed",len(X),sum(not div(f,V)[1] for f in X)


if __name__=="__main__":
    with ProcessPoolExecutor(max_workers=2) as pool:
        jobs = [pool.submit(spacing,r) for r in (False,True)]
        jobs += [pool.submit(fibers),pool.submit(mixed)]
        for j in jobs:
            print(*j.result())
