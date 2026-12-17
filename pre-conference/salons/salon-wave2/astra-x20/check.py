"""Direct factorizations, exact additive Fourier energies, and binary jet tests."""
from concurrent.futures import ProcessPoolExecutor
from functools import cache
from itertools import product
import sys


def mul(a,b):
    out = 0
    while b:
        if b & 1:
            out ^= a
        a <<= 1
        b >>= 1
    return out


def rem(a,b):
    while a.bit_length() >= b.bit_length():
        a ^= b << (a.bit_length()-b.bit_length())
    return a


def diff(a):
    return (a & 0xaaaaaaaa) >> 1


def jets(red):
    # B = T^6+T+1. Test primitivity of field arithmetic via inverses.
    B = 67
    K = range(64)

    @cache
    def m(x,y):
        return rem(mul(x,y),B)

    def cube(x):
        return m(x,m(x,x))

    sq = {m(x,x):x for x in K}
    inv = {x:next(y for y in K if m(x,y)==1) for x in K[1:]}

    def trace(x):
        s = 0
        for i in range(6):
            s ^= x
            x = m(x,x)
        assert s in (0,1)
        return 1-2*s

    psi = [trace(x) for x in K]
    for a,t in product(K[1:],K):
        freq = sq[m(a,t)] ^ m(a,m(t,t))
        assert (freq==0) == (t==0 or m(a,cube(t))==1)
        for v in K:
            assert psi[m(a,cube(v^t)) ^ m(a,cube(v))] == psi[m(a,cube(t)) ^ m(freq,v)]
    # All four squarefree Q in one degree-four bucket, k=7.
    bucket = [18,19,22,23]
    assert {diff(q) for q in bucket} == {1}
    data = []
    occupied = set()
    for q in bucket:
        c = next(v for v in range(16) if not rem(mul(v,v) ^ (mul(B,B)<<1),q))
        sig = next(v for v in range(4096) if not rem(mul(v,q)^c,mul(B,B)))
        assert sig >> 3 not in occupied
        occupied.add(sig >> 3)
        # Sum the actual sign, not just the simple-prime factor.
        vals = []
        for y in range(8,16):
            A = mul(y,q)^c
            f = mul(A,A) ^ (mul(B,B)<<1)
            assert not rem(f,q)
            factors = []
            for h in range(2,256):
                while rem(f,h)==0:
                    factors.append(h)
                    z = 0
                    while f:
                        j = f.bit_length()-h.bit_length()
                        z ^= 1<<j
                        f ^= h<<j
                    f = z
            if f>1:
                factors.append(f)
            vals.append(0 if len(set(factors))<len(factors) else (-1)**len(factors))
        dark = []
        for x in K[1:]:
            a = inv[m(q,x)]
            def phi(y):
                return psi[m(a,cube(m(q,y)^x^sq[2]))]
            if len({phi(y)^phi(y^1) for y in K})==1:
                dark.append(x)
        assert dark == [m(q,q)]
        data.append((q,c,sig,dark[0],sum(vals)))
    print("Q,g,sigma,dark,E", data,flush=True)
    assert (len({d[3] for d in data}) == 1) == red, "pinned derivative fails to pin dark residue"


def trits(x,n):
    return tuple(x//3**i%3 for i in range(n))


def encode(a):
    return sum(v%3*3**i for i,v in enumerate(a))


def factor_table(p,n):
    # Sieve all multiples of each prime through half degree.
    N = p**n
    table = [[] for _ in range(2*N)]
    for d in range(1,n//2+1):
        for h in range(p**d,2*p**d):
            if table[h]:
                continue
            hd = trits(h,d+1)
            for j in range(1,n+1-d):
                for z in range(p**j,2*p**j):
                    if p==2:
                        f = mul(h,z)
                    else:
                        zd = trits(z,j+1)
                        f = encode(sum(hd[t]*zd[i-t] for t in range(max(i-j,0), min(i,d)+1))
                                   for i in range(d+j+1))
                    if not table[f]:
                        table[f] = (h,d,z)
    # Expand each chain once, in increasing degree.
    for d in range(1,n+1):
        for f in range(p**d,2*p**d):
            if not table[f]:
                table[f] = [(f,d)]
                continue
            h,r,z = table[f]
            table[f] = [(h,r)]+table[z]
    return table[N:]


def components(factors,n):
    A = [0]*((n+1)//2)
    C = A.copy()
    distinct = sorted(set(factors))
    counts = [factors.count(p) for p in distinct]
    for exps in product(*(range(v+1) for v in counts)):
        d = sum(r*e for (_,r),e in zip(distinct,exps))
        if 2*d>=n:
            continue
        if max(exps)<=1:
            A[d] += (-1)**sum(exps)
        if all(v-e<=1 for v,e in zip(counts,exps)):
            C[d] += (-1)**(len(factors)-sum(exps))
    lam = distinct[0][1] if len(distinct)==1 else 0
    sums = [sum((n-2*i)*v for i,v in enumerate(row)) for row in (A,C)]
    assert sums[0]-sums[1]==2*lam
    return *sums,lam,C


def spectrum(row,p):
    # Exact unnormalized norm squares in Z or Z[omega].
    a = [(x,0) for x in row]
    t = 1
    while t<len(a):
        for i in range(0,len(a),p*t):
            for j in range(i,i+t):
                (x,y),(v,w) = a[j],a[j+t]
                if p==2:
                    a[j],a[j+t] = (x+v,0),(x-v,0)
                else:
                    z,u = a[j+2*t]
                    a[j] = (x+v+z,y+w+u)
                    a[j+t] = (x-w+u-z,y+v-w-z)
                    a[j+2*t] = (x+w-v-u,y-v+z-u)
        t *= p
    norms = [x*x-x*y+y*y for x,y in a]
    assert sum(norms)==len(a)*sum(x*x for x in row)
    return norms


def quadrant(job):
    p,n,red = job
    N = p**n
    rows = [components(h,n) for h in factor_table(p,n)]
    assert sum(r[2] for r in rows)==N
    pairs = []
    for sign in ([1] if p==2 else [1,-1]):
        total = [0]*5
        for i,(a,c,l,_) in enumerate(rows):
            j = i^6 if p==2 else encode(sign*v+int(k in (1,2)) for k,v in enumerate(trits(i,n)))
            b,d,m,_ = rows[j]
            for k,v in enumerate((a*b,-a*d,-c*b,c*d,l*m)):
                total[k] += v
        assert sum(total[:4])==4*total[4]+red, ("quadrant sum",total)
        pairs.append(total)
    # Sum of squared C,C degree cells over all targets.
    spectra = [spectrum(row,p) for row in zip(*(r[3] for r in rows))]
    def energy(cut,tent):
        s = sum(sum(v*((n-2*d)**2 if tent else 1)
                    for d,v in enumerate(col) if 4*d>=cut)**2 for col in zip(*spectra))
        assert s%N==0
        return s//N
    return (p,n,pairs,[energy(c,t) for t in (False,True) for c in (n,0)])


if __name__ == "__main__":
    red = "--red" in sys.argv
    with ProcessPoolExecutor(max_workers=2) as pool:
        tasks = [pool.submit(jets,red)]
        tasks.extend(pool.submit(quadrant,(p,n,red)) for p,n in
                     ([(2,8)] if red else [(3,9),(2,12),(2,10),(2,8),(3,6)]))
        failures = []
        for future in tasks:
            try:
                ans = future.result()
                if ans:
                    print(ans)
            except AssertionError as exc:
                failures.append(str(exc))
        if failures:
            raise AssertionError(failures)
