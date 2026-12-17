"""Independent factorization, global residues and the two finite-field identities."""
from concurrent.futures import ProcessPoolExecutor
from functools import cache
from sys import argv

red = "--red" in argv


def deg(a):
    return a.bit_length()-1


def div(a,b):
    q = 0
    while a and deg(a) >= deg(b):
        t = deg(a)-deg(b)
        q ^= 1 << t
        a ^= b << t
    return q,a


def mul(a,*args):
    for b in args:
        z = 0
        while b:
            if b&1:
                z ^= a
            b >>= 1
            a <<= 1
        a = z
    return a


def inv(a,b):
    u,v = 1,0
    while b:
        q,r = div(a,b)
        a,b,u,v = b,r,v,u^mul(q,v)
    assert a == 1
    return u


def split(a,i):
    return sum(((a >> j)&1) << (j//2) for j in range(i,deg(a)+1,2))


@cache
def factors(a):
    if a < 2:
        return ()
    for b in range(2,2 << (deg(a)//2)):
        q,r = div(a,b)
        if not r:
            return (b,)+factors(q)
    return (a,)


def res(u,v,b):
    if b == 1:
        return 0
    return div(mul(u,inv(v,b)),b)[1] >> (deg(b)-1)


def signs(n):
    tested = repeated = short = 0
    for f in range(1 << n,2 << n):
        a,b = split(f,0),split(f,1)
        fa,fb,ff = map(factors,(a,b,f))
        if not a or not b or set(fa)&set(fb):
            assert len(set(ff)) < len(ff)
            continue
        p,r = (x >> 1 & 0x55555555 for x in (a,b))
        k,d = n//2,deg(b)
        ell = deg(a)-d
        c = 1+d*(d-3)//2 if n%2 else k*(k-1)//2+k*d
        C = n-n*ell-n*ell*(ell+1)//2+deg(a)*(deg(a)-1)//2+deg(a)*d
        assert (C-c)%2 == 0
        u = res(mul(2,p,p,p),mul(b,b),a)
        v = res(mul(8,r,r,r),mul(a,a),b)
        h = res(mul(2,p,r),a,b)
        assert (c+u+v+(0 if red else h)-len(ff))%2 == 0, ("sign",f)
        assert len(set(ff)) == len(ff)
        tested += 1
        repeated += len(set(fb)) < len(fb)
        short += n%2 and deg(a)<d
    return tested,repeated,short


def fields(mod):
    q = 1 << deg(mod)
    K = range(q)
    def m(a,b):
        return div(mul(a,b),mod)[1]
    def cube(a):
        return m(a,m(a,a))
    def psi(x):
        return 1 if x == 0 else psi0[x]
    psi0 = {}
    for x in K:
        t = 0
        for i in range(deg(mod)):
            t = m(t,t)^x
        assert t in (0,1)
        psi0[x] = 1-2*t
    roots = {m(i,i): i for i in K}
    pairs = translates = 0
    for c in range(1,q):
        def column(x):
            y = m(x,x)^x
            if not y:
                return [0]*q
            a = m(c,inv(y,mod))
            return [psi(m(a,cube(z))) for z in K]
        grid = [column(x) for x in K]
        walsh = [[sum(w*psi(m(b,z)) for z,w in enumerate(row))
                  for b in K] for row in grid]
        total = 0
        for b in K:
            N = [0]*q
            for s in K:
                N[roots[m(c,cube(s))]^m(b,s)] += 1
            for a in K:
                actual = sum(psi(m(a,x))*walsh[x][b] for x in K)
                expected = q*sum(N[u]-1 for u in K if roots[u]^u == a)
                assert actual == expected, ("transform",q,c,a,b)
                total += abs(actual)
                pairs += 1
        assert 3*total <= 2*q**3
        # Normalize the unique cubic coset to 1 in odd field degree.
        if deg(mod)%2 and c != 1:
            continue
        for b in K:
            delta = deg(mod)%2
            gamma = c
            G = sum(psi(m(gamma,cube(x))^m(delta,x)) for x in K)
            L = [m(gamma,m(x,x))^roots[m(gamma,x)] for x in K]
            S = sum(psi(m(gamma,cube(x))^m(b,x)) for x in K)
            rhs = sum(psi(m(gamma,cube(y))^m(delta,y))
                      for y in K if L[y] == b^delta)
            assert S*L.count(0) == G*rhs, (q,gamma,b,S,G,rhs)
            translates += 1
    return pairs,translates


if __name__ == "__main__":
    with ProcessPoolExecutor(max_workers=2) as pool:
        A = list(pool.map(signs,range(2,14)))
        B = list(pool.map(fields,[3,7,11,19,37]))
    print("squarefree, repeated B, odd a<d:", *map(sum,zip(*A)))
    print("pair Fourier, cubic translation:", *map(sum,zip(*B)))
