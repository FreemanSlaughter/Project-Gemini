"""Exact obstruction for the enlarged k=5 staircase. python3 -I r23_spectrum.py"""
from fractions import Fraction as Q
from math import factorial as fac, comb, prod, lcm
from itertools import permutations, combinations_with_replacement
from pathlib import Path
import json,sys
assert __debug__
def pos(A):
    # Integer Schur steps. Subtract n on each diagonal to dominate
    # entrywise floor errors in the symmetric residual.
    n=len(A)
    for j in range(n):
        pivot=A[j][j]
        if pivot<=0:return False
        for i in range(j+1,n):
            for k in range(j+1,i+1):
                A[i][k]-=A[i][j]*A[k][j]//pivot
            A[i][i]-=n
    return True
M=Q(40143,20000)
def price():
    parts=[p for p in combinations_with_replacement(range(11),5) if sum(p)<=10]
    orbits=[sorted(set(permutations(p))) for p in parts]
    size=len(parts)
    assert size==113
    D=fac(26)*lcm(*range(1,12))**2
    H=lcm(*(comb(26,i) for i in range(27)))*8**26
    weights=[[comb(j,i)*(H//(comb(26,i)*8**i)) for i in range(27)] for j in range(27)]
    # Bernstein coefficients on [0,1/8]. The tail at slack z on a
    # coordinate with combined exponent r-2 is Pr[Bin(n,z)>r].
    A=[[[0]*(i+1) for i in range(size)] for _ in range(27)]
    for i,p in enumerate(parts):
        for j in range(i+1):
            n=6+sum(p)+sum(parts[j])
            mass=0
            v=[0]*(n+1)
            for q in orbits[j]:
                w=len(orbits[i])*prod(fac(a+b) for a,b in zip(p,q))
                mass+=w*(D//fac(n-1))
                for a,b in zip(p,q):
                    v[a+b+2]+=w*(D//((a+1)*(b+1)*fac(n)))*(a+b+1)*(a+b+2)
            tail=[0]*(n+1)
            for r,t in enumerate(v):
                if t:
                    for l in range(r+1,n+1):
                        tail[l]+=t*comb(n,l)*comb(l-1,r)*(-1)**(l-r-1)
            tail[3]-=8*mass
            base=H*(M.numerator*mass-M.denominator*sum(v))
            for l,B in enumerate(weights):
                A[l][i][j]=base+M.denominator*sum(x*y for x,y in zip(tail,B))
    assert all(pos(a) for a in A)
    return len(A)
def multipliers(b):
    u=[Q(0)]*(b+1)
    u[1]=1
    v=[Q(0),Q(0),Q(1)]+[Q(0)]*(b-2)
    w=[Q(1)]
    for j in range(1,14):
        u,v=v,[Q(0)]+[(2*(2*j+1)*v[i-1]+j*(j-1)*u[i])/((j+1)*(j+2)) for i in range(1,b+1)]
        if j%2:w.append(sum(v))
    return w
def leg(n):
    return [(-1)**(n-i)*comb(n,i)*comb(n+i,i) for i in range(n+1)]
def mul(p,q):
    r=[0]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q):
            r[i+j]+=x*y
    return r
h=2000
edges=list(range(101))+[500,1000]
D=h**25*lcm(*range(1,26))
def integrals(i,j):
    p=mul(leg(2*i),leg(2*j))
    def prim(x):return sum(a*(D//(k*h**k))*x**k for k,a in enumerate(p,1))
    y=list(map(prim,edges))
    return [b-a for a,b in zip(y,y[1:])]
def qdict(x):return dict(num=str(x.numerator),den=str(x.denominator))
def cap():
    w=multipliers(9)
    assert len(w)==8 and all(isinstance(t,Q) for t in w)
    H=[ [integrals(i,j) for j in range(i+1)] for i in range(7)]
    unit=10**12
    def signs(tgt):
        out=[]
        for j in range(64):
            inv=[]
            for a in edges[:-1]:
                # final bin s>=63/h has z>=1/8 at R=1/4
                R=Q(1,4)-(Q(max(0,a-j-1),h) if j<63 else 0)
                z=min(Q(1,8),Q(4*min(2*j,a+j),h))
                T=R*(M-8*z**3) if a<500 else Q(0)
                gap=tgt-w[-1]/2-T
                assert gap>0
                inv.append(-((-unit)//gap))
            A=[[-sum(x*y for x,y in zip(H[i][l],inv)) for l in range(i+1)] for i in range(7)]
            for i,row in enumerate(A):
                row[i]+=D*unit//((4*i+1)*(w[i]-w[-1]))
            # Exact small LDL. The tighter control actually has a
            # negative pivot in the stated sufficient certificate.
            for i in range(7):
                if A[i][i]<=0:
                    assert A[i][i]<0
                    break
                for u in range(i+1,7):
                    for t in range(i+1,u+1):
                        A[u][t]-=Q(A[u][i]*A[t][i],A[i][i])
            else:
                out.append(True)
                continue
            out.append(False)
        return out
    green=Q(9999,10000)
    red=Q(9998,10000)
    ok=signs(green)
    bad=signs(red)
    assert all(ok) and not bad[24]
    return dict(score_ceiling=qdict(green),red_test=qdict(red),red_fails=[i for i,x in enumerate(bad) if not x],
        shift_bins=len(ok),legendre_even_through_14=list(map(qdict,w)),M=qdict(M),c=qdict(Q(8)),mesh=h)
if __name__=='__main__':
    doc=cap()
    doc['positive_Bernstein_blocks']=price()
    encoded=json.dumps(doc,indent=2)+'\n'
    print(encoded,end='')
    if len(sys.argv)>1:assert encoded==Path(sys.argv[1]).read_text()
