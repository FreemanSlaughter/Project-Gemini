"""Verify five admissible tuples, integer polynomial witnesses and margins."""
from collections import Counter
from functools import lru_cache
from fractions import Fraction as Q
from math import factorial as fac, prod, isqrt
from pathlib import Path
from runpy import run_path
import json
import sys

root = Path(__file__).parent
buch = run_path(str(root/'verify_buchstab.py'))
data = json.loads((root/'krylov.json').read_text())
rows = [(6,20,9,168,46,21437425), (7,26,7,125,45,22621499),
        (8,30,7,63,42,23667505), (11,42,5,55,41,26232048),
        (32,152,3,42,40,35306686)]


@lru_cache(None)
def parts(n, cap):
    if not n:
        return [()]
    return [(v,)+tail for v in range(1,min(n,cap)+1) for tail in parts(n-v,v)]


def moments(k, degree):
    prev = {(): 1}
    yield Q(1,fac(k))
    for d in range(1,degree+1):
        cur = {}
        total = 0
        for a in range(d+1):
            for p in parts(d-a,d-a):
                if len(p)>k:
                    continue
                h = Counter(p)
                h[0] = k-len(p)
                orbit = fac(k)//prod(fac(v) for v in h.values())
                val = 0
                for c, freq in h.items():
                    if not freq or not a+c:
                        continue
                    other = p if not c else p[:p.index(c)]+p[p.index(c)+1:]
                    val += freq*(prev[other]+sum(
                        prev[tuple(sorted((b,)+other,reverse=True))]
                        for b in range(1,a+c)))
                cur[p] = val
                total += orbit*val
        prev = cur
        yield Q(total,fac(k+d))


def run():
    cert = {}
    sums = dict(buch['coefficients']({r[3] for r in rows}))
    for k, D, b, t, n, m in rows:
        H = data[str(k)]['shifts']
        assert H == sorted(set(H)) and len(H)==k+1 and H[0]==0 and H[-1]==D
        for p in range(2,k+2):
            if all(p%i for i in range(2,isqrt(p)+1)):
                assert len({x%p for x in H}) < p
        v = data[str(k)]['coeff']
        assert len(v)==16
        mu = list(moments(k,31))
        I,J = (sum(x*y*mu[i+j+r] for i,x in enumerate(v)
                   for j,y in enumerate(v)) for r in (0,1))
        M = Q(m,10**7)
        assert I>0 and J>M*I
        lo, _, hi = buch['sieve_bounds'](n,10,22)
        f = Q(lo*10**10//1,10**10)
        F = Q(-(-hi*10**10//1),10**10)
        lower = Q(sum(sums[t][:b:2])*10**7//1,10**7)
        s = Q(n,10)
        theta = Q(1,2)-s/t-Q(1,10**8)
        gap = theta*M*f + lower/t - 2*F
        assert gap > 0 and theta+s/t<Q(1,2) and Q(1,t)<theta/2
        print(k,D,b,t,n,m,f*10**10,F*10**10,lower*10**7,gap*10**7//1,flush=True)
        for key,val in dict(b=Q(b), t=Q(t), s=s, theta=theta, moment=M, ratio=J/I,
                            f=f, F=F, sum_lower=lower, gap=gap).items():
            cert[f'{D}_{key}'] = dict(num=str(val.numerator),den=str(val.denominator))
    return dict(tier='Exact integers and fractions',framework='Direct Buchstab and Krylov',
                witnesses=data, rationals=cert)


if __name__=='__main__':
    result = run()
    if len(sys.argv)==2:
        Path(sys.argv[1]).write_text(json.dumps(result,indent=2)+'\n')
