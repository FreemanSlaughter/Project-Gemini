"""Scalar and finite polynomial checks for a family of signed rectangle mixtures."""
import argparse
import json
from fractions import Fraction as Q
from math import comb, factorial
from itertools import combinations, permutations
from pathlib import Path

def verify(ok,why):
    if not ok:
        raise SystemExit("FAIL "+why)

def rat(x):
    return {"num":x.numerator,"den":x.denominator}

def check(red):
    a=Q(1,16)
    step=Q(1,8)
    scale=Q(1,32)
    rlo,rhi=Q(1,4),Q(1,2)
    for l in (2,3):
        for r in (rlo,rhi):
            for D in (1+step,1-step):
                for E in (r+step,r-step):
                    verify(0<E<D<l and (l+D)*a<Q(1,3) and l*a<Q(1,4),'visibility')
                    verify(Q(1,2)<(l-E)/2<(l+E)/2<2,'small shares')
    jac=4/(1-step)
    four=4*scale*jac
    three=8*scale*jac*(1+step)*Q(3,2)/4
    verify(four<1 and three<1,'density')
    coeff=24*step**2*scale*(rhi**2-rlo**2)/2*6*a**4
    verify(coeff==Q(27,2**28),'cubic')
    base=(1+rhi+2*step)*a
    verify(base<Q(1,8) and 16*scale*(rhi-rlo)*2*a<1,'rate')
    # m = 2n+1. Control drops m by two, leaking the last even moment.
    cases=[]
    for n in (3,8,16,32,64):
        m=2*n+1-(2 if red else 0)
        for k in range(0,2*n,2):
            # coefficient of sin(m theta) in sin(theta) cos(theta)^k
            def binom(i): return comb(k,i) if 0<=i<=k else 0
            j=(k+1-m)//2
            leak=Q(binom(j)-binom(j-1),2**k)
            verify(leak==0,f'n={n} mode={m} degree={k} coefficient={leak}')
        integral=(-Q(4,m*m-4)+Q(4,m*m-16))/8
        verify(integral==Q(6,(m*m-4)*(m*m-16)),'residual')
        cost=Q(1,8**(2*n)*factorial(2*n+1))
        gain=coeff/((m*m-4)*(m*m-16))
        cases.append(dict(n=n,m=m,rate_error_lt=rat(cost),T_drop=rat(gain)))
    # Exhaust every minor in the ballot block, then form selected maximal
    # minors in the power-series product truncated through k=9.
    def det(A):
        d=len(A)
        return sum((-1)**sum(perm[i]>perm[j] for i in range(d) for j in range(i+1,d))
                   *product(A[i][perm[i]] for i in range(d))
                   for perm in permutations(range(d)))
    def product(xs):
        v=1
        for x in xs: v*=x
        return v
    def C(n,k): return comb(n,k) if 0<=k<=n else 0
    def ballot(k,p): return C(2*k,k-p)-C(2*k,k-p-1)
    count=0
    for d in range(1,5):
        for K in combinations(range(3,10),d):
            for P in combinations(range(3,7),d):
                value=det([[ballot(k,p) for p in P] for k in K])
                verify(value>=0 and (K!=P or value==1),'path sign')
                count+=1
    def coef(k):
        # mean over r, after removing common factors
        return sum(Q(1,8**(i+j))*Q(4,ell+1)*(rhi**(ell+1)-rlo**(ell+1))
                   / (factorial(i)*factorial(j)*factorial(ell)*factorial(2*k-i-j-ell))
                   for i in range(1,2*k,2) for j in range(1,2*k-i,2)
                   for ell in range(1,2*k-i-j,2))
    weights={k:coef(k)*(a/2)**(2*k) for k in range(3,10)}
    A=[[sum(t**(2*k)*weights[k]*ballot(k,p) for k in weights)
        for p in range(3,7)] for t in (Q(1,3),Q(2,3),Q(1))]
    minors=[det([row[:i]+row[i+1:] for row in A]) for i in range(4)]
    verify(min(minors)>0,'minor positivity')
    w=[(-1)**(3+i)*v/sum(minors) for i,v in enumerate(minors)]
    verify(all(sum(x*y for x,y in zip(row,w))==0 for row in A),'annihilation')
    return dict(path_minors=count,truncated_weights=[rat(x) for x in w],tier='Exact scalar checks and finite harmonics, analysis on paper',
                framework='Full half-level sublist marks, pinned [1/4,1/3], cap four',
                triple_budget=rat(three),quad_budget=rat(four),
                residual_coefficient=rat(coeff),cases=cases)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--write',action='store_true')
    p.add_argument('--red',action='store_true')
    args=p.parse_args()
    data=check(args.red)
    path=Path(__file__).with_suffix('.json')
    if args.write: path.write_text(json.dumps(data,indent=2)+'\n')
    verify(json.loads(path.read_text())==data,'replay mismatch')
    print('PASS',data['cases'][1])
