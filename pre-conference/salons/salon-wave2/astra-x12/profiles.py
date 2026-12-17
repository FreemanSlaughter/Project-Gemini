"""Ternary profiles. Restrict the movable mass to squarefree root-free pairs."""
from itertools import product
from collections import Counter
import numpy as np
from scipy.optimize import linprog, OptimizeWarning
from scipy.sparse import csr_matrix
from fractions import Fraction as Fr
from math import comb, lcm
import warnings

def digits(x, n):
    return x[:,None] // (3**np.arange(n)) % 3

def code(x):
    return x @ (3**np.arange(x.shape[1]))

def least(n):
    table = np.zeros(2*3**n, dtype=np.int32)
    for i in range(1, n//2+1):
        for p in range(3**i, 2*3**i):
            if table[p]:
                continue
            for j in range(i, n-i+1):
                a = digits(np.arange(3**j,2*3**j), j+1)
                b = digits(np.array([p]),i+1)[0]
                m = np.zeros((len(a), i+j+1), dtype=int)
                for h,t in enumerate(b):
                    m[:, h:h+j+1] += t*a
                table[code(m%3)] = p
    return table

def sample(n):
    table = least(n//2)
    free = [i for i in range(n) if i<=2*n//3-1 or i%3==0]
    f = np.zeros((3**(len(free)-3),n+1),dtype=int)
    f[:,n] = 1
    f[:,free[3:]] = digits(np.arange(len(f)), len(free)-3)
    f[:,0] = 1
    f[:,1] = -f[:,3::2].sum(axis=1)%3
    f[:,2] = -f[:,4::2].sum(axis=1)%3
    prof = [[] for _ in range(2*len(f))]
    f = np.vstack((f,f))
    f[len(f)//2:,0] = 2
    alive = np.arange(len(f))
    for d in range(2,n//2+1):
        for x in range(3**d,2*3**d):
            if table[x]:
                continue
            b = digits(np.array([x]),d+1)[0]
            def extract(alive):
                a = f[alive].copy()
                for j in range(n,d-1,-1):
                    a[:,j-d:j] -= a[:,j,None]*b[:-1]
                ok = alive[(a[:,:d]%3==0).all(axis=1)]
                f[ok,:n+1-d] = a[(a[:,:d]%3==0).all(axis=1),d:]%3
                f[ok,n+1-d:] = 0
                return ok
            ok = extract(alive)
            if len(ok):
                for i in ok:
                    prof[i].append(d)
                repeated = extract(ok)
                if len(repeated):
                    alive = np.setdiff1d(alive,repeated)
    for i in alive:
        rem = n-sum(prof[i])
        if rem:
            prof[i].append(rem)
    live = set(alive)
    return Counter((tuple(prof[i]),tuple(prof[i+len(f)//2])) for i in range(len(f)//2)
                   if i in live and i+len(f)//2 in live)

def divisors(a, D):
    c = Counter(a)
    for m in product(*(range(i+1) for i in c.values())):
        t = tuple(x for x,i in zip(c,m) for _ in range(i))
        if sum(t)<=D:
            w = 1
            for i,j in zip(c.values(),m):
                w *= comb(i,j)
            yield t,w

def solve(n):
    counts = sample(n)
    p = (n,)
    profiles = sorted({x for xy in counts for x in xy})
    cells = [(a,b) for a,b in product(profiles,repeat=2) if (a+b).count(2)<=3]
    mass = np.array([counts[a,b] for a,b in cells])
    assert mass.sum()==sum(counts.values())
    print("n movable twins profiles cells",n,sum(counts.values()),counts[p,p],len(profiles),len(cells))
    D = 2*n//3
    ds = {x:list(divisors(x,D)) for x in profiles}
    rows = {}
    def add(tag,j,w):
        if (side,tag) not in rows:
            rows[side,tag] = Counter()
        rows[side,tag][j] += w
    for j,(a,b) in enumerate(cells):
        for side,(x,y) in enumerate(((a,b),(b,a))):
            add(("margin",x),j,1)
            for u,t in ds[x]:
                for v,w in ds[y]:
                    h = sum(u)+sum(v)
                    if u and v and h<=D and u<=v:
                        add(("joint",u,v),j,t*w)
                    if h<=2:
                        add(("single",u,v),j,t*w*(-1)**len(x))
                        add(("both",u,v),j,t*w*(-1)**(len(x)+len(y)))
            if x==p:
                for v,w in ds[y]:
                    if sum(v)<=int(.277*n):
                        add(("prime",v),j,w)
                if len(y)<=3:
                    add(("P3",),j,1)
    mat = csr_matrix(np.array([[r[j] for j in range(len(cells))] for r in rows.values()]))
    rhs = mat@mass
    goal = np.array([int(a==b==p) for a,b in cells])
    warnings.filterwarnings("ignore",category=OptimizeWarning)
    L2 = np.array([int(a==p)+int(b==p) for a,b in cells])
    S2 = np.array([(-1)**len(a)*(b==p)+(-1)**len(b)*(a==p) for a,b in cells])
    D2 = np.array([2*(len(a)%2)*(len(b)%2) for a,b in cells])
    print("rows L D S",len(rows),*(Fr(int(v@mass),2) for v in (L2,D2,S2)))
    assert min(2*goal-L2+S2+D2)>=0
    def exact(c,A,b,bounds):
        sol = linprog(c,A_eq=A,b_eq=b,bounds=bounds,method="highs",options={"threads":1})
        assert sol.success
        xx = [Fr(float(x)).limit_denominator(1000000) for x in sol.x]
        scale = lcm(*(x.denominator for x in xx))
        z = np.array([int(x*scale) for x in xx],dtype=np.int64)
        assert int(scale)*int(b.max())*len(c)*int(A.max())<2**62
        assert min(z)>=0 and max(z)<=int(scale)*int(b.max())
        assert np.array_equal(A@z,scale*b)
        print("den twins S",scale,Fr(int(goal@z),scale),Fr(int(S2@z),2*scale))
        return z,scale
    z,s = exact(S2/2,mat,rhs,[(0,0) if g else (0,None) for g in goal])
    assert goal@z==0 and S2@z==(L2-D2)@mass*s
    from scipy.sparse import vstack
    z,s = exact(goal,vstack((mat,csr_matrix(S2))),np.append(rhs,S2@mass),(0,None))
    assert 2*(goal@z)==(L2-D2-S2)@mass*s

if __name__ == "__main__":
    solve(12)
