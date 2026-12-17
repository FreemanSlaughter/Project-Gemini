"""Hayes character sums in Z[zeta_3] and two Mordell fibers."""
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from collections import Counter
from census import mul, rem


def times(a,b):
    x,y = a
    z,w = b
    return x*z-y*w,x*w+y*z-y*w


def hayes(n):
    r = n//3-1
    idx = [i for i in range(1,r+1) if i%3]
    def logs(f):
        v = [0]
        for i in range(1,r+1):
            v.append((i*f[i]-sum(f[j]*v[i-j] for j in range(1,i)))%3)
        return [v[j] for j in idx]
    data = [[logs([1,*t]+[0]*(r-d)) for t in product(range(3),repeat=d)]
            for d in range(1,r)]
    def coeff(x):
        c = [(1,0)]
        for row in data:
            h = Counter(sum(a*b for a,b in zip(x,v))%3 for v in row)
            c.append((h[0]-h[2],h[1]-h[2]))
        m = [(1,0)]
        for i in range(1,n+1):
            m.append(tuple(-sum(u) for u in zip(*(times(a,b) for a,b in
                           zip(c[1:],reversed(m))))) or (0,0))
        return m[-1]
    hist = Counter(coeff(x) for x in product(range(3),repeat=len(idx)) if any(x))
    return f'n={n} {sorted(hist.items())} total {sum(a*h for (a,b),h in hist.items())}'


def trim(p):
    while p and not p[-1]:
        p.pop()
    return p


def gcd(f,g):
    while g:
        if g[-1]==2:
            g = [2*v%3 for v in g]
        f,g = g,trim(rem(f,g))
    return f


def cube(p):
    return [v for x in p for v in (x,0,0)][:-2]


def prime(f):
    x = [0,1]
    for i in range(1,(len(f)-1)//2+1):
        x = rem(cube(x),f)
        y = x.copy()
        y[1] = (y[1]-1)%3
        if len(gcd(f,trim(y)))>1:
            return False
    return True


def mordell(w):
    # A=T, r=1, H=1. Compute mu(F+1) by the discriminant.
    V = [1,0,0,0,0,0,1]
    U0 = [0,0,0,1]
    n = 6*w+18
    pairs = Counter()
    for t in product(range(3),repeat=w):
        W = [*t,1]
        U = mul(W,V)
        U[3] = (U[3]+1)%3
        G = mul(W,mul(W,V))
        G[0] = (G[0]+1)%3
        for j,v in enumerate(W):
            G[j+3] = (G[j+3]+2*v)%3
        f = [0]*(n+1)
        for j,p in enumerate([G,U,V]):
            for h,v in enumerate(p):
                f[j+3*h] = v
        flag = prime(f)
        f[0] = (f[0]+1)%3
        D = trim([i*f[i]%3 for i in range(1,n+1)])
        # Euclidean resultant Res(f,D).
        a,b = f,D
        sign = (-1)**(n+n*(n-1)//2)
        while len(b)>1:
            c = trim(rem(a,[b[-1]*v%3 for v in b]))
            if not c:
                sign = 0
                break
            sign *= (-1)**((len(a)-1)*(len(b)-1)) * (1 if b[-1]==1 else -1)**(len(a)-len(c))
            a,b = b,c
        if b==[2]:
            sign *= (-1)**(len(a)-1)
        pairs[flag,sign] += 1
    return f'w={w} {sorted(pairs.items())}'


if __name__=='__main__':
    with ThreadPoolExecutor(max_workers=2) as pool:
        for v in [pool.submit(mordell,w) for w in (4,2)]+[pool.submit(hayes,n) for n in (9,12,15)]:
            print(v.result())
