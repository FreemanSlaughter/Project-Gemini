"""Four-factor reference masses only, Ford--Maynard arXiv:2407.14368v1 pp.12-13,37.
Use 1/24 times the symmetric projection integral of 1/prod(x_i).
No data from shifted primes, or optimization over comparison laws.
"""
from math import comb, factorial as fac, prod
from fractions import Fraction as Q
import json

def box(floors, N):
    # x_i = a_i + s*y_i on unit sum simplex. Reciprocal geometric ratios
    # s*(1-y_i)/(a_i+s), each bounded above by s/(a_i+s).
    s = 1-sum(floors)
    assert s > 0
    terms = [1]
    scale = s**3 / 24
    retention = Q(1)
    for a in floors:
        ratio = s/(a+s)
        u,v = ratio.numerator,ratio.denominator
        retention *= 1-ratio**(N+1)
        scale /= (a+s)*v**N
        # Integer polynomial coefficients times factorials for Dirichlet integration.
        f = [(-1)**j*fac(j)*sum(comb(i,j)*u**i*v**(N-i) for i in range(j,N+1)) for j in range(N+1)]
        out = [0]*(len(terms)+N)
        for j,t in enumerate(terms):
            for k,z in enumerate(f):
                out[j+k] += t*z
        terms = out
    lower = scale * sum(Q(t,fac(3+j)) for j,t in enumerate(terms))
    return lower,lower/retention

def masses(N):
    a=Q(4,27)
    t=box([a]*4,N)
    cap=box([Q(1,2),a,a,a],N)
    return {'min_gt_4_27': t,
            'min_gt_4_27_and_max_lt_half': (t[0]-4*cap[1],t[1]-4*cap[0]),
            'min_gt_1_6':box([Q(1,6)]*4,N)}

if __name__=='__main__':
    m=masses(96)
    check=masses(48)
    d=10**10
    enc=lambda x: {'num':x,'den':d}
    rows={}
    for name,(lo,hi) in m.items():
        assert check[name][0]<=lo<=hi<=check[name][1]
        l,h=lo*d//1,-((-hi*d)//1)
        assert h-l==1 and l>0
        rows[name]=dict(lower=enc(l),upper=enc(h))
    print(json.dumps(dict(tier="exact rational integration",framework="four-factor continuum reference in prime units only",rows=rows),indent=2))
